import React from 'react';
import { AlertCircle, X } from 'lucide-react';

const ErrorMessage = ({ message, onClose, type = 'error' }) => {
  const typeStyles = {
    error: 'bg-red-50 border-red-200 text-red-800',
    warning: 'bg-yellow-50 border-yellow-200 text-yellow-800',
    info: 'bg-blue-50 border-blue-200 text-blue-800'
  };

  const iconColor = {
    error: 'text-red-600',
    warning: 'text-yellow-600',
    info: 'text-blue-600'
  };

  return (
    <div className={`${typeStyles[type]} border rounded-lg p-4 flex items-start animate-fade-in`}>
      <AlertCircle className={`w-5 h-5 ${iconColor[type]} mt-0.5 flex-shrink-0`} />
      <div className="ml-3 flex-1">
        <p className="text-sm">{message}</p>
      </div>
      {onClose && (
        <button onClick={onClose} className="ml-3 flex-shrink-0">
          <X className={`w-5 h-5 ${iconColor[type]} hover:opacity-70`} />
        </button>
      )}
    </div>
  );
};

export default ErrorMessage;