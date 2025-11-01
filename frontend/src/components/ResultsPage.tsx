import React from 'react';
import { UserAnswer, Question } from '../types/Quiz';
import './ResultsPage.css';

interface ResultsPageProps {
  score: number;
  totalQuestions: number;
  questions: Question[];
  userAnswers: UserAnswer[];
  onStartNewQuiz: () => void;
}

const ResultsPage: React.FC<ResultsPageProps> = ({ score, totalQuestions, questions, userAnswers, onStartNewQuiz }) => {
  const percentage = Math.round((score / totalQuestions) * 100);

  return (
    <div className="results-page-container">
      <div className="results-card">
        <div className="score-section">
          <h1>Quiz Results</h1>
          <div className="score-circle" style={{ borderColor: percentage >= 70 ? '#4caf50' : '#f44336' }}>
            <span className="score-text">{score}</span>
            <span className="percentage-text">{percentage}%</span>
          </div>
          <p className="total-questions">Out of {totalQuestions} questions</p>
        </div>
        
        <div className="answers-section">
          {userAnswers.map((answer, index) => (
            <div key={index} className={`answer-item ${answer.isCorrect ? 'correct' : 'incorrect'}`}>
              <div className="question-header">Question {index + 1}</div>
              <div className="question-text">{questions[index].question}</div>
              <div className="answer-details">
                <div className="your-answer">
                  <span className="label">Your Answer:</span>
                  <span className="text">{answer.selectedOption}</span>
                </div>
                <div className="correct-answer">
                  <span className="label">Correct Answer:</span>
                  <span className="text">{questions[index].answer}</span>
                </div>
                {answer.explanation && (
                  <div className="explanation">
                    <span className="label">Explanation:</span>
                    <span className="text">{answer.explanation}</span>
                  </div>
                )}
              </div>
            </div>
          ))}
        </div>
        
        <div className="actions-section">
          <button className="retry-button" onClick={onStartNewQuiz}>
            Try Another Quiz
          </button>
        </div>
      </div>
    </div>
  );
};

export default ResultsPage;