export const formatCurrency = (amount) => {
  return new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: 'USD',
    minimumFractionDigits: 0,
  }).format(amount);
};

export const getEligibilityColor = (status) => {
  const colors = {
    'Eligible': 'bg-green-100 text-green-800 border-green-300',
    'Likely': 'bg-blue-100 text-blue-800 border-blue-300',
    'Possible': 'bg-yellow-100 text-yellow-800 border-yellow-300',
    'Not Eligible': 'bg-red-100 text-red-800 border-red-300',
  };
  return colors[status] || 'bg-gray-100 text-gray-800 border-gray-300';
};

export const getCountryFlag = (country) => {
  const flags = {
    'Canada': '🇨🇦',
    'Australia': '🇦🇺',
    'Germany': '🇩🇪',
    'United Kingdom': '🇬🇧',
  };
  return flags[country] || '🌍';
};

export const formatPoints = (points) => {
  if (typeof points === 'number') {
    return points.toFixed(0);
  }
  return points;
};

export const getConfidenceColor = (confidence) => {
  const colors = {
    'Very High': 'text-green-600',
    'High': 'text-green-500',
    'Good': 'text-blue-500',
    'Medium': 'text-yellow-500',
    'Moderate': 'text-orange-500',
    'Low': 'text-red-500',
  };
  return colors[confidence] || 'text-gray-500';
};

export const formatTimeline = (timeline) => {
  if (typeof timeline === 'string') {
    return timeline;
  }
  return `${timeline} months`;
};