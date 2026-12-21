import { Request, Response } from 'express';
import { callGpt } from './gptService';
import { ChatMessage } from './types';

const MAX_MESSAGES = 50;
const MAX_MESSAGE_LENGTH = 50_000;
const MAX_CONVERSATION_LENGTH = 100_000;
const MAX_FILE_LENGTH = 50_000;

interface ChatRequestBody {
  model?: unknown;
  messages?: unknown;
  file?: unknown;
}

interface UploadedTextFile {
  name: string;
  content: string;
}

function isChatMessage(value: unknown): value is ChatMessage {
  if (!value || typeof value !== 'object') return false;
  const message = value as Record<string, unknown>;
  return (message.role === 'user' || message.role === 'assistant')
    && typeof message.content === 'string'
    && message.content.length > 0
    && message.content.length <= MAX_MESSAGE_LENGTH;
}

function isUploadedTextFile(value: unknown): value is UploadedTextFile {
  if (!value || typeof value !== 'object') return false;
  const file = value as Record<string, unknown>;
  return typeof file.name === 'string'
    && file.name.length > 0
    && file.name.length <= 255
    && typeof file.content === 'string'
    && file.content.length <= MAX_FILE_LENGTH;
}

export const handleChat = async (req: Request, res: Response) => {
  const body = req.body as ChatRequestBody;
  if (!body || body.model !== 'gpt') {
    return res.status(400).json({ error: 'শুধু GPT মডেলটি বর্তমানে সমর্থিত।' });
  }

  if (!Array.isArray(body.messages)
    || body.messages.length === 0
    || body.messages.length > MAX_MESSAGES
    || !body.messages.every(isChatMessage)) {
    return res.status(400).json({ error: 'বার্তার তথ্য সঠিক নয়।' });
  }

  const messages = body.messages as ChatMessage[];
  const totalLength = messages.reduce((total, message) => total + message.content.length, 0);
  if (totalLength > MAX_CONVERSATION_LENGTH) {
    return res.status(413).json({ error: 'কথোপকথনটি অনেক বড়। নতুন চ্যাট শুরু করুন।' });
  }
  if (!messages.some(message => message.role === 'user')) {
    return res.status(400).json({ error: 'একটি user বার্তা প্রয়োজন।' });
  }

  let promptMessages = messages;
  if (body.file !== undefined) {
    if (!isUploadedTextFile(body.file)) {
      return res.status(400).json({ error: 'শুধু ৫০,০০০ অক্ষরের মধ্যে টেক্সট ফাইল দেওয়া যাবে।' });
    }

    let lastUserIndex = -1;
    for (let index = messages.length - 1; index >= 0; index -= 1) {
      if (messages[index].role === 'user') {
        lastUserIndex = index;
        break;
      }
    }

    promptMessages = messages.map(message => ({ ...message }));
    promptMessages[lastUserIndex].content +=
      `\n\nসংযুক্ত টেক্সট ফাইল (${body.file.name}):\n${body.file.content}`;
  }

  if (!process.env.GPT_API_KEY) {
    return res.status(503).json({ error: 'সার্ভারে GPT_API_KEY কনফিগার করা নেই।' });
  }

  try {
    const gptResponse = await callGpt(promptMessages);
    return res.json({ text: gptResponse.text });
  } catch (error) {
    console.error('Chat service error:', error);
    return res.status(502).json({ error: 'GPT সার্ভিস থেকে উত্তর পাওয়া যায়নি। পরে আবার চেষ্টা করুন।' });
  }
};
