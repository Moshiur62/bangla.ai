import { GptRequest, GptResponse } from './types';
import axios from 'axios';

export const callGpt = async (messages: GptRequest['messages']): Promise<GptResponse> => {
  const apiUrl = process.env.GPT_ENDPOINT || 'https://api.openai.com/v1/chat/completions';
  const apiKey = process.env.GPT_API_KEY;
  if (!apiKey) {
    throw new Error('GPT_API_KEY is not configured');
  }

  const requestBody: GptRequest = {
    model: process.env.GPT_MODEL || 'gpt-4o-mini',
    messages,
    temperature: 0.7,
    max_tokens: 500,
  };


  const response = await axios.post<{
    choices?: Array<{ message?: { content?: string | null } }>;
  }>(
    apiUrl,
    requestBody,
    {
      headers: {
        Authorization: `Bearer ${apiKey}`,
        'Content-Type': 'application/json',
      },
    }
  );

  // Simplified response parsing for non-streaming usage
  return { text: response.data.choices?.[0]?.message?.content?.trim() ?? '' };
};