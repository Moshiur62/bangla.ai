import Chat from './components/Chat';

function App() {
  return (
    <div className="app-shell">
      <header className="app-header">
        <div className="brand-mark" aria-hidden="true">B</div>
        <div>
          <h1>BanglaBot</h1>
          <p>বাংলায় জিজ্ঞেস করুন, সহজ উত্তর পান</p>
        </div>
        <span className="model-badge">GPT</span>
      </header>
      <main className="app-main">
        <Chat />
      </main>
      <footer className="app-footer">
        AI উত্তর ভুল হতে পারে। গুরুত্বপূর্ণ তথ্য নির্ভরযোগ্য সূত্রে যাচাই করুন।
      </footer>
    </div>
  );
}

export default App;
