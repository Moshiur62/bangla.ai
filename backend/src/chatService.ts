import axios from 'axios';
import type { ChatMessage, ChatResponse, GptRequest } from './types';

export type ChatProvider = 'gpt' | 'huggingface';

export interface ChatModelOption {
  id: string;
  label: string;
  provider: ChatProvider;
}

interface ChatModelConfig extends ChatModelOption {
  modelName: string;
  endpoint: string;
  apiKey: string;
}

interface AxiosErrorShape extends Error {
  response?: {
    status?: number;
    data?: unknown;
  };
}

export class ChatProviderError extends Error {
  constructor(
    public readonly provider: ChatProvider,
    public readonly statusCode: number | undefined,
    message: string,
  ) {
    super(message);
    this.name = 'ChatProviderError';
  }
}

function isAxiosError(error: unknown): error is AxiosErrorShape {
  return error instanceof Error
    && 'isAxiosError' in error
    && error.isAxiosError === true;
}

function getConfiguredModels(): ChatModelConfig[] {
  const models: ChatModelConfig[] = [];
  const gptApiKey = process.env.GPT_API_KEY?.trim();

  if (gptApiKey) {
    const modelName = process.env.GPT_MODEL?.trim() || 'gpt-4o-mini';
    models.push({
      id: 'gpt',
      label: `GPT (${modelName})`,
      provider: 'gpt',
      modelName,
      endpoint: process.env.GPT_ENDPOINT?.trim()
        || 'https://api.openai.com/v1/chat/completions',
      apiKey: gptApiKey,
    });
  }

  const huggingFaceApiKey = (
    process.env.HUGGINGFACE_API_KEY || process.env.HF_TOKEN
  )?.trim();
  const huggingFaceModels = [...new Set(
    (process.env.HUGGINGFACE_MODELS || '')
      .split(',')
      .map(model => model.trim())
      .filter(Boolean),
  )];

  if (huggingFaceApiKey) {
    for (const modelName of huggingFaceModels) {
      models.push({
        id: `huggingface:${modelName}`,
        label: modelName,
        provider: 'huggingface',
        modelName,
        endpoint: process.env.HUGGINGFACE_ENDPOINT?.trim()
          || 'https://router.huggingface.co/v1/chat/completions',
        apiKey: huggingFaceApiKey,
      });
    }
  }

  return models;
}

export function listAvailableModels(): ChatModelOption[] {
  return getConfiguredModels().map(({ id, label, provider }) => ({ id, label, provider }));
}

function readErrorMessage(data: unknown): string | undefined {
  if (typeof data === 'string') return data;
  if (!data || typeof data !== 'object') return undefined;

  const payload = data as Record<string, unknown>;
  if (typeof payload.message === 'string') return payload.message;
  if (typeof payload.error === 'string') return payload.error;
  if (payload.error && typeof payload.error === 'object') {
    const error = payload.error as Record<string, unknown>;
    if (typeof error.message === 'string') return error.message;
  }
  return undefined;
}

export async function callChatModel(
  modelId: string,
  messages: ChatMessage[],
): Promise<ChatResponse> {
  const model = getConfiguredModels().find(config => config.id === modelId);
  if (!model) {
    throw new Error('The selected chat model is not configured');
  }

  const requestBody: GptRequest = {
    model: model.modelName,
    messages,
    temperature: 0.7,
    max_tokens: 500,
  };

  let response: {
    status: number;
    data: {
    choices?: Array<{
      message?: {
        content?: string | Array<{ text?: string }> | null;
      };
    }>;
    };
  };
  try {
    response = await axios.post(model.endpoint, requestBody, {
      timeout: 60_000,
      headers: {
        Authorization: `Bearer ${model.apiKey}`,
        'Content-Type': 'application/json',
      },
    });
  } catch (error) {
    if (isAxiosError(error)) {
      const statusCode = error.response?.status;
      const detail = readErrorMessage(error.response?.data) || error.message;
      throw new ChatProviderError(model.provider, statusCode, detail);
    }
    throw error;
  }

  const content = response.data.choices?.[0]?.message?.content;
  const text = Array.isArray(content)
    ? content.map(part => part.text || '').join('').trim()
    : content?.trim() || '';

  if (!text) {
    throw new ChatProviderError(model.provider, response.status, 'The provider returned an empty response');
  }

  return { text };
}