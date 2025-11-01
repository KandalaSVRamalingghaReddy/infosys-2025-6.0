import React from 'react';
import { useAuth } from '../contexts/AuthContext';
import './Header.css';

const Header: React.FC = () => {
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