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
  
  try {
    const response = await axios.post(`${API_BASE_URL}/api/parse-resume`, formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    
    return response.data;
  } catch (error) {
    console.error('Upload error:', error);
    throw error;
  }
};

export const submitCompleteProfile = async (resumeData, additionalInfo) => {
  try {
    const response = await axios.post(`${API_BASE_URL}/api/complete-profile`, {
      resume_data: resumeData,
      additional_info: additionalInfo,
    });
    
    return response.data;
  } catch (error) {
    console.error('Profile submission error:', error);
    throw error;
  }
};

export const generateRoadmap = async (country, profile, matchInfo) => {
  try {
    const response = await axios.post(`${API_BASE_URL}/api/generate-roadmap`, {
      country,
      profile,
      match_info: matchInfo,
    });
    
    return response.data;
  } catch (error) {
    console.error('Roadmap generation error:', error);
    throw error;
  }
};

export default api;