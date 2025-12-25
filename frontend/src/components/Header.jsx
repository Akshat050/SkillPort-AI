import React from 'react';

const Header = () => {
  return (
    <header className="header">
      <div className="container">
        <div className="header-content">
          <div className="logo">
            <div className="logo-icon">🌍</div>
            <div>
              <div>SkillPort AI</div>
              <div style={{ fontSize: '0.8rem', fontWeight: 'normal', color: '#64748b' }}>
                Immigration Made Simple
              </div>
            </div>
          </div>
          <nav>
            <a href="#" className="btn btn-primary">Get Started</a>
          </nav>
        </div>
      </div>
    </header>
  );
};

export default Header;