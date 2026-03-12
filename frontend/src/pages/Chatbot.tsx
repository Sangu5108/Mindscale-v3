import { useState } from 'react';
import { Bot, Send, User } from 'lucide-react';

export default function Chatbot() {
  const [messages, setMessages] = useState([
    { role: 'assistant', content: "Hi there! I'm your MindScale AI assistant. How can I support your wellness today?" }
  ]);
  const [input, setInput] = useState('');

  const handleSend = (e: React.FormEvent) => {
    e.preventDefault();
    if (!input.trim()) return;
    
    setMessages(prev => [...prev, { role: 'user', content: input }]);
    setInput('');
    
    // Simulate Assistant Reply
    setTimeout(() => {
      setMessages(prev => [...prev, { role: 'assistant', content: "I hear you. Tell me more about what you're experiencing." }]);
    }, 1000);
  };

  return (
    <div className="max-w-3xl mx-auto h-[600px] flex flex-col bg-white rounded-3xl shadow-sm border border-slate-100 overflow-hidden animate-in fade-in zoom-in-95 duration-500">
      
      {/* Header */}
      <div className="p-6 border-b border-slate-100 flex items-center gap-4 bg-slate-50">
        <div className="p-2 bg-brand-blue text-white rounded-full shadow-md">
          <Bot size={24} />
        </div>
        <div>
          <h2 className="text-xl font-extrabold text-slate-800">24/7 Support Assistant</h2>
          <p className="text-sm font-bold text-slate-500">Always here to talk or offer guidance.</p>
        </div>
      </div>

      {/* Chat Area */}
      <div className="flex-1 overflow-y-auto p-6 space-y-4 bg-brand-bg">
        {messages.map((msg, i) => (
          <div key={i} className={`flex gap-3 ${msg.role === 'user' ? 'flex-row-reverse' : ''}`}>
            <div className={`mt-auto mb-2 p-1.5 rounded-full ${msg.role === 'user' ? 'bg-brand-blue text-white hidden' : 'bg-white text-brand-blue shadow-sm border border-slate-100'}`}>
              {msg.role === 'user' ? <User size={16} /> : <Bot size={16} />}
            </div>
            <div 
              className={`max-w-[75%] p-4 rounded-2xl shadow-sm text-[15px] ${
                msg.role === 'user' 
                  ? 'bg-brand-blue text-white rounded-br-sm' 
                  : 'bg-white border border-slate-100 text-slate-700 rounded-bl-sm'
              }`}
            >
              {msg.content}
            </div>
          </div>
        ))}
      </div>

      {/* Input Form */}
      <div className="p-4 bg-white border-t border-slate-100">
        <form onSubmit={handleSend} className="flex gap-2">
          <input
            type="text"
            value={input}
            onChange={e => setInput(e.target.value)}
            placeholder="Share how you're feeling..."
            className="flex-1 bg-slate-50 border-2 border-slate-100 rounded-full px-6 py-3 focus:outline-none focus:border-brand-blue focus:bg-white transition-colors text-slate-700"
          />
          <button 
            type="submit"
            disabled={!input.trim()}
            className="p-3 bg-brand-blue text-white rounded-full shadow-md shadow-blue-200 hover:bg-blue-600 hover:-translate-y-0.5 transition-all disabled:opacity-50"
          >
            <Send size={20} />
          </button>
        </form>
      </div>
    </div>
  );
}
