const assert = require('node:assert/strict');
const { createServer } = require('node:http');
const { test } = require('node:test');
const { ChatProviderError, callChatModel, listAvailableModels } = require('../src/chatService');

test('configured Hugging Face models are listed and called through the compatible endpoint', async t => {
  const envNames = [
    'GPT_API_KEY',
    'HUGGINGFACE_API_KEY',
    'HF_TOKEN',
    'HUGGINGFACE_MODELS',
    'HUGGINGFACE_ENDPOINT',
  ];
  const originalEnv = Object.fromEntries(envNames.map(name => [name, process.env[name]]));
  const models = ['org/working-model:fastest', 'org/unauthorized-model:fastest'];
  const requests = [];
  const server = createServer((request, response) => {
    const chunks = [];
    request.on('data', chunk => chunks.push(chunk));
    request.on('end', () => {
      const body = JSON.parse(Buffer.concat(chunks).toString());
      requests.push({ authorization: request.headers.authorization, body });
      response.setHeader('Content-Type', 'application/json');
      if (body.model === models[1]) {
        response.writeHead(401);
        response.end(JSON.stringify({ error: { message: 'invalid test token' } }));
        return;
      }
      response.end(JSON.stringify({
        choices: [{ message: { content: 'নমুনা উত্তর' } }],
      }));
    });
  });

  await new Promise((resolve, reject) => {
    server.once('error', reject);
    server.listen(0, '127.0.0.1', resolve);
  });
  t.after(async () => {
    await new Promise(resolve => server.close(resolve));
    for (const name of envNames) {
      if (originalEnv[name] === undefined) delete process.env[name];
      else process.env[name] = originalEnv[name];
    }
  });

  process.env.GPT_API_KEY = '';
  process.env.HUGGINGFACE_API_KEY = '';
  process.env.HF_TOKEN = 'test-hf-token';
  process.env.HUGGINGFACE_MODELS = `${models[0]}, ${models[1]},${models[0]}`;
  const address = server.address();
  process.env.HUGGINGFACE_ENDPOINT =
    `http://127.0.0.1:${address.port}/v1/chat/completions`;

  assert.deepEqual(
    listAvailableModels().map(({ id, label, provider }) => ({ id, label, provider })),
    models.map(model => ({
      id: `huggingface:${model}`,
      label: model,
      provider: 'huggingface',
    })),
  );

  const messages = [{ role: 'user', content: 'হ্যালো' }];
  assert.deepEqual(await callChatModel(`huggingface:${models[0]}`, messages), {
    text: 'নমুনা উত্তর',
  });
  await assert.rejects(
    callChatModel(`huggingface:${models[1]}`, messages),
    error => {
      assert.ok(error instanceof ChatProviderError);
      assert.equal(error.provider, 'huggingface');
      assert.equal(error.statusCode, 401);
      assert.equal(error.message, 'invalid test token');
      return true;
    },
  );
  await assert.rejects(
    callChatModel('huggingface:org/not-configured', messages),
    /not configured/,
  );

  assert.deepEqual(
    requests.map(({ authorization, body }) => ({
      authorization,
      model: body.model,
      messages: body.messages,
    })),
    [
      { authorization: 'Bearer test-hf-token', model: models[0], messages },
      { authorization: 'Bearer test-hf-token', model: models[1], messages },
    ],
  );
});
