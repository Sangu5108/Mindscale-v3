import { useState } from 'react';
import { api } from '../services/api';
import { useAuth } from '../context/AuthContext';
import { useNavigate } from 'react-router-dom';
import { Brain } from 'lucide-react';

export default function Journal() {
  const { user } = useAuth();
  const navigate = useNavigate();
  const [entry, setEntry] = useState('');
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [results, setResults] = useState<any>(null);

  const handleAnalyze = async () => {
    setIsAnalyzing(true);
    try {
      const res = await api.post('/analysis/journal', {
        user_id: user?.user_id,
        text: entry,
        typing_speed: Math.random() * 50 + 30, // Mock for demo
        backspace_count: Math.floor(Math.random() * 10) // Mock for demo
      });
      setResults(res.data);
    } catch (err) {
      console.error(err);
    } finally {
      setIsAnalyzing(false);
    }
  };

  return (
    <div className="max-w-3xl mx-auto space-y-8 animate-in fade-in slide-in-from-bottom-4 duration-500">
      
      {/* Journey Progress */}
      <div className="bg-white rounded-3xl p-8 shadow-sm border border-slate-100">
        <div className="mb-6">
          <div className="flex justify-between text-sm font-bold text-slate-500 mb-2">
            <span>Step 2 of 5: NLP Journal Analysis</span>
            <span>40%</span>
          </div>
          <div className="h-2 bg-slate-100 rounded-full overflow-hidden">
            <div className="h-full bg-brand-purple w-2/5" />
          </div>
        </div>

        <div className="flex items-center gap-4 mb-6">
          <div className="p-3 bg-blue-50 text-brand-blue rounded-xl">
            <Brain size={28} />
          </div>
          <div>
            <h2 className="text-2xl font-extrabold text-slate-800">Mindful Journaling</h2>
            <p className="text-slate-500 font-medium">Write down your thoughts. Our NLP engine will analyze the emotional tone and keystroke stress.</p>
          </div>
        </div>

        <textarea
          value={entry}
          onChange={(e) => setEntry(e.target.value)}
          placeholder="How are you feeling today? What's on your mind?..."
          className="w-full h-48 p-4 rounded-2xl border-2 border-slate-200 focus:outline-none focus:border-brand-blue resize-none mb-6 text-slate-700"
        />

        {!results ? (
          <div className="flex justify-end">
            <button 
              onClick={handleAnalyze} 
              disabled={isAnalyzing || entry.length < 10}
              className="px-8 py-3 bg-brand-blue text-white rounded-full font-bold shadow-lg shadow-blue-200 hover:shadow-xl hover:-translate-y-1 transition-all disabled:opacity-50"
            >
              {isAnalyzing ? "Analyzing NLP..." : "Analyze Entry"}
            </button>
          </div>
        ) : (
          <div className="space-y-6 animate-in zoom-in-95 duration-300">
            <div className="p-6 bg-slate-50 rounded-2xl border border-slate-100 grid md:grid-cols-2 gap-4">
              <div>
                <div className="text-sm font-bold text-slate-400 uppercase tracking-wider mb-1">Detected Tone</div>
                <div className="text-xl font-bold text-brand-purple">{results.tone}</div>
              </div>
              <div>
                <div className="text-sm font-bold text-slate-400 uppercase tracking-wider mb-1">Composite Score</div>
                <div className="text-xl font-bold text-slate-800">{results.composite_score.toFixed(1)} / 100</div>
              </div>
            </div>
            
            <div className="flex justify-end">
              <button 
                onClick={() => navigate('/voice')} 
                className="px-8 py-3 bg-brand-purple text-white rounded-full font-bold shadow-lg hover:shadow-xl hover:-translate-y-1 transition-all"
              >
                Next Step: Voice Analysis ➡️
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
