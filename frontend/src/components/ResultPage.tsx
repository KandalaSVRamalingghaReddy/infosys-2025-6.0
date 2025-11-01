import React from 'react';
import { Question, UserAnswer } from '../types/Quiz';
import './ResultsPage.css';

interface ResultsPageProps {
  score: number;
  totalQuestions: number;
  questions: Question[];
  userAnswers: UserAnswer[];
  onStartNewQuiz: () => void;
}

const ResultsPage: React.FC<ResultsPageProps> = ({
  score,
  totalQuestions,
  questions,
  userAnswers,
  onStartNewQuiz,
}) => {
  const percentage = Math.round((score / totalQuestions) * 100);
  
  const getScoreColor = () => {
    if (percentage >= 80) return '#4caf50';
    if (percentage >= 60) return '#ff9800';
    return '#f44336';
  };

  const getScoreMessage = () => {
    if (percentage >= 80) return 'Excellent! 🎉';
    if (percentage >= 60) return 'Good job! 👍';
    return 'Keep practicing! 💪';
  };

  return (
    <div className="results-page-container">
      <div className="results-card">
        <div className="score-section">
          <h1>Quiz Complete!</h1>
          <div className="score-circle" style={{ borderColor: getScoreColor() }}>
            <div className="score-text" style={{ color: getScoreColor() }}>
              {score}/{totalQuestions}
            </div>
            <div className="percentage-text" style={{ color: getScoreColor() }}>
              {percentage}%
            </div>
          </div>
          <div className="score-message" style={{ color: getScoreColor() }}>
            {getScoreMessage()}
          </div>
        </div>

        <div className="review-section">
          <h2>Review Your Answers</h2>
          <div className="questions-review">
            {questions.map((question, index) => {
              const userAnswer = userAnswers[index];
              const isCorrect = userAnswer.selectedOption === question.answer;
              
              return (
                <div key={index} className={`question-review ${isCorrect ? 'correct' : 'incorrect'}`}>
                  <div className="question-header">
                    <span className="question-number">Q{index + 1}</span>
                    <span className={`result-icon ${isCorrect ? 'correct' : 'incorrect'}`}>
                      {isCorrect ? '✓' : '✗'}
                    </span>
                  </div>
                  
                  <div className="question-text">{question.question}</div>
                  
                  <div className="answer-comparison">
                    <div className="user-answer">
                      <strong>Your answer:</strong> 
                      <span className={isCorrect ? 'correct-answer' : 'wrong-answer'}>
                        {userAnswer.selectedOption}
                      </span>
                    </div>
                    
                    {!isCorrect && (
                      <div className="correct-answer-display">
                        <strong>Correct answer:</strong> 
                        <span className="correct-answer">{question.answer}</span>
                      </div>
                    )}
                  </div>
                </div>
              );
            })}
          </div>
        </div>

        <div className="actions-section">
          <button onClick={onStartNewQuiz} className="new-quiz-btn">
            Start New Quiz
          </button>
        </div>
      </div>
    </div>
  );
};

export default ResultsPage;