import { FormEvent, KeyboardEvent, useEffect, useRef, useState } from 'react';
import FileUpload from './FileUpload';
import MicrophoneInput from './MicrophoneInput';

interface Message {
  role: 'user' | 'assistant';
  content: string;
  fileName?: string;
}

interface ChatResponse {
  text?: string;
  error?: string;
}

interface ChatModelOption {
  id: string;
  label: string;
  provider: 'gpt' | 'huggingface';
}

const Chat = () => {
  const [messages, setMessages] = useState<Message[]>([]);
  const [models, setModels] = useState<ChatModelOption[]>([]);
  const [selectedModelId, setSelectedModelId] = useState('');
  const [draft, setDraft] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const controller = new AbortController();

    const loadModels = async () => {
      try {
        const response = await fetch('/api/chat/models', { signal: controller.signal });
        const data = await response.json() as { models?: ChatModelOption[]; error?: string };
        if (!response.ok) {
          throw new Error(data.error || `Request failed (${response.status})`);
        }
        if (!Array.isArray(data.models) || data.models.length === 0) {
          throw new Error(
            'কোনো মডেল কনফিগার নেই। backend/.env-এ GPT_API_KEY অথবা HUGGINGFACE_API_KEY/HF_TOKEN ও HUGGINGFACE_MODELS সেট করুন।',
          );
        }

        setModels(data.models);
        setSelectedModelId(data.models[0].id);
        setError('');
      } catch (loadError) {
        if (!controller.signal.aborted) {
          setError(loadError instanceof Error ? loadError.message : 'মডেল তালিকা পাওয়া যায়নি।');
        }
      }
    };

    void loadModels();
    return () => controller.abort();
  }, []);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, loading]);

  const sendMessage = async (content: string, file?: File) => {
    const userContent = content.trim();
    if ((!userContent && !file) || loading) return;
    if (!selectedModelId) {
      setError('বার্তা পাঠানোর আগে একটি কনফিগার করা মডেল নির্বাচন করুন।');
      return;
    }

    let fileContent: string | undefined;
    if (file) {
      if (file.size > 50_000) {
        setError('ফাইলটি ৫০ KB-এর বেশি। ছোট টেক্সট ফাইল দিন।');
        return;
      }

      try {
        fileContent = await file.text();
      } catch {
        setError('ফাইলটি পড়া যায়নি। আবার চেষ্টা করুন।');
        return;
      }
    }

    const visibleContent = userContent || `এই ফাইলটি সংক্ষেপে বুঝিয়ে দিন: ${file?.name}`;
    const nextMessages: Message[] = [...messages, {
      role: 'user',
      content: visibleContent,
      ...(file ? { fileName: file.name } : {}),
    }];

    setMessages(nextMessages);
    setDraft('');
    setError('');
    setLoading(true);

    try {
      const response = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          model: selectedModelId,
          messages: nextMessages.map(({ role, content: messageContent }) => ({
            role,
            content: messageContent,
          })),
          ...(file ? { file: { name: file.name, content: fileContent } } : {}),
        }),
      });
      const data = await response.json() as ChatResponse;

      if (!response.ok) {
        throw new Error(data.error || `Request failed (${response.status})`);
      }
      if (typeof data.text !== 'string' || !data.text.trim()) {
        throw new Error('সার্ভার থেকে উত্তর পাওয়া যায়নি।');
      }

      const answer = data.text.trim();
      setMessages(current => [...current, { role: 'assistant', content: answer }]);
    } catch (requestError) {
      setError(requestError instanceof Error
        ? requestError.message
        : 'বার্তা পাঠানো যায়নি। আবার চেষ্টা করুন।');
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    void sendMessage(draft);
  };

  const handleKeyDown = (event: KeyboardEvent<HTMLTextAreaElement>) => {
    if (event.key === 'Enter' && !event.shiftKey) {
      event.preventDefault();
      void sendMessage(draft);
    }
  };

  return (
    <section className="chat-card" aria-label="BanglaBot chat">
      <div className="chat-heading">
        <div>
          <h2>কথোপকথন</h2>
          <p>আপনার প্রশ্ন লিখুন অথবা ভয়েস ব্যবহার করুন</p>
        </div>
        <div className="chat-heading-actions">
          <label className="model-picker">
            <span>মডেল</span>
            <select
              value={selectedModelId}
              onChange={event => setSelectedModelId(event.target.value)}
              disabled={loading || models.length === 0}
              aria-label="মডেল নির্বাচন"
            >
              {models.length === 0 && <option value="">কোনো মডেল নেই</option>}
              {models.map(model => (
                <option key={model.id} value={model.id}>{model.label}</option>
              ))}
            </select>
          </label>
          {messages.length > 0 && (
            <button
              className="clear-button"
              type="button"
              onClick={() => {
                setMessages([]);
                setError('');
              }}
              disabled={loading}
            >
              নতুন চ্যাট
            </button>
          )}
        </div>
      </div>

      <div className="chat-messages" aria-live="polite">
        {messages.length === 0 ? (
          <div className="empty-state">
            <div className="empty-icon" aria-hidden="true">✦</div>
            <h3>কী জানতে চান?</h3>
            <p>বাংলা বা ইংরেজিতে আপনার প্রশ্নটি লিখুন।</p>
            <div className="suggestions">
              <button type="button" onClick={() => setDraft('বাংলাদেশের সংবিধান কী?')}>
                বাংলাদেশের সংবিধান কী?
              </button>
              <button type="button" onClick={() => setDraft('বাংলাদেশের ইতিহাস সম্পর্কে বলুন')}>
                বাংলাদেশের ইতিহাস সম্পর্কে বলুন
              </button>
            </div>
          </div>
        ) : messages.map((message, index) => (
          <article className={`message-row ${message.role}`} key={`${message.role}-${index}`}>
            <div className="message-avatar" aria-hidden="true">
              {message.role === 'user' ? 'আপনি' : 'B'}
            </div>
            <div className="message-bubble">
              {message.fileName && (
                <div className="attachment-label">📎 {message.fileName}</div>
              )}
              <p>{message.content}</p>
            </div>
          </article>
        ))}
        {loading && (
          <div className="message-row assistant">
            <div className="message-avatar" aria-hidden="true">B</div>
            <div className="message-bubble typing" role="status">উত্তর তৈরি হচ্ছে…</div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      {error && <p className="error-banner" role="alert">{error}</p>}

      <div className="composer-tools">
        <FileUpload
          onFileSelected={file => sendMessage(draft, file)}
          disabled={loading || !selectedModelId}
        />
        <MicrophoneInput
          onVoiceTranscribed={transcript => sendMessage(transcript)}
          disabled={loading || !selectedModelId}
        />
      </div>
      <form className="composer" onSubmit={handleSubmit}>
        <textarea
          value={draft}
          onChange={event => setDraft(event.target.value)}
          onKeyDown={handleKeyDown}
          placeholder="আপনার বার্তা লিখুন…"
          aria-label="আপনার বার্তা"
          rows={1}
          disabled={loading || !selectedModelId}
        />
        <button
          className="send-button"
          type="submit"
          disabled={loading || !selectedModelId || !draft.trim()}
          aria-label="বার্তা পাঠান"
        >
          পাঠান <span aria-hidden="true">➤</span>
        </button>
      </form>
    </section>
  );
};

export default Chat;
