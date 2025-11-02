import React, { useState } from 'react';
import { AuthProvider, useAuth } from './contexts/AuthContext';
import LoginForm from './components/LoginForm';
import RegisterForm from './components/RegisterForm';
import Header from './components/Header';
import QuizForm from './components/QuizForm';
import QuizPage from './components/QuizPage';
import ResultsPage from './components/ResultsPage';
import { Question, UserAnswer } from './types/Quiz';
import Dashboard from './components/Dashboard';
import './App.css';

type AppState = 'form' | 'quiz' | 'results' | 'dashboard';
type AuthState = 'login' | 'register';

const AppContent: React.FC = () => {
  const { isAuthenticated, loading } = useAuth();
  const [authState, setAuthState] = useState<AuthState>('login');
  const [currentState, setCurrentState] = useState<AppState>('form');
  const [questions, setQuestions] = useState<Question[]>([]);
  const [score, setScore] = useState(0);
  const [userAnswers, setUserAnswers] = useState<UserAnswer[]>([]);

  const handleQuizGenerated = (quizData: { questions: Question[] }) => {
    setQuestions(quizData.questions);
    setCurrentState('quiz');
  };

  const handleQuizComplete = (finalScore: number, answers: UserAnswer[]) => {
    setScore(finalScore);
    setUserAnswers(answers);
    setCurrentState('results');
  };

  const handleStartNewQuiz = () => {
    setQuestions([]);
    setScore(0);
    setUserAnswers([]);
    setCurrentState('form');
  };

  const handleBackToForm = () => {
    setCurrentState('form');
  };

  // Show loading spinner while checking authentication
  if (loading) {
    return (
      <div className="App">
        <div style={{ 
          display: 'flex', 
          justifyContent: 'center', 
          alignItems: 'center', 
          height: '100vh',
          flexDirection: 'column',
          gap: '20px'
        }}>
          <div className="spinner" style={{
            width: '40px',
            height: '40px',
            border: '4px solid #f3f3f3',
            borderTop: '4px solid #667eea',
            borderRadius: '50%',
            animation: 'spin 1s linear infinite'
          }}></div>
          <p>Loading...</p>
        </div>
      </div>
    );
  }

  // Show authentication forms if not authenticated
  if (!isAuthenticated) {
    return (
      <div className="App">
        {authState === 'login' ? (
          <LoginForm onSwitchToRegister={() => setAuthState('register')} onLoginSuccess={() => setCurrentState('dashboard')} />
        ) : (
          <RegisterForm onSwitchToLogin={() => setAuthState('login')} />
        )}
      </div>
    );
  }

  // Show main app if authenticated
  return (
    <div className="App">
      <Header onNavigate={(s: AppState) => setCurrentState(s)} />
      
      <main style={{ minHeight: 'calc(100vh - 80px)' }}>
        {currentState === 'dashboard' && (
          <Dashboard onNavigate={(s: AppState) => setCurrentState(s)} />
        )}
        {currentState === 'form' && (
          <QuizForm onQuizGenerated={handleQuizGenerated} />
        )}

        {currentState === 'quiz' && (
          <QuizPage
            questions={questions}
            onQuizComplete={handleQuizComplete}
            onBackToForm={handleBackToForm}
          />
        )}

        {currentState === 'results' && (
          <ResultsPage
            score={score}
            totalQuestions={questions.length}
            questions={questions}
            userAnswers={userAnswers}
            onStartNewQuiz={handleStartNewQuiz}
          />
        )}
      </main>
    </div>
  );
};

function App() {
  return (
    <AuthProvider>
      <AppContent />
    </AuthProvider>
  );
}

export default App;