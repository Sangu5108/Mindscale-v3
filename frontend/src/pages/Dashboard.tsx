import { useEffect, useState } from 'react';
import { api } from '../services/api';
import { useAuth } from '../context/AuthContext';
import { useNavigate } from 'react-router-dom';
import { Activity, Brain, CheckCircle, HeartPulse, Mic } from 'lucide-react';

export default function Dashboard() {
  const { user } = useAuth();
  const navigate = useNavigate();
  const [metrics, setMetrics] = useState<any>(null);

  useEffect(() => {
    if (user) {
      api.get(`/dashboard/${user.user_id}/metrics`)
        .then(res => setMetrics(res.data))
        .catch(err => console.error(err));
    }
  }, [user]);

  return (
    <div className="space-y-8 animate-in fade-in slide-in-from-bottom-4 duration-500">
      
      {/* Hero Section */}
      <div className="bg-gradient-to-br from-brand-blue to-blue-400 rounded-3xl p-8 md:p-12 text-white shadow-xl shadow-blue-200/50">
        <h1 className="text-3xl md:text-5xl font-extrabold mb-4 tracking-tight">Your Mental Wellness Journey</h1>
        <p className="text-blue-100 text-lg md:text-xl mb-8 max-w-2xl font-semibold leading-relaxed">
          MindScale AI combines clinical psychology with advanced voice and NLP analytics to provide a holistic view of your mental state.
        </p>
        <button 
          onClick={() => navigate('/assessments')} 
          className="bg-white text-brand-blue px-8 py-3 rounded-full font-extrabold shadow-lg hover:shadow-xl hover:-translate-y-1 transition-all flex items-center gap-2"
        >
          <Activity size={20} />
          Start Analysis Journey
        </button>
      </div>

      {/* Quick Actions */}
      <div>
        <h2 className="text-xl font-bold text-slate-800 mb-4 px-2">Quick Navigation</h2>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
          <ActionCard icon={<HeartPulse size={24} />} title="Assessments" desc="Clinical forms" onClick={() => navigate('/assessments')} />
          <ActionCard icon={<Brain size={24} />} title="Journal" desc="NLP analytics" onClick={() => navigate('/journal')} />
          <ActionCard icon={<Mic size={24} />} title="Voice" desc="Acoustic vibes" onClick={() => navigate('/voice')} />
          <ActionCard icon={<CheckCircle size={24} />} title="Goals" desc="Track progress" onClick={() => navigate('/goals')} />
        </div>
      </div>

      {/* Metrics Section */}
      {metrics?.has_data && (
        <div className="bg-white rounded-3xl p-8 shadow-sm border border-slate-100">
          <h2 className="text-xl font-bold text-slate-800 mb-6">Current Wellness Status</h2>
          <div className="flex flex-col md:flex-row items-center gap-8">
            <div className="text-center">
              <div className="text-sm font-bold text-slate-400 tracking-widest uppercase mb-2">Composite Index</div>
              <div className="text-6xl font-extrabold text-brand-purple">{metrics.mci.toFixed(1)}</div>
              <div className="mt-2 inline-block px-3 py-1 bg-purple-50 text-brand-purple rounded-full text-sm font-bold">
                {metrics.grade}
              </div>
            </div>
            {/* Expanded sub-scores could go here */}
          </div>
        </div>
      )}
    </div>
  );
}

function ActionCard({ icon, title, desc, onClick }: any) {
  return (
    <div 
      onClick={onClick}
      className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100 hover:border-brand-blue hover:shadow-lg hover:-translate-y-1 transition-all cursor-pointer group"
    >
      <div className="text-slate-400 group-hover:text-brand-blue transition-colors mb-3">
        {icon}
      </div>
      <h3 className="font-bold text-slate-800">{title}</h3>
      <p className="text-sm text-slate-500 font-medium">{desc}</p>
    </div>
  );
}
