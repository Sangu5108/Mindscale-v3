import { useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { HeartPulse } from 'lucide-react';

export default function Login() {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const { login } = useAuth();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      await login(email, password);
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Login failed.');
    }
  };

  const loginAsDemo = async () => {
    try {
      await login('demo@mindscale.ai', 'demo123');
    } catch (err: any) {
      setError('Ensure the backend is running and db is initialized.');
    }
  };

  return (
    <div className="flex items-center justify-center min-h-screen bg-brand-bg px-4">
      <div className="max-w-md w-full bg-white rounded-2xl p-8 shadow-sm border border-slate-100">
        <div className="flex justify-center mb-6">
          <div className="bg-blue-50 p-4 rounded-full text-brand-blue">
            <HeartPulse size={40} />
          </div>
        </div>
        <h1 className="text-3xl font-extrabold text-center text-slate-800 mb-2">MindScale AI</h1>
        <p className="text-center text-slate-500 mb-8">Your mental wellness companion.</p>

        {error && <div className="p-3 mb-4 text-sm text-red-600 bg-red-50 rounded-xl">{error}</div>}

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-sm font-bold text-slate-600 mb-1">Email</label>
            <input
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="w-full px-4 py-3 rounded-xl border-2 border-slate-200 focus:outline-none focus:border-brand-blue transition-colors"
              placeholder="Enter your email"
              required
            />
          </div>
          <div>
            <label className="block text-sm font-bold text-slate-600 mb-1">Password</label>
            <input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              className="w-full px-4 py-3 rounded-xl border-2 border-slate-200 focus:outline-none focus:border-brand-blue transition-colors"
              placeholder="Enter your password"
              required
            />
          </div>
          <button
            type="submit"
            className="w-full py-3 bg-brand-blue text-white rounded-full font-bold shadow-lg shadow-blue-200 hover:bg-blue-600 transition-all hover:-translate-y-1"
          >
            Log In
          </button>
        </form>

        <div className="mt-6 pt-6 border-t border-slate-100 text-center">
          <button
            onClick={loginAsDemo}
            className="text-brand-purple font-bold hover:text-purple-700 transition-colors"
          >
            Use Demo Login
          </button>
        </div>
      </div>
    </div>
  );
}
