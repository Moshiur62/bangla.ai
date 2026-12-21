import { useEffect, useRef, useState } from 'react';

interface SpeechRecognitionResultLike {
  0?: { transcript: string };
}

interface SpeechRecognitionEventLike {
  results: ArrayLike<SpeechRecognitionResultLike>;
}

interface SpeechRecognitionLike {
  lang: string;
  interimResults: boolean;
  maxAlternatives: number;
  onresult: ((event: SpeechRecognitionEventLike) => void) | null;
  onerror: ((event: { error: string }) => void) | null;
  onend: (() => void) | null;
  start: () => void;
  stop: () => void;
}

type SpeechRecognitionConstructor = new () => SpeechRecognitionLike;

interface MicrophoneInputProps {
  onVoiceTranscribed: (transcript: string) => Promise<void>;
  disabled: boolean;
}

const MicrophoneInput = ({ onVoiceTranscribed, disabled }: MicrophoneInputProps) => {
  const [listening, setListening] = useState(false);
  const [supported, setSupported] = useState(true);
  const [error, setError] = useState('');
  const recognitionRef = useRef<SpeechRecognitionLike | null>(null);
  const onTranscriptRef = useRef(onVoiceTranscribed);

  onTranscriptRef.current = onVoiceTranscribed;

  useEffect(() => {
    const speechWindow = window as Window & {
      SpeechRecognition?: SpeechRecognitionConstructor;
      webkitSpeechRecognition?: SpeechRecognitionConstructor;
    };
    const Recognition = speechWindow.SpeechRecognition ?? speechWindow.webkitSpeechRecognition;

    if (!Recognition) {
      setSupported(false);
      return;
    }

    const recognition = new Recognition();
    recognition.lang = 'bn-BD';
    recognition.interimResults = false;
    recognition.maxAlternatives = 1;
    recognition.onresult = event => {
      const transcript = event.results[0]?.[0]?.transcript?.trim();
      if (transcript) void onTranscriptRef.current(transcript);
    };
    recognition.onerror = event => {
      setError(event.error === 'not-allowed'
        ? 'মাইক্রোফোন ব্যবহারের অনুমতি দিন।'
        : 'ভয়েস শনাক্ত করা যায়নি। আবার চেষ্টা করুন।');
      setListening(false);
    };
    recognition.onend = () => setListening(false);
    recognitionRef.current = recognition;

    return () => recognition.stop();
  }, []);

  const toggleListening = () => {
    setError('');
    try {
      if (listening) {
        recognitionRef.current?.stop();
        setListening(false);
      } else {
        recognitionRef.current?.start();
        setListening(true);
      }
    } catch {
      setListening(false);
      setError('মাইক্রোফোন চালু করা যায়নি।');
    }
  };

  if (!supported) {
    return <span className="voice-unavailable">এই ব্রাউজারে ভয়েস সুবিধা নেই</span>;
  }

  return (
    <div className="voice-control">
      <button
        className={`tool-button ${listening ? 'recording' : ''}`}
        type="button"
        onClick={toggleListening}
        disabled={disabled}
        aria-pressed={listening}
      >
        {listening ? '■ থামান' : '🎙 ভয়েস'}
      </button>
      {error && <span className="inline-error" role="alert">{error}</span>}
    </div>
  );
};

export default MicrophoneInput;
