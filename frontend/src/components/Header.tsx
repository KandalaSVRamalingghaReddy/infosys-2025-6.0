import React from 'react';
import { useAuth } from '../contexts/AuthContext';
import './Header.css';

interface HeaderProps {
  onNavigate?: (state: 'form' | 'quiz' | 'results' | 'dashboard') => void;
}

const Header: React.FC<HeaderProps> = ({ onNavigate }) => {
  const { user, logout, isAuthenticated } = useAuth();

  if (!isAuthenticated) {
    return null;
  }

  return (
    <header className="app-header">
      <div className="header-content">
        <div className="header-left">
          <h1>Quiz Management System</h1>
        </div>
        
        <div className="header-right">
          <div className="nav-buttons">
            <button className="nav-button" onClick={() => onNavigate?.('dashboard')}>Dashboard</button>
            <button className="nav-button" onClick={() => onNavigate?.('form')}>Generate Quiz</button>
          </div>

          <div className="user-info">
            <span className="welcome-text">Welcome, {user?.username}!</span>
            <span className="user-email">{user?.email}</span>
          </div>
          
          <button 
            onClick={logout}
            className="logout-button"
          >
            Logout
          </button>
        </div>
      </div>
    </header>
  );
};

export default Header;