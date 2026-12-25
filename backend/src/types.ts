export interface ChatMessage {
  role: 'user' | 'assistant';
  content: string;
}

export interface GptRequest {
  model: string;
  messages: { role: string; content: string }[];
  temperature?: number;
  max_tokens?: number;
  presence_penalty?: number;
  frequency_penalty?: number;
  n?: number;
  stop?: string[];
  stream?: boolean;
}

export interface ChatResponse {
  text: string;
}

export interface ClaudeRequest {
  model: string;
  messages: { role: string; content: string }[];
  max_tokens?: number;
  temperature?: number;
  top_p?: number;
}

export interface ClaudeResponse {
  text: string;
}