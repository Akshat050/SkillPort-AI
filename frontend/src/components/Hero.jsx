import React from 'react';

const Hero = ({ onGetStarted }) => {
  return (
    <section className="hero">
      <div className="container">
        <h1>Your Immigration Journey Starts Here</h1>
        <p>
          Get accurate immigration eligibility assessments using real government calculators. 
          Upload your resume and discover your best immigration pathways in minutes.
        </p>
        
        <div className="hero-features">
          <div className="hero-feature">
            <span>✅</span>
            <span>Real government calculators</span>
          </div>
          <div className="hero-feature">
            <span>✅</span>
            <span>AI-powered resume parsing</span>
          </div>
          <div className="hero-feature">
            <span>✅</span>
            <span>4 major countries covered</span>
          </div>
          <div className="hero-feature">
            <span>✅</span>
            <span>Personalized roadmaps</span>
          </div>
        </div>
        
        <button onClick={onGetStarted} className="btn btn-primary" style={{ fontSize: '1.1rem', padding: '16px 32px' }}>
          Start Your Assessment →
        </button>
      </div>
    </section>
  );
};

export default Hero;