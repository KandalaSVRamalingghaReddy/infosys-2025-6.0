import React, { useState } from 'react';
import { Question, UserAnswer } from '../types/Quiz';
import './QuizPage.css';

interface QuizPageProps {
  questions: Question[];
  onQuizComplete: (score: number, userAnswers: UserAnswer[]) => void;
  onBackToForm: () => void;
}

const QuizPage: React.FC<QuizPageProps> = ({ questions, onQuizComplete, onBackToForm }) => {
  const [currentQuestionIndex, setCurrentQuestionIndex] = useState(0);
  const [userAnswers, setUserAnswers] = useState<UserAnswer[]>([]);
  const [selectedOption, setSelectedOption] = useState<string>('');

  const currentQuestion = questions[currentQuestionIndex];
  const isLastQuestion = currentQuestionIndex === questions.length - 1;

  const handleOptionSelect = (option: string) => {
    setSelectedOption(option);
  };

  const handleNext = () => {
    if (!selectedOption) return;

    const isCorrect = questions[currentQuestionIndex].answer === selectedOption;
    const newAnswer: UserAnswer = {
      questionIndex: currentQuestionIndex,
      selectedOption,
      question: questions[currentQuestionIndex].question,
      userAnswer: selectedOption,
      correctAnswer: questions[currentQuestionIndex].answer,
      isCorrect,
      explanation: isCorrect ? undefined : 'Keep studying!'
    };

    const updatedAnswers = [...userAnswers, newAnswer];
    setUserAnswers(updatedAnswers);

    if (isLastQuestion) {
      // Calculate score
      const score = updatedAnswers.reduce((acc, answer, index) => {
        return questions[index].answer === answer.selectedOption ? acc + 1 : acc;
      }, 0);
      
      onQuizComplete(score, updatedAnswers);
    } else {
      setCurrentQuestionIndex(currentQuestionIndex + 1);
      setSelectedOption('');
    }
  };

  const handlePrevious = () => {
    if (currentQuestionIndex > 0) {
      setCurrentQuestionIndex(currentQuestionIndex - 1);
      // Restore previous answer if exists
      const previousAnswer = userAnswers[currentQuestionIndex - 1];
      setSelectedOption(previousAnswer?.selectedOption || '');
      // Remove the current answer from userAnswers
      setUserAnswers(userAnswers.slice(0, -1));
    }
  };

  return (
    <div className="quiz-page-container">
      <div className="quiz-header">
        <button onClick={onBackToForm} className="back-btn">
          ← Back to Form
        </button>
        <div className="progress-info">
          Question {currentQuestionIndex + 1} of {questions.length}
        </div>
      </div>

      <div className="quiz-card">
        <div className="progress-bar">
          <div 
            className="progress-fill" 
            style={{ width: `${((currentQuestionIndex + 1) / questions.length) * 100}%` }}
          ></div>
        </div>

        <div className="question-section">
          <h2 className="question-text">{currentQuestion.question}</h2>
          
          <div className="options-container">
            {currentQuestion.options.map((option: string, index: number) => (
              <button
                key={index}
                className={`option-btn ${selectedOption === option ? 'selected' : ''}`}
                onClick={() => handleOptionSelect(option)}
              >
                <span className="option-letter">{String.fromCharCode(65 + index)}</span>
                <span className="option-text">{option}</span>
              </button>
            ))}
          </div>
        </div>

        <div className="navigation-buttons">
          <button 
            onClick={handlePrevious} 
            disabled={currentQuestionIndex === 0}
            className="nav-btn prev-btn"
          >
            Previous
          </button>
          
          <button 
            onClick={handleNext} 
            disabled={!selectedOption}
            className="nav-btn next-btn"
          >
            {isLastQuestion ? 'Finish Quiz' : 'Next'}
          </button>
        </div>
      </div>
    </div>
  );
};

export default QuizPage;