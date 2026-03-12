import { BrowserRouter, Routes, Route, Link, useLocation } from 'react-router-dom';
import { AuthProvider, useAuth } from './context/AuthContext';
import Login from './pages/Login';
import Dashboard from './pages/Dashboard';
import Questionnaire from './pages/Questionnaire';
import Journal from './pages/Journal';
import VoiceAnalysis from './pages/VoiceAnalysis';
import Goals from './pages/Goals';
import Chatbot from './pages/Chatbot';

function Navigation() {
  const location = useLocation();
  const navItems = [
    { label: "🏠 Home", path: "/" },
    { label: "📝 Assess", path: "/assessments" },
    { label: "🧠 Journal", path: "/journal" },
    { label: "🎯 Goals", path: "/goals" },
    { label: "🤖 Chat", path: "/chatbot" }
  ];

  return (
    <div className="flex gap-2 justify-center pb-4 border-b border-gray-200 mb-6">
      {navItems.map((item) => {
        const isActive = location.pathname === item.path;
        return isActive ? (
          <span key={item.path} className="px-4 py-2 font-bold text-brand-blue bg-blue-50 rounded-full" title="Current Page">
            {item.label}
          </span>
        ) : (
          <Link
            key={item.path}
            to={item.path}
            className="px-4 py-2 rounded-full border-2 border-transparent text-slate-600 hover:border-brand-blue hover:text-brand-blue transition-colors whitespace-nowrap"
          >
            {item.label}
          </Link>
        );
      })}
    </div>
  );
}

function Layout({ children }: { children: React.ReactNode }) {
  const { logout } = useAuth();
  
  return (
    <div className="min-h-screen bg-brand-bg text-slate-800 p-4 md:p-8">
      <div className="max-w-5xl mx-auto">
        <div className="flex justify-between items-center mb-6">
          <div className="font-extrabold text-xl text-brand-blue tracking-tighter">MindScale.</div>
          <button onClick={logout} className="text-sm font-bold text-slate-500 hover:text-brand-purple">Logout</button>
        </div>
        <Navigation />
        {children}
      </div>
    </div>
  );
}



function AppRoutes() {
  const { user } = useAuth();
  
  if (!user) {
    return <Login />;
  }

  return (
    <Layout>
      <Routes>
        <Route path="/" element={<Dashboard />} />
        <Route path="/assessments" element={<Questionnaire />} />
        <Route path="/journal" element={<Journal />} />
        <Route path="/voice" element={<VoiceAnalysis />} />
        <Route path="/goals" element={<Goals />} />
        <Route path="/chatbot" element={<Chatbot />} />
      </Routes>
    </Layout>
  );
}

function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <AppRoutes />
      </BrowserRouter>
    </AuthProvider>
  );
}

export default App;
