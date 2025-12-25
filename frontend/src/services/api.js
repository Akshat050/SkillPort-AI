import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const uploadResume = async (file) => {
  const formData = new FormData();
  formData.append('file', file);
  
  const response = await api.post('/api/parse-resume', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });
  
  return response.data;
};

export const submitCompleteProfile = async (resumeData, additionalInfo) => {
  const response = await api.post('/api/complete-profile', {
    resume_data: resumeData,
    additional_info: additionalInfo,
  });
  
  return response.data;
};

export const generateRoadmap = async (country, profile, matchInfo) => {
  const response = await api.post('/api/generate-roadmap', {
    country,
    profile,
    match_info: matchInfo,
  });
  
  return response.data;
};

export const validateProfile = async (additionalInfo) => {
  const response = await api.post('/api/validate-profile', additionalInfo);
  return response.data;
};

export const getHealthCheck = async () => {
  const response = await api.get('/api/health');
  return response.data;
};

export default api;