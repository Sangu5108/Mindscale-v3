import { useState } from 'react';
import { api } from '../services/api';
import { useAuth } from '../context/AuthContext';
import { useNavigate } from 'react-router-dom';

const QUESTIONS = [
  "Little interest or pleasure in doing things?",
  "Feeling down, depressed, or hopeless?",
  "Feeling nervous, anxious, or on edge?",
  "Not being able to stop or control worrying?",
  "Feeling emotionally drained from your work?",
];

export default function Questionnaire() {
  const { user } = useAuth();
  const navigate = useNavigate();
  const [step, setStep] = useState(0);
  const [answers, setAnswers] = useState<number[]>(Array(5).fill(0));
  const [isSubmitting, setIsSubmitting] = useState(false);

  const handleNext = () => {
    if (step < QUESTIONS.length - 1) {
      setStep(s => s + 1);
    } else {
      submitAssessment();
    }
  };

  const submitAssessment = async () => {
    setIsSubmitting(true);
    try {
      // Mock mapping 5 questions onto the required arrays for the FastAPI backend
      await api.post('/assessments/submit', {
        user_id: user?.user_id,
        phq9: [answers[0], answers[1], 0, 0, 0, 0, 0, 0, 0],
        gad7: [answers[2], answers[3], 0, 0, 0, 0, 0],
        pss: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        mbi: [answers[4], 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
      });
      navigate('/journal'); // Continue Guided Journey
    } catch (err) {
      console.error(err);
      setIsSubmitting(false);
    }
  };

  return (
    <div className="max-w-2xl mx-auto space-y-8 animate-in fade-in slide-in-from-bottom-4 duration-500">
      <div className="bg-white rounded-3xl p-8 shadow-sm border border-slate-100">
        
        {/* Journey Progress */}
        <div className="mb-8">
          <div className="flex justify-between text-sm font-bold text-slate-500 mb-2">
            <span>Step 1 of 5: Clinical Assessment</span>
            <span>{Math.round((step / QUESTIONS.length) * 100)}%</span>
          </div>
          <div className="h-2 bg-slate-100 rounded-full overflow-hidden">
            <div 
              className="h-full bg-brand-purple transition-all duration-300" 
              style={{ width: `${(step / QUESTIONS.length) * 100}%` }}
            />
          </div>
        </div>

        <h2 className="text-2xl font-extrabold text-slate-800 mb-6">{QUESTIONS[step]}</h2>
        
        <div className="space-y-3">
          {["Not at all", "Several days", "More than half the days", "Nearly every day"].map((label, idx) => (
            <label 
              key={idx} 
              className={`flex items-center p-4 border-2 rounded-2xl cursor-pointer transition-all ${answers[step] === idx ? 'border-brand-blue bg-blue-50' : 'border-slate-100 hover:border-slate-200'}`}
            >
              <input 
                type="radio" 
                name="rating" 
                className="w-5 h-5 text-brand-blue" 
                checked={answers[step] === idx}
                onChange={() => {
                  const newAnswers = [...answers];
                  newAnswers[step] = idx;
                  setAnswers(newAnswers);
                }}
              />
              <span className="ml-4 font-bold text-slate-700">{label}</span>
            </label>
          ))}
        </div>

        <div className="mt-8 flex justify-end">
          <button 
            onClick={handleNext} 
            disabled={isSubmitting}
            className="px-8 py-3 bg-brand-purple text-white rounded-full font-bold shadow-lg hover:shadow-xl hover:-translate-y-1 transition-all disabled:opacity-50"
          >
            {isSubmitting ? "Saving..." : step === QUESTIONS.length - 1 ? "Next Step: Journal Entry" : "Next Question"}
          </button>
        </div>
      </div>
    </div>
  );
}
