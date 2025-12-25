import React, { useState } from 'react';

const ProfileForm = ({ onSubmit, isSubmitting }) => {
  const [formData, setFormData] = useState({
    age: '',
    current_citizenship: '',
    current_residence_country: '',
    marital_status: 'Single',
    english_test_type: 'IELTS',
    english_reading: '',
    english_writing: '',
    english_speaking: '',
    english_listening: '',
    available_funds_usd: '',
    current_annual_income_usd: '',
    proof_of_funds_available: true,
    criminal_record: false,
    visa_refusal_history: false,
    medical_inadmissibility: false,
    preferred_countries: [],
    max_processing_time_months: '12',
    willing_to_learn_language: true
  });

  const [errors, setErrors] = useState({});

  const handleInputChange = (name, value) => {
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
    
    // Clear error when user starts typing
    if (errors[name]) {
      setErrors(prev => ({
        ...prev,
        [name]: null
      }));
    }
  };

  const validateForm = () => {
    const newErrors = {};
    
    if (!formData.age || formData.age < 18 || formData.age > 100) {
      newErrors.age = 'Please enter a valid age (18-100)';
    }
    
    if (!formData.current_citizenship) {
      newErrors.current_citizenship = 'Current citizenship is required';
    }
    
    if (!formData.current_residence_country) {
      newErrors.current_residence_country = 'Current residence country is required';
    }
    
    if (!formData.available_funds_usd || formData.available_funds_usd < 0) {
      newErrors.available_funds_usd = 'Please enter available funds';
    }

    // Validate English scores
    const englishFields = ['english_reading', 'english_writing', 'english_speaking', 'english_listening'];
    englishFields.forEach(field => {
      const score = parseFloat(formData[field]);
      if (!score || score < 0 || score > 9) {
        newErrors[field] = 'Please enter a valid score (0-9)';
      }
    });

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    
    if (!validateForm()) {
      return;
    }

    // Transform form data to match API structure
    const transformedData = {
      personal_info: {
        age: parseInt(formData.age),
        current_citizenship: formData.current_citizenship,
        current_residence_country: formData.current_residence_country,
        marital_status: formData.marital_status
      },
      language_proficiency: {
        english_test_type: formData.english_test_type,
        english_overall_score: parseFloat(formData.english_reading),
        english_reading: parseFloat(formData.english_reading),
        english_writing: parseFloat(formData.english_writing),
        english_speaking: parseFloat(formData.english_speaking),
        english_listening: parseFloat(formData.english_listening)
      },
      financial_info: {
        available_funds_usd: parseInt(formData.available_funds_usd),
        proof_of_funds_available: formData.proof_of_funds_available,
        current_annual_income_usd: parseInt(formData.current_annual_income_usd) || 0
      },
      legal_info: {
        criminal_record: formData.criminal_record,
        visa_refusal_history: formData.visa_refusal_history,
        medical_inadmissibility: formData.medical_inadmissibility
      },
      preferences: {
        preferred_countries: formData.preferred_countries,
        max_processing_time_months: parseInt(formData.max_processing_time_months),
        willing_to_learn_language: formData.willing_to_learn_language
      }
    };

    onSubmit(transformedData);
  };

  const handleCountryChange = (country, checked) => {
    const newCountries = checked 
      ? [...formData.preferred_countries, country]
      : formData.preferred_countries.filter(c => c !== country);
    
    handleInputChange('preferred_countries', newCountries);
  };

  return (
    <div className="card">
      <h3 style={{ marginBottom: '2rem' }}>Complete Your Profile</h3>
      
      <form onSubmit={handleSubmit}>
        {/* Personal Information */}
        <div style={{ marginBottom: '2rem' }}>
          <h4 style={{ marginBottom: '1rem', color: '#4f46e5' }}>👤 Personal Information</h4>
          
          <div className="form-group">
            <label className="form-label">Age *</label>
            <input
              type="number"
              className="form-input"
              value={formData.age}
              onChange={(e) => handleInputChange('age', e.target.value)}
              min="18"
              max="100"
              required
            />
            {errors.age && <div className="error" style={{ marginTop: '0.5rem' }}>{errors.age}</div>}
          </div>

          <div className="form-group">
            <label className="form-label">Current Citizenship *</label>
            <input
              type="text"
              className="form-input"
              value={formData.current_citizenship}
              onChange={(e) => handleInputChange('current_citizenship', e.target.value)}
              placeholder="e.g., India, United States"
              required
            />
            {errors.current_citizenship && <div className="error" style={{ marginTop: '0.5rem' }}>{errors.current_citizenship}</div>}
          </div>

          <div className="form-group">
            <label className="form-label">Current Residence Country *</label>
            <input
              type="text"
              className="form-input"
              value={formData.current_residence_country}
              onChange={(e) => handleInputChange('current_residence_country', e.target.value)}
              placeholder="e.g., United States, Canada"
              required
            />
            {errors.current_residence_country && <div className="error" style={{ marginTop: '0.5rem' }}>{errors.current_residence_country}</div>}
          </div>

          <div className="form-group">
            <label className="form-label">Marital Status</label>
            <select
              className="form-select"
              value={formData.marital_status}
              onChange={(e) => handleInputChange('marital_status', e.target.value)}
            >
              <option value="Single">Single</option>
              <option value="Married">Married</option>
              <option value="Common-law">Common-law</option>
              <option value="Divorced">Divorced</option>
              <option value="Widowed">Widowed</option>
            </select>
          </div>
        </div>

        {/* Language Proficiency */}
        <div style={{ marginBottom: '2rem' }}>
          <h4 style={{ marginBottom: '1rem', color: '#4f46e5' }}>🗣️ Language Proficiency</h4>
          
          <div className="form-group">
            <label className="form-label">English Test Type</label>
            <select
              className="form-select"
              value={formData.english_test_type}
              onChange={(e) => handleInputChange('english_test_type', e.target.value)}
            >
              <option value="IELTS">IELTS</option>
              <option value="CELPIP">CELPIP</option>
              <option value="PTE">PTE</option>
              <option value="TOEFL">TOEFL</option>
            </select>
          </div>

          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '1rem' }}>
            <div className="form-group">
              <label className="form-label">Reading Score *</label>
              <input
                type="number"
                className="form-input"
                value={formData.english_reading}
                onChange={(e) => handleInputChange('english_reading', e.target.value)}
                min="0"
                max="9"
                step="0.5"
                required
              />
              {errors.english_reading && <div className="error" style={{ marginTop: '0.5rem' }}>{errors.english_reading}</div>}
            </div>

            <div className="form-group">
              <label className="form-label">Writing Score *</label>
              <input
                type="number"
                className="form-input"
                value={formData.english_writing}
                onChange={(e) => handleInputChange('english_writing', e.target.value)}
                min="0"
                max="9"
                step="0.5"
                required
              />
              {errors.english_writing && <div className="error" style={{ marginTop: '0.5rem' }}>{errors.english_writing}</div>}
            </div>

            <div className="form-group">
              <label className="form-label">Speaking Score *</label>
              <input
                type="number"
                className="form-input"
                value={formData.english_speaking}
                onChange={(e) => handleInputChange('english_speaking', e.target.value)}
                min="0"
                max="9"
                step="0.5"
                required
              />
              {errors.english_speaking && <div className="error" style={{ marginTop: '0.5rem' }}>{errors.english_speaking}</div>}
            </div>

            <div className="form-group">
              <label className="form-label">Listening Score *</label>
              <input
                type="number"
                className="form-input"
                value={formData.english_listening}
                onChange={(e) => handleInputChange('english_listening', e.target.value)}
                min="0"
                max="9"
                step="0.5"
                required
              />
              {errors.english_listening && <div className="error" style={{ marginTop: '0.5rem' }}>{errors.english_listening}</div>}
            </div>
          </div>
        </div>

        {/* Financial Information */}
        <div style={{ marginBottom: '2rem' }}>
          <h4 style={{ marginBottom: '1rem', color: '#4f46e5' }}>💰 Financial Information</h4>
          
          <div className="form-group">
            <label className="form-label">Available Funds (USD) *</label>
            <input
              type="number"
              className="form-input"
              value={formData.available_funds_usd}
              onChange={(e) => handleInputChange('available_funds_usd', e.target.value)}
              min="0"
              placeholder="e.g., 25000"
              required
            />
            {errors.available_funds_usd && <div className="error" style={{ marginTop: '0.5rem' }}>{errors.available_funds_usd}</div>}
          </div>

          <div className="form-group">
            <label className="form-label">Current Annual Income (USD)</label>
            <input
              type="number"
              className="form-input"
              value={formData.current_annual_income_usd}
              onChange={(e) => handleInputChange('current_annual_income_usd', e.target.value)}
              min="0"
              placeholder="e.g., 85000"
            />
          </div>
        </div>

        {/* Legal Information */}
        <div style={{ marginBottom: '2rem' }}>
          <h4 style={{ marginBottom: '1rem', color: '#4f46e5' }}>⚖️ Legal Background</h4>
          
          <div className="form-group">
            <label className="form-label">Do you have a criminal record?</label>
            <div style={{ display: 'flex', gap: '1rem', marginTop: '0.5rem' }}>
              <label style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                <input
                  type="radio"
                  name="criminal_record"
                  checked={formData.criminal_record === true}
                  onChange={() => handleInputChange('criminal_record', true)}
                />
                Yes
              </label>
              <label style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                <input
                  type="radio"
                  name="criminal_record"
                  checked={formData.criminal_record === false}
                  onChange={() => handleInputChange('criminal_record', false)}
                />
                No
              </label>
            </div>
          </div>

          <div className="form-group">
            <label className="form-label">Have you ever been refused a visa?</label>
            <div style={{ display: 'flex', gap: '1rem', marginTop: '0.5rem' }}>
              <label style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                <input
                  type="radio"
                  name="visa_refusal_history"
                  checked={formData.visa_refusal_history === true}
                  onChange={() => handleInputChange('visa_refusal_history', true)}
                />
                Yes
              </label>
              <label style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                <input
                  type="radio"
                  name="visa_refusal_history"
                  checked={formData.visa_refusal_history === false}
                  onChange={() => handleInputChange('visa_refusal_history', false)}
                />
                No
              </label>
            </div>
          </div>
        </div>

        {/* Preferences */}
        <div style={{ marginBottom: '2rem' }}>
          <h4 style={{ marginBottom: '1rem', color: '#4f46e5' }}>🎯 Immigration Preferences</h4>
          
          <div className="form-group">
            <label className="form-label">Preferred Countries (select all that apply)</label>
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '0.5rem', marginTop: '0.5rem' }}>
              {['Canada', 'Australia', 'Germany', 'United Kingdom'].map(country => (
                <label key={country} style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                  <input
                    type="checkbox"
                    checked={formData.preferred_countries.includes(country)}
                    onChange={(e) => handleCountryChange(country, e.target.checked)}
                  />
                  {country}
                </label>
              ))}
            </div>
          </div>
        </div>

        {Object.keys(errors).length > 0 && (
          <div className="error" style={{ marginBottom: '1rem' }}>
            Please fill in all required fields correctly before submitting.
          </div>
        )}

        <button
          type="submit"
          className="btn btn-primary"
          disabled={isSubmitting}
          style={{ width: '100%', padding: '16px', fontSize: '1.1rem' }}
        >
          {isSubmitting ? 'Analyzing Your Profile...' : 'Get Immigration Results'}
        </button>
      </form>
    </div>
  );
};

export default ProfileForm;