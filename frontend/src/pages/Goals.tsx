import { PieChart, Pie, Cell, ResponsiveContainer } from 'recharts';
import { useNavigate } from 'react-router-dom';
import { Target } from 'lucide-react';

export default function Goals() {
  const navigate = useNavigate();
  
  // Mock data for Recharts rings
  const consistencyData = [
    { name: 'Completed', value: 85, color: '#8A6DF1' },
    { name: 'Remaining', value: 15, color: '#f1f5f9' },
  ];
  
  const effortData = [
    { name: 'Effort', value: 72, color: '#4F8BF9' },
    { name: 'Remaining', value: 28, color: '#f1f5f9' },
  ];

  return (
    <div className="max-w-3xl mx-auto space-y-8 animate-in fade-in slide-in-from-bottom-4 duration-500">
      <div className="bg-white rounded-3xl p-8 shadow-sm border border-slate-100">
        <div className="mb-6">
          <div className="flex justify-between text-sm font-bold text-slate-500 mb-2">
            <span>Step 4 of 5: Goal Tracking</span>
            <span>80%</span>
          </div>
          <div className="h-2 bg-slate-100 rounded-full overflow-hidden">
            <div className="h-full bg-brand-purple w-4/5" />
          </div>
        </div>

        <div className="flex items-center gap-4 mb-8">
          <div className="p-3 bg-blue-50 text-brand-blue rounded-xl">
            <Target size={28} />
          </div>
          <div>
            <h2 className="text-2xl font-extrabold text-slate-800">Your Progress</h2>
            <p className="text-slate-500 font-medium">Tracking your mental wellness habits over the last 30 days.</p>
          </div>
        </div>

        <div className="grid md:grid-cols-2 gap-8 mb-12">
          {/* Ring 1 */}
          <div className="p-6 bg-slate-50 rounded-2xl border border-slate-100 flex flex-col items-center">
            <h3 className="font-bold text-slate-600 mb-4">Consistency</h3>
            <div className="w-48 h-48 relative">
              <ResponsiveContainer width="100%" height="100%">
                <PieChart>
                  <Pie
                    data={consistencyData}
                    cx="50%"
                    cy="50%"
                    innerRadius={60}
                    outerRadius={80}
                    startAngle={90}
                    endAngle={-270}
                    dataKey="value"
                    stroke="none"
                  >
                    {consistencyData.map((entry, index) => (
                      <Cell key={`cell-${index}`} fill={entry.color} />
                    ))}
                  </Pie>
                </PieChart>
              </ResponsiveContainer>
              <div className="absolute inset-0 flex items-center justify-center">
                <span className="text-3xl font-extrabold text-brand-purple">85%</span>
              </div>
            </div>
            <p className="text-sm text-slate-500 mt-2 text-center text-balance">Great job maintaining your routine!</p>
          </div>

          {/* Ring 2 */}
          <div className="p-6 bg-slate-50 rounded-2xl border border-slate-100 flex flex-col items-center">
            <h3 className="font-bold text-slate-600 mb-4">Effort Score</h3>
            <div className="w-48 h-48 relative">
              <ResponsiveContainer width="100%" height="100%">
                <PieChart>
                  <Pie
                    data={effortData}
                    cx="50%"
                    cy="50%"
                    innerRadius={60}
                    outerRadius={80}
                    startAngle={90}
                    endAngle={-270}
                    dataKey="value"
                    stroke="none"
                  >
                    {effortData.map((entry, index) => (
                      <Cell key={`cell-${index}`} fill={entry.color} />
                    ))}
                  </Pie>
                </PieChart>
              </ResponsiveContainer>
              <div className="absolute inset-0 flex items-center justify-center">
                <span className="text-3xl font-extrabold text-brand-blue">72</span>
              </div>
            </div>
            <p className="text-sm text-slate-500 mt-2 text-center text-balance">Steady improvements seen this week.</p>
          </div>
        </div>

        <div className="flex justify-end">
          <button 
            onClick={() => navigate('/')} 
            className="px-8 py-3 bg-brand-blue text-white rounded-full font-bold shadow-lg shadow-blue-200 hover:shadow-xl hover:-translate-y-1 transition-all"
          >
            Finish Journey ➡️
          </button>
        </div>
      </div>
    </div>
  );
}
