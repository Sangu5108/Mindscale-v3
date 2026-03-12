import { useState } from 'react';
import { api } from '../services/api';
import { useAuth } from '../context/AuthContext';
import { useNavigate } from 'react-router-dom';
import { Mic } from 'lucide-react';

export default function VoiceAnalysis() {
  const { user } = useAuth();
  const navigate = useNavigate();
  const [isRecording, setIsRecording] = useState(false);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [results, setResults] = useState<any>(null);

  const simulateRecording = () => {
    setIsRecording(true);
    setTimeout(() => {
      setIsRecording(false);
      handleAnalyze();
    }, 3000);
  };

  const handleAnalyze = async () => {
    setIsAnalyzing(true);
    try {
      // Mock File upload logic to match FastAPI endpoint
      const formData = new FormData();
      formData.append('user_id', user?.user_id.toString() || '1');
      
      // Creating a dummy blob for the audio file requirement
      const dummyBlob = new Blob(['dummy audio content'], { type: 'audio/webm' });
      formData.append('audio', dummyBlob, 'recording.webm');
      
      const res = await api.post('/analysis/voice', formData, {
        headers: {
          'Content-Type': 'multipart/form-data'
        }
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
      
      <div className="bg-white rounded-3xl p-8 shadow-sm border border-slate-100">
        <div className="mb-6">
          <div className="flex justify-between text-sm font-bold text-slate-500 mb-2">
            <span>Step 3 of 5: Voice & Emotion Analysis</span>
            <span>60%</span>
          </div>
          <div className="h-2 bg-slate-100 rounded-full overflow-hidden">
            <div className="h-full bg-brand-purple w-3/5" />
          </div>
        </div>

        <div className="text-center py-12">
          {!results ? (
            <div className="space-y-6">
              <div className="flex justify-center">
                <button
                  onClick={simulateRecording}
                  disabled={isRecording || isAnalyzing}
                  className={`w-32 h-32 rounded-full flex items-center justify-center transition-all ${
                    isRecording 
                      ? 'bg-red-100 text-red-500 animate-pulse scale-110 shadow-lg shadow-red-200' 
                      : 'bg-blue-50 text-brand-blue hover:scale-105 hover:bg-blue-100'
                  }`}
                >
                  <Mic size={48} />
                </button>
              </div>
              <h2 className="text-2xl font-extrabold text-slate-800">
                {isRecording ? "Recording in progress..." : isAnalyzing ? "Analyzing acoustic patterns..." : "Record your thoughts"}
              </h2>
              <p className="text-slate-500 max-w-md mx-auto">
                Speak naturally about your day. We analyze acoustic variations like pitch and tempo to detect emotional stress.
              </p>
            </div>
          ) : (
            <div className="space-y-8 animate-in zoom-in-95 duration-300">
              <h2 className="text-2xl font-extrabold text-slate-800 mb-8">Analysis Complete</h2>
              <div className="grid md:grid-cols-3 gap-6">
                <div className="p-6 bg-slate-50 rounded-2xl border border-slate-100">
                  <div className="text-sm font-bold text-slate-400 uppercase tracking-wider mb-2">Voice Stress</div>
                  <div className="text-3xl font-extrabold text-brand-purple">{results.voice_stress.toFixed(1)}</div>
                </div>
                <div className="p-6 bg-slate-50 rounded-2xl border border-slate-100">
                  <div className="text-sm font-bold text-slate-400 uppercase tracking-wider mb-2">Sentiment</div>
                  <div className="text-3xl font-extrabold text-brand-blue">{results.sentiment_score.toFixed(1)}</div>
                </div>
                <div className="p-6 bg-blue-50 rounded-2xl border border-blue-100">
                  <div className="text-sm font-bold text-brand-blue uppercase tracking-wider mb-2">Impact</div>
                  <div className="text-3xl font-extrabold text-slate-800">{results.overall_impact.toFixed(1)}</div>
                </div>
              </div>
              <div className="flex justify-center mt-8">
                <button 
                  onClick={() => navigate('/goals')} 
                  className="px-8 py-3 bg-brand-purple text-white rounded-full font-bold shadow-lg hover:shadow-xl hover:-translate-y-1 transition-all"
                >
                  Next Step: Goal Setting ➡️
                </button>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
