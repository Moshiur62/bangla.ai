import { ChangeEvent, useRef, useState } from 'react';

interface FileUploadProps {
  onFileSelected: (file: File) => Promise<void>;
  disabled: boolean;
}

const FileUpload = ({ onFileSelected, disabled }: FileUploadProps) => {
  const inputRef = useRef<HTMLInputElement>(null);
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [error, setError] = useState('');

  const handleChange = (event: ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0] ?? null;
    setError('');
    if (file && file.size > 50_000) {
      setSelectedFile(null);
      setError('ফাইল ৫০ KB-এর মধ্যে হতে হবে।');
      event.target.value = '';
      return;
    }
    setSelectedFile(file);
  };

  const handleSubmit = async () => {
    if (!selectedFile) return;
    await onFileSelected(selectedFile);
    setSelectedFile(null);
    if (inputRef.current) inputRef.current.value = '';
  };

  return (
    <div className="file-control">
      <input
        ref={inputRef}
        className="visually-hidden"
        type="file"
        accept=".txt,.md,.csv,.json,text/plain,text/markdown,text/csv,application/json"
        onChange={handleChange}
        disabled={disabled}
        aria-label="টেক্সট ফাইল নির্বাচন করুন"
      />
      <button
        className="tool-button"
        type="button"
        onClick={() => inputRef.current?.click()}
        disabled={disabled}
      >
        ＋ ফাইল
      </button>
      {selectedFile && (
        <>
          <span className="selected-file">{selectedFile.name}</span>
          <button
            className="tool-button upload-button"
            type="button"
            onClick={() => void handleSubmit()}
            disabled={disabled}
          >
            ফাইল পাঠান
          </button>
        </>
      )}
      {error && <span className="inline-error" role="alert">{error}</span>}
    </div>
  );
};

export default FileUpload;
