export interface Question {
  question: string;
  options: string[];
  answer: string;
}

export interface QuizData {
  questions: Question[];
}

export interface UserAnswer {
  questionIndex: number;
  selectedOption: string;
  question: string;
  userAnswer: string;
  correctAnswer: string;
  isCorrect: boolean;
  explanation?: string;
}

export interface QuizResult {
  score: number;
  totalQuestions: number;
  userAnswers: UserAnswer[];
  correctAnswers: string[];
}