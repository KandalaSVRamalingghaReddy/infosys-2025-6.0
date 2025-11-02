import React, { useEffect, useState } from 'react';
import { useAuth } from '../contexts/AuthContext';
import './Dashboard.css';
import {
  ResponsiveContainer,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
} from 'recharts';

type QuizItem = {
  id: string | number;
  title: string;
  date: string; // ISO
  score: number | null; // null for incomplete
  total: number | null;
  completed: boolean;
};

interface DashboardProps {
  onNavigate?: (state: 'form' | 'quiz' | 'results' | 'dashboard') => void;
}

const API_BASE_URL = 'http://localhost:8000';

const Dashboard: React.FC<DashboardProps> = ({ onNavigate }) => {
  const { token } = useAuth();
  const [quizzes, setQuizzes] = useState<QuizItem[] | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchQuizzes = async () => {
      setLoading(true);
      setError(null);
      try {
        const res = await fetch(`${API_BASE_URL}/user/quizzes`, {
          headers: token ? { Authorization: `Bearer ${token}` } : undefined,
        });

        if (res.ok) {
          const data = await res.json();
          // Expecting an array of quiz items; adapt if backend differs
          setQuizzes(data.slice(0, 100));
        } else {
          // backend may not expose this endpoint yet; fallback
          throw new Error(`API returned ${res.status}`);
        }
      } catch (e) {
        // Fallback sample data
        console.warn('Could not fetch user quizzes, using sample data:', e);
        const sample: QuizItem[] = Array.from({ length: 12 }).map((_, i) => ({
          id: i + 1,
          title: `Sample Quiz ${i + 1}`,
          date: new Date(Date.now() - i * 1000 * 60 * 60 * 24).toISOString(),
          score: i % 3 === 0 ? null : Math.floor(Math.random() * 101),
          total: 100,
          completed: i % 3 !== 0,
        }));
        setQuizzes(sample);
        setError('Using fallback sample data (no backend endpoint).');
      } finally {
        setLoading(false);
      }
    };

    fetchQuizzes();
  }, [token]);

  if (loading || !quizzes) {
    return <div className="dashboard"><p>Loading dashboard...</p></div>;
  }

  // compute stats
  const totalAttended = quizzes.filter((q) => q.completed).length;
  const scores = quizzes.filter((q) => q.completed && q.score !== null).map((q) => q.score as number);
  const average = scores.length ? Math.round(scores.reduce((a, b) => a + b, 0) / scores.length) : 0;
  const highest = scores.length ? Math.max(...scores) : 0;
  const lowest = scores.length ? Math.min(...scores) : 0;

  const completedCount = quizzes.filter((q) => q.completed).length;
  const incompleteCount = quizzes.length - completedCount;

  const chartData = [
    { name: 'Attended', value: totalAttended },
    { name: 'Average', value: average },
    { name: 'Highest', value: highest },
    { name: 'Lowest', value: lowest },
  ];

  const recent10 = quizzes
    .slice()
    .sort((a, b) => new Date(b.date).getTime() - new Date(a.date).getTime())
    .slice(0, 10);

  return (
    <div className="dashboard">
      <div className="dashboard-header">
        <h2>Your Dashboard</h2>
        <div className="dashboard-actions">
          <button onClick={() => onNavigate?.('form')}>Generate Quiz</button>
        </div>
      </div>

      {error && <div className="dashboard-error">{error}</div>}

      <div className="dashboard-summary">
        <div className="stats">
          <div className="stat-card">
            <h3>Total Attended</h3>
            <p>{totalAttended}</p>
          </div>

          <div className="stat-card">
            <h3>Average Marks</h3>
            <p>{average}</p>
          </div>

          <div className="stat-card">
            <h3>Highest</h3>
            <p>{highest}</p>
          </div>

          <div className="stat-card">
            <h3>Lowest</h3>
            <p>{lowest}</p>
          </div>
        </div>

        <div className="chart">
          <ResponsiveContainer width="100%" height={220}>
            <BarChart data={chartData} margin={{ top: 10, right: 20, left: 0, bottom: 5 }}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="name" />
              <YAxis />
              <Tooltip />
              <Bar dataKey="value" fill="#667eea" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      <div className="dashboard-details">
        <div className="tracked">
          <h3>Tracked Quizzes</h3>
          <p>Completed: <strong>{completedCount}</strong> | Incomplete: <strong>{incompleteCount}</strong></p>
        </div>

        <div className="recent">
          <h3>Recent 10 Quizzes</h3>
          <table className="recent-table">
            <thead>
              <tr>
                <th>Title</th>
                <th>Date</th>
                <th>Score</th>
                <th>Completed</th>
              </tr>
            </thead>
            <tbody>
              {recent10.map((q) => (
                <tr key={q.id}>
                  <td>{q.title}</td>
                  <td>{new Date(q.date).toLocaleString()}</td>
                  <td>{q.score === null ? '—' : `${q.score}/${q.total ?? '—'}`}</td>
                  <td>{q.completed ? 'Yes' : 'No'}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
