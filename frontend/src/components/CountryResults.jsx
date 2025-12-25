import React, { useState } from 'react';

const CountryResults = ({ results, resumeData, onBack }) => {
  const [selectedCountry, setSelectedCountry] = useState(null);
  const { matches = [], summary = {} } = results;

  const getCountryFlag = (country) => {
    const flags = {
      'Canada': '🇨🇦',
      'Australia': '🇦🇺', 
      'Germany': '🇩🇪',
      'United Kingdom': '🇬🇧',
    };
    return flags[country] || '🌍';
  };

  const getStatusClass = (status) => {
    const classes = {
      'Eligible': 'status-eligible',
      'Likely': 'status-likely',
      'Possible': 'status-possible',
      'Not Eligible': 'status-not-eligible',
    };
    return `status-badge ${classes[status] || ''}`;
  };

  const formatCurrency = (amount) => {
    return new Intl.NumberFormat('en-US', {
      style: 'currency',
      currency: 'USD',
      minimumFractionDigits: 0,
    }).format(amount);
  };

  if (selectedCountry) {
    return (
      <div className="container" style={{ padding: '2rem 0' }}>
        <button 
          onClick={() => setSelectedCountry(null)}
          className="btn btn-secondary mb-4"
        >
          ← Back to Results
        </button>
        
        <div className="card">
          <div className="country-header">
            <div style={{ display: 'flex', alignItems: 'center' }}>
              <span className="country-flag">{getCountryFlag(selectedCountry.country)}</span>
              <div>
                <h2 className="country-name">{selectedCountry.country}</h2>
                <p style={{ color: '#64748b' }}>{selectedCountry.likely_program}</p>
              </div>
            </div>
            <div className="match-score">{selectedCountry.match_score}/100</div>
          </div>

          <div className={getStatusClass(selectedCountry.eligibility_status)}>
            {selectedCountry.eligibility_status}
          </div>

          <div className="metrics-grid" style={{ gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', margin: '2rem 0' }}>
            <div className="metric">
              <div className="metric-label">Confidence</div>
              <div className="metric-value">{selectedCountry.confidence}</div>
            </div>
            <div className="metric">
              <div className="metric-label">Success Rate</div>
              <div className="metric-value">{Math.round(selectedCountry.success_probability * 100)}%</div>
            </div>
            <div className="metric">
              <div className="metric-label">Timeline</div>
              <div className="metric-value">{selectedCountry.estimated_timeline}</div>
            </div>
            <div className="metric">
              <div className="metric-label">Est. Cost</div>
              <div className="metric-value">{formatCurrency(selectedCountry.estimated_cost)}</div>
            </div>
          </div>

          {selectedCountry.points_calculation && selectedCountry.points_calculation.total_points !== undefined && (
            <div style={{ background: '#eff6ff', border: '1px solid #bfdbfe', borderRadius: '8px', padding: '1rem', margin: '1rem 0' }}>
              <h4 style={{ marginBottom: '1rem' }}>Points Breakdown</h4>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
                <span style={{ fontWeight: 'bold' }}>Total Points</span>
                <span style={{ fontSize: '1.5rem', fontWeight: 'bold', color: '#4f46e5' }}>
                  {selectedCountry.points_calculation.total_points}
                  {selectedCountry.points_calculation.minimum_required && (
                    <span style={{ fontSize: '1rem', color: '#64748b' }}>
                      /{selectedCountry.points_calculation.minimum_required}
                    </span>
                  )}
                </span>
              </div>
              
              {selectedCountry.points_calculation.breakdown && (
                <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '0.5rem' }}>
                  {Object.entries(selectedCountry.points_calculation.breakdown).map(([category, points]) => (
                    <div key={category} style={{ display: 'flex', justifyContent: 'space-between', padding: '0.5rem 0', borderBottom: '1px solid #e5e7eb' }}>
                      <span style={{ textTransform: 'capitalize' }}>{category.replace(/_/g, ' ')}</span>
                      <span style={{ fontWeight: 'bold' }}>{points} pts</span>
                    </div>
                  ))}
                </div>
              )}
            </div>
          )}

          {selectedCountry.strengths && selectedCountry.strengths.length > 0 && (
            <div style={{ marginBottom: '2rem' }}>
              <h4 style={{ color: '#059669', marginBottom: '1rem' }}>💪 Your Strengths</h4>
              <ul style={{ listStyle: 'none', padding: 0 }}>
                {selectedCountry.strengths.map((strength, index) => (
                  <li key={index} style={{ display: 'flex', alignItems: 'flex-start', marginBottom: '0.5rem' }}>
                    <span style={{ color: '#059669', marginRight: '0.5rem' }}>✓</span>
                    <span>{strength}</span>
                  </li>
                ))}
              </ul>
            </div>
          )}

          {selectedCountry.weaknesses && selectedCountry.weaknesses.length > 0 && (
            <div style={{ marginBottom: '2rem' }}>
              <h4 style={{ color: '#d97706', marginBottom: '1rem' }}>⚠️ Areas to Improve</h4>
              <ul style={{ listStyle: 'none', padding: 0 }}>
                {selectedCountry.weaknesses.map((weakness, index) => (
                  <li key={index} style={{ display: 'flex', alignItems: 'flex-start', marginBottom: '0.5rem' }}>
                    <span style={{ color: '#d97706', marginRight: '0.5rem' }}>!</span>
                    <span>{weakness}</span>
                  </li>
                ))}
              </ul>
            </div>
          )}

          {selectedCountry.next_steps && selectedCountry.next_steps.length > 0 && (
            <div>
              <h4 style={{ marginBottom: '1rem' }}>📋 Next Steps</h4>
              <ol style={{ paddingLeft: '1.5rem' }}>
                {selectedCountry.next_steps.map((step, index) => (
                  <li key={index} style={{ marginBottom: '0.5rem' }}>{step}</li>
                ))}
              </ol>
            </div>
          )}
        </div>
      </div>
    );
  }

  return (
    <div className="container" style={{ padding: '2rem 0' }}>
      <div className="text-center mb-8">
        <h2 style={{ fontSize: '2.5rem', marginBottom: '1rem' }}>🏆 Your Immigration Assessment</h2>
        <p style={{ fontSize: '1.1rem', color: '#64748b', maxWidth: '600px', margin: '0 auto' }}>
          Based on your profile, here are your best immigration opportunities using real government calculators.
        </p>
      </div>

      {/* Summary Stats */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(150px, 1fr))', gap: '1rem', marginBottom: '2rem' }}>
        <div style={{ background: '#dcfce7', border: '1px solid #bbf7d0', borderRadius: '8px', padding: '1rem', textAlign: 'center' }}>
          <div style={{ fontSize: '2rem', fontWeight: 'bold', color: '#166534' }}>{summary.eligible || 0}</div>
          <div style={{ fontSize: '0.9rem', color: '#166534' }}>Eligible</div>
        </div>
        <div style={{ background: '#dbeafe', border: '1px solid #93c5fd', borderRadius: '8px', padding: '1rem', textAlign: 'center' }}>
          <div style={{ fontSize: '2rem', fontWeight: 'bold', color: '#1e40af' }}>{summary.likely || 0}</div>
          <div style={{ fontSize: '0.9rem', color: '#1e40af' }}>Likely</div>
        </div>
        <div style={{ background: '#fef3c7', border: '1px solid #fcd34d', borderRadius: '8px', padding: '1rem', textAlign: 'center' }}>
          <div style={{ fontSize: '2rem', fontWeight: 'bold', color: '#92400e' }}>{summary.possible || 0}</div>
          <div style={{ fontSize: '0.9rem', color: '#92400e' }}>Possible</div>
        </div>
        <div style={{ background: '#fee2e2', border: '1px solid #fca5a5', borderRadius: '8px', padding: '1rem', textAlign: 'center' }}>
          <div style={{ fontSize: '2rem', fontWeight: 'bold', color: '#dc2626' }}>{summary.not_eligible || 0}</div>
          <div style={{ fontSize: '0.9rem', color: '#dc2626' }}>Not Eligible</div>
        </div>
      </div>

      {/* Results Grid */}
      <div className="results-grid">
        {matches.map((match, index) => (
          <div key={match.country} className="card country-card">
            <div className="country-header">
              <div style={{ display: 'flex', alignItems: 'center' }}>
                <span className="country-flag">{getCountryFlag(match.country)}</span>
                <div>
                  <h3 className="country-name">{match.country}</h3>
                  <p style={{ fontSize: '0.9rem', color: '#64748b' }}>{match.likely_program}</p>
                </div>
              </div>
              <div className="match-score">{match.match_score}/100</div>
            </div>

            <div className={getStatusClass(match.eligibility_status)}>
              {match.eligibility_status}
            </div>

            <div className="metrics-grid">
              <div className="metric">
                <div className="metric-label">Confidence</div>
                <div className="metric-value">{match.confidence}</div>
              </div>
              <div className="metric">
                <div className="metric-label">Success Rate</div>
                <div className="metric-value">{Math.round(match.success_probability * 100)}%</div>
              </div>
              <div className="metric">
                <div className="metric-label">Timeline</div>
                <div className="metric-value">{match.estimated_timeline}</div>
              </div>
              <div className="metric">
                <div className="metric-label">Est. Cost</div>
                <div className="metric-value">{formatCurrency(match.estimated_cost)}</div>
              </div>
            </div>

            {match.points_calculation && match.points_calculation.total_points !== undefined && (
              <div style={{ background: '#f8fafc', borderRadius: '8px', padding: '0.75rem', margin: '1rem 0' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                  <span style={{ fontSize: '0.9rem', fontWeight: '500' }}>Points Score</span>
                  <span style={{ fontWeight: 'bold', color: '#4f46e5' }}>
                    {match.points_calculation.total_points}
                    {match.points_calculation.minimum_required && (
                      <span style={{ fontSize: '0.8rem', color: '#64748b' }}>
                        /{match.points_calculation.minimum_required}
                      </span>
                    )}
                  </span>
                </div>
              </div>
            )}

            <div style={{ display: 'flex', gap: '0.5rem', marginTop: '1rem' }}>
              <button
                onClick={() => setSelectedCountry(match)}
                className="btn btn-secondary"
                style={{ flex: 1, fontSize: '0.9rem', padding: '8px 16px' }}
              >
                View Details
              </button>
              <button
                className="btn btn-primary"
                style={{ flex: 1, fontSize: '0.9rem', padding: '8px 16px' }}
              >
                Get Roadmap
              </button>
            </div>
          </div>
        ))}
      </div>

      <div className="text-center mt-8">
        <button onClick={onBack} className="btn btn-primary">
          Start New Assessment
        </button>
      </div>

      <div className="text-center mt-4">
        <p style={{ fontSize: '0.9rem', color: '#64748b' }}>
          Results calculated using official government immigration calculators. 
          Consult with immigration professionals for personalized advice.
        </p>
      </div>
    </div>
  );
};

export default CountryResults;