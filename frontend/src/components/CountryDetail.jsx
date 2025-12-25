import React from 'react';
import { ArrowLeft, ExternalLink, CheckCircle, AlertTriangle, TrendingUp, Clock, DollarSign, Users, Calculator } from 'lucide-react';
import { getEligibilityColor, getCountryFlag, formatCurrency, formatPoints, getConfidenceColor } from '../utils/helpers';
import { countryInfo } from '../data/countries';

const CountryDetail = ({ country, onBack, onGenerateRoadmap }) => {
  const {
    country: countryName,
    match_score,
    eligibility_status,
    confidence,
    points_calculation,
    likely_program,
    estimated_timeline,
    estimated_cost,
    success_probability,
    strengths = [],
    weaknesses = [],
    next_steps = [],
    sources = []
  } = country;

  const flag = getCountryFlag(countryName);
  const eligibilityColorClass = getEligibilityColor(eligibility_status);
  const confidenceColorClass = getConfidenceColor(confidence);
  const info = countryInfo[countryName] || {};

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      {/* Header */}
      <div className="flex items-center mb-6">
        <button
          onClick={onBack}
          className="flex items-center text-gray-600 hover:text-gray-900 mr-4"
        >
          <ArrowLeft className="w-5 h-5 mr-1" />
          Back to Results
        </button>
      </div>

      {/* Country Header */}
      <div className="card mb-6">
        <div className="flex items-center justify-between mb-6">
          <div className="flex items-center space-x-4">
            <span className="text-5xl">{flag}</span>
            <div>
              <h1 className="text-3xl font-bold text-gray-900">{countryName}</h1>
              <p className="text-lg text-gray-600">{info.description}</p>
              <p className="text-sm text-gray-500">{likely_program}</p>
            </div>
          </div>
          <div className="text-right">
            <div className="text-4xl font-bold text-primary-600">{match_score}/100</div>
            <div className="text-sm text-gray-500">Overall Match</div>
          </div>
        </div>

        <div className={`inline-flex items-center px-4 py-2 rounded-full text-lg font-medium border ${eligibilityColorClass}`}>
          {eligibility_status}
        </div>
      </div>

      {/* Key Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 mb-6">
        <div className="card">
          <div className="flex items-center text-gray-600 mb-2">
            <TrendingUp className="w-5 h-5 mr-2" />
            <span className="text-sm font-medium">Confidence Level</span>
          </div>
          <div className={`text-xl font-bold ${confidenceColorClass}`}>{confidence}</div>
        </div>

        <div className="card">
          <div className="flex items-center text-gray-600 mb-2">
            <Users className="w-5 h-5 mr-2" />
            <span className="text-sm font-medium">Success Probability</span>
          </div>
          <div className="text-xl font-bold text-gray-900">
            {Math.round(success_probability * 100)}%
          </div>
        </div>

        <div className="card">
          <div className="flex items-center text-gray-600 mb-2">
            <Clock className="w-5 h-5 mr-2" />
            <span className="text-sm font-medium">Processing Time</span>
          </div>
          <div className="text-xl font-bold text-gray-900">{estimated_timeline}</div>
        </div>

        <div className="card">
          <div className="flex items-center text-gray-600 mb-2">
            <DollarSign className="w-5 h-5 mr-2" />
            <span className="text-sm font-medium">Estimated Cost</span>
          </div>
          <div className="text-xl font-bold text-gray-900">
            {formatCurrency(estimated_cost)}
          </div>
        </div>
      </div>

      {/* Points Breakdown */}
      {points_calculation && (
        <div className="card mb-6">
          <div className="flex items-center mb-4">
            <Calculator className="w-6 h-6 text-primary-600 mr-3" />
            <h3 className="text-xl font-semibold text-gray-900">Points Calculation</h3>
          </div>

          <div className="bg-primary-50 border border-primary-200 rounded-lg p-4 mb-4">
            <div className="flex justify-between items-center">
              <span className="text-lg font-medium text-primary-800">Total Points</span>
              <span className="text-2xl font-bold text-primary-900">
                {formatPoints(points_calculation.total_points)}
                {points_calculation.minimum_required && (
                  <span className="text-lg font-normal text-primary-700">
                    /{formatPoints(points_calculation.minimum_required)} required
                  </span>
                )}
              </span>
            </div>
          </div>

          {points_calculation.breakdown && (
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {Object.entries(points_calculation.breakdown).map(([category, points]) => (
                <div key={category} className="flex justify-between items-center py-2 border-b border-gray-200">
                  <span className="text-gray-700 capitalize">
                    {category.replace(/_/g, ' ')}
                  </span>
                  <span className="font-semibold text-gray-900">
                    {formatPoints(points)} pts
                  </span>
                </div>
              ))}
            </div>
          )}
        </div>
      )}

      {/* Strengths and Weaknesses */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
        {/* Strengths */}
        {strengths.length > 0 && (
          <div className="card">
            <div className="flex items-center mb-4">
              <CheckCircle className="w-6 h-6 text-green-600 mr-3" />
              <h3 className="text-xl font-semibold text-gray-900">Your Strengths</h3>
            </div>
            <ul className="space-y-3">
              {strengths.map((strength, index) => (
                <li key={index} className="flex items-start">
                  <span className="text-green-500 mr-3 mt-1">✓</span>
                  <span className="text-gray-700">{strength}</span>
                </li>
              ))}
            </ul>
          </div>
        )}

        {/* Weaknesses */}
        {weaknesses.length > 0 && (
          <div className="card">
            <div className="flex items-center mb-4">
              <AlertTriangle className="w-6 h-6 text-orange-600 mr-3" />
              <h3 className="text-xl font-semibold text-gray-900">Areas to Improve</h3>
            </div>
            <ul className="space-y-3">
              {weaknesses.map((weakness, index) => (
                <li key={index} className="flex items-start">
                  <span className="text-orange-500 mr-3 mt-1">!</span>
                  <span className="text-gray-700">{weakness}</span>
                </li>
              ))}
            </ul>
          </div>
        )}
      </div>

      {/* Next Steps */}
      {next_steps.length > 0 && (
        <div className="card mb-6">
          <h3 className="text-xl font-semibold text-gray-900 mb-4">Recommended Next Steps</h3>
          <ol className="space-y-3">
            {next_steps.map((step, index) => (
              <li key={index} className="flex items-start">
                <span className="bg-primary-600 text-white rounded-full w-6 h-6 flex items-center justify-center text-sm font-medium mr-3 mt-0.5 flex-shrink-0">
                  {index + 1}
                </span>
                <span className="text-gray-700">{step}</span>
              </li>
            ))}
          </ol>
        </div>
      )}

      {/* Country Highlights */}
      {info.highlights && (
        <div className="card mb-6">
          <h3 className="text-xl font-semibold text-gray-900 mb-4">Why {countryName}?</h3>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {info.highlights.map((highlight, index) => (
              <div key={index} className="flex items-center">
                <span className="text-primary-500 mr-3">★</span>
                <span className="text-gray-700">{highlight}</span>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Action Buttons */}
      <div className="flex flex-col sm:flex-row gap-4 mb-6">
        <button
          onClick={() => onGenerateRoadmap(country)}
          className="btn-primary flex-1 flex items-center justify-center"
        >
          Generate Personalized Roadmap
        </button>
        {info.website && (
          <a
            href={info.website}
            target="_blank"
            rel="noopener noreferrer"
            className="btn-secondary flex-1 flex items-center justify-center"
          >
            Official Website
            <ExternalLink className="w-4 h-4 ml-2" />
          </a>
        )}
      </div>

      {/* Sources */}
      {sources.length > 0 && (
        <div className="card">
          <h4 className="text-lg font-semibold text-gray-900 mb-3">Data Sources</h4>
          <ul className="space-y-2">
            {sources.map((source, index) => (
              <li key={index}>
                <a
                  href={source}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="text-primary-600 hover:text-primary-800 text-sm flex items-center"
                >
                  {source}
                  <ExternalLink className="w-3 h-3 ml-1" />
                </a>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
};

export default CountryDetail;