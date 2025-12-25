import React, { useState } from 'react';
import Header from './components/Header';
import Hero from './components/Hero';
import ResumeUpload from './components/ResumeUpload';
import ProfileForm from './components/ProfileForm';
import CountryResults from './components/CountryResults';
import { submitCompleteProfile } from './api';
import './index.css';

const STEPS = {
  WELCOME: 'welcome',
  UPLOAD: 'upload',
  PROFILE: 'profile',
  RESULTS: 'results'
};

function App() {
  const [currentStep, setCurrentStep] = useState(STEPS.WELCOME);
  const [resumeData, setResumeData] = useState(null);
  const [results, setResults] = useState(null);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [error, setError] = useState(null);

  const handleGetStarted = () => {
    setCurrentStep(STEPS.UPLOAD);
  };

  const handleResumeUploaded = (data) => {
    setResumeData(data);
    if (data) {
      setCurrentStep(STEPS.PROFILE);
    }
  };

  const handleProfileSubmit = async (profileData) => {
    if (!resumeData) {
      setError('Please upload your resume first.');
      return;
    }

    setIsSubmitting(true);
    setError(null);

    try {
      const result = await submitCompleteProfile(resumeData, profileData);
      setResults(result);
      setCurrentStep(STEPS.RESULTS);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to analyze profile. Please try again.');
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleStartOver = () => {
    setCurrentStep(STEPS.WELCOME);
    setResumeData(null);
    setResults(null);
    setError(null);
  };

  const getProgressPercentage = () => {
    switch (currentStep) {
      case STEPS.WELCOME: return 0;
      case STEPS.UPLOAD: return 25;
      case STEPS.PROFILE: return 50;
      case STEPS.RESULTS: return 100;
      default: return 0;
    }
  };

  return (
    <div style={{ minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      <Header />
      
      {/* Progress Bar (except for welcome and results) */}
      {currentStep !== STEPS.WELCOME && currentStep !== STEPS.RESULTS && (
        <div style={{ background: 'white', borderBottom: '1px solid #e5e7eb', padding: '1rem 0' }}>
          <div className="container">
            <div className="progress-bar">
              <div 
                className="progress-fill" 
                style={{ width: `${getProgressPercentage()}%` }}
              ></div>
            </div>
            <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '0.9rem', color: '#64748b', marginTop: '0.5rem' }}>
              <span>Step {currentStep === STEPS.UPLOAD ? '1' : '2'} of 2</span>
              <span>{getProgressPercentage()}% Complete</span>
            </div>
          </div>
        </div>
      )}

      {/* Error Display */}
      {error && currentStep !== STEPS.RESULTS && (
        <div style={{ background: 'white', borderBottom: '1px solid #e5e7eb', padding: '1rem 0' }}>
          <div className="container">
            <div className="error">
              {error}
              <button 
                onClick={() => setError(null)}
                style={{ float: 'right', background: 'none', border: 'none', color: '#dc2626', cursor: 'pointer' }}
              >
                ×
              </button>
            </div>
          </div>
        </div>
      )}

      <main style={{ flex: 1 }}>
        {/* Welcome Step */}
        {currentStep === STEPS.WELCOME && (
          <Hero onGetStarted={handleGetStarted} />
        )}

        {/* Upload Step */}
        {currentStep === STEPS.UPLOAD && (
          <div className="container" style={{ padding: '2rem 0' }}>
            <div className="text-center mb-8">
              <h2 style={{ fontSize: '2.5rem', marginBottom: '1rem' }}>Upload Your Resume</h2>
              <p style={{ fontSize: '1.1rem', color: '#64748b', maxWidth: '600px', margin: '0 auto' }}>
                Our AI will analyze your resume to extract your skills, experience, and education. 
                This helps us provide accurate immigration assessments.
              </p>
            </div>
            <div style={{ maxWidth: '600px', margin: '0 auto' }}>
              <ResumeUpload
                onResumeUploaded={handleResumeUploaded}
                resumeData={resumeData}
              />
            </div>
          </div>
        )}

        {/* Profile Step */}
        {currentStep === STEPS.PROFILE && (
          <div className="container" style={{ padding: '2rem 0' }}>
            <div className="text-center mb-8">
              <h2 style={{ fontSize: '2.5rem', marginBottom: '1rem' }}>Complete Your Profile</h2>
              <p style={{ fontSize: '1.1rem', color: '#64748b', maxWidth: '600px', margin: '0 auto' }}>
                Answer a few questions to help us calculate your exact immigration eligibility 
                using real government calculators.
              </p>
            </div>
            
            <div style={{ maxWidth: '800px', margin: '0 auto' }}>
              {isSubmitting ? (
                <div className="card">
                  <div className="loading">
                    <div className="spinner"></div>
                    <p>Analyzing your profile with real government calculators...</p>
                  </div>
                </div>
              ) : (
                <ProfileForm
                  onSubmit={handleProfileSubmit}
                  isSubmitting={isSubmitting}
                />
              )}
            </div>
          </div>
        )}

        {/* Results Step */}
        {currentStep === STEPS.RESULTS && results && (
          <CountryResults
            results={results}
            resumeData={resumeData}
            onBack={handleStartOver}
          />
        )}
      </main>

      {/* Footer */}
      <footer style={{ background: '#1e293b', color: 'white', padding: '2rem 0', textAlign: 'center' }}>
        <div className="container">
          <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', marginBottom: '1rem' }}>
            <div className="logo-icon" style={{ marginRight: '12px' }}>🌍</div>
            <div>
              <div style={{ fontWeight: 'bold', fontSize: '1.2rem' }}>SkillPort AI</div>
              <div style={{ fontSize: '0.9rem', opacity: 0.8 }}>Immigration Made Simple</div>
            </div>
          </div>
          <p style={{ opacity: 0.8, marginBottom: '1rem' }}>
            Empowering global talent mobility through AI-powered immigration matching.
          </p>
          <p style={{ fontSize: '0.9rem', opacity: 0.6 }}>
            © 2024 SkillPort AI. Built for VisaVerse AI Hackathon 2025.
          </p>
        </div>
      </footer>
    </div>
  );
}

export default App;