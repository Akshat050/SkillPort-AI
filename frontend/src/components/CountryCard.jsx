import React from 'react';
import { ExternalLink, TrendingUp, Clock, DollarSign, Users } from 'lucide-react';
import { getEligibilityColor, getCountryFlag, formatCurrency, formatPoints, getConfidenceColor } from '../utils/helpers';

const CountryCard = ({ country, onViewDetails, onGenerateRoadmap }) => {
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
    weaknesses = []
  } = country;

  const flag = getCountryFlag(countryName);
  const eligibilityColorClass = getEligibilityColor(eligibility_status);
  const confidenceColorClass = getConfidenceColor(confidence);

  return (
    <div className="card hover:shadow-2xl transition-all duration-300 transform hover:-translate-y-1">
      {/* Header */}
      <div className="flex items-center justify-between mb-4">
        <div className="flex items-center space-x-3">
          <span className="text-3xl">{flag}</span>
          <div>
            <h3 className="text-xl font-bold text-gray-900">{countryName}</h3>
            <p className="text-sm text-gray-600">{likely_program}</p>
          </div>
        </div>
        <div className="text-right">
          <div className="text-2xl font-bold text-primary-600">{match_score}/100</div>
          <div className="text-xs text-gray-500">Match Score</div>
        </div>
      </div>

      {/* Status Badge */}
      <div className={`inline-flex items-center px-3 py-1 rounded-full text-sm font-medium border mb-4 ${eligibilityColorClass}`}>
        {eligibility_status}
      </div>

      {/* Key Metrics */}
      <div className="grid grid-cols-2 gap-4 mb-4">
        <div className="bg-gray-50 rounded-lg p-3">
          <div className="flex items-center text-gray-600 mb-1">
            <TrendingUp className="w-4 h-4 mr-1" />
            <span className="text-xs">Confidence</span>
          </div>
          <div className={`font-semibold ${confidenceColorClass}`}>{confidence}</div>
        </div>
        
        <div className="bg-gray-50 rounded-lg p-3">
          <div className="flex items-center text-gray-600 mb-1">
            <Users className="w-4 h-4 mr-1" />
            <span className="text-xs">Success Rate</span>
          </div>
          <div className="font-semibold text-gray-900">
            {Math.round(success_probability * 100)}%
          </div>
        </div>

        <div className="bg-gray-50 rounded-lg p-3">
          <div className="flex items-center text-gray-600 mb-1">
            <Clock className="w-4 h-4 mr-1" />
            <span className="text-xs">Timeline</span>
          </div>
          <div className="font-semibold text-gray-900">{estimated_timeline}</div>
        </div>

        <div className="bg-gray-50 rounded-lg p-3">
          <div className="flex items-center text-gray-600 mb-1">
            <DollarSign className="w-4 h-4 mr-1" />
            <span className="text-xs">Est. Cost</span>
          </div>
          <div className="font-semibold text-gray-900">
            {formatCurrency(estimated_cost)}
          </div>
        </div>
      </div>

      {/* Points Display */}
      {points_calculation && points_calculation.total_points !== undefined && (
        <div className="bg-primary-50 border border-primary-200 rounded-lg p-3 mb-4">
          <div className="flex justify-between items-center">
            <span className="text-sm font-medium text-primary-800">Points Score</span>
            <span className="text-lg font-bold text-primary-900">
              {formatPoints(points_calculation.total_points)}
              {points_calculation.minimum_required && (
                <span className="text-sm font-normal text-primary-700">
                  /{formatPoints(points_calculation.minimum_required)}
                </span>
              )}
            </span>
          </div>
        </div>
      )}

      {/* Strengths & Weaknesses */}
      <div className="space-y-3 mb-6">
        {strengths.length > 0 && (
          <div>
            <h4 className="text-sm font-medium text-green-800 mb-2">💪 Strengths</h4>
            <ul className="text-sm text-green-700 space-y-1">
              {strengths.slice(0, 2).map((strength, index) => (
                <li key={index} className="flex items-start">
                  <span className="text-green-500 mr-2">•</span>
                  <span>{strength}</span>
                </li>
              ))}
            </ul>
          </div>
        )}

        {weaknesses.length > 0 && (
          <div>
            <h4 className="text-sm font-medium text-orange-800 mb-2">⚠️ Areas to Improve</h4>
            <ul className="text-sm text-orange-700 space-y-1">
              {weaknesses.slice(0, 2).map((weakness, index) => (
                <li key={index} className="flex items-start">
                  <span className="text-orange-500 mr-2">•</span>
                  <span>{weakness}</span>
                </li>
              ))}
            </ul>
          </div>
        )}
      </div>

      {/* Action Buttons */}
      <div className="flex space-x-3">
        <button
          onClick={() => onViewDetails(country)}
          className="flex-1 btn-secondary text-sm py-2"
        >
          View Details
        </button>
        <button
          onClick={() => onGenerateRoadmap(country)}
          className="flex-1 btn-primary text-sm py-2"
        >
          Get Roadmap
        </button>
      </div>
    </div>
  );
};

export default CountryCard;