import React, { useState } from 'react';
import { uploadResume } from '../api';

const ResumeUpload = ({ onResumeUploaded, resumeData }) => {
  const [isDragging, setIsDragging] = useState(false);
  const [isUploading, setIsUploading] = useState(false);
  const [error, setError] = useState(null);

  const handleDragOver = (e) => {
    e.preventDefault();
    setIsDragging(true);
  };

  const handleDragLeave = (e) => {
    e.preventDefault();
    setIsDragging(false);
  };

  const handleDrop = (e) => {
    e.preventDefault();
    setIsDragging(false);
    
    const files = Array.from(e.dataTransfer.files);
    if (files.length > 0) {
      handleFileUpload(files[0]);
    }
  };

  const handleFileSelect = (e) => {
    const file = e.target.files[0];
    if (file) {
      handleFileUpload(file);
    }
  };

  const handleFileUpload = async (file) => {
    // Validate file type - be more permissive for testing
    const allowedTypes = [
      'application/pdf', 
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
      'application/msword',
      'text/plain',
      'application/octet-stream'  // Some browsers send this for various files
    ];
    
    const allowedExtensions = ['.pdf', '.docx', '.doc', '.txt'];
    const fileExtension = file.name.toLowerCase().substring(file.name.lastIndexOf('.'));
    
    if (!allowedTypes.includes(file.type) && !allowedExtensions.includes(fileExtension)) {
      setError('Please upload a PDF, DOCX, DOC, or TXT file.');
      return;
    }

    // Validate file size (10MB limit)
    if (file.size > 10 * 1024 * 1024) {
      setError('File size must be less than 10MB.');
      return;
    }

    setIsUploading(true);
    setError(null);

    try {
      console.log('Uploading file:', file.name, 'Type:', file.type, 'Size:', file.size);
      const result = await uploadResume(file);
      console.log('Upload result:', result);
      
      if (result.success && result.data) {
        onResumeUploaded(result.data);
      } else {
        setError('Failed to parse resume. Please try again.');
      }
    } catch (err) {
      console.error('Upload error:', err);
      const errorMessage = err.response?.data?.error || err.response?.data?.detail || err.message || 'Failed to upload resume. Please try again.';
      setError(errorMessage);
    } finally {
      setIsUploading(false);
    }
  };

  if (resumeData) {
    return (
      <div className="card">
        <div className="success">
          <strong>✅ Resume Uploaded Successfully!</strong>
          <div style={{ marginTop: '8px', fontSize: '0.9rem' }}>
            Extracted {resumeData.skills ? Object.keys(resumeData.skills).length : 0} skill categories, 
            {resumeData.experience?.length || resumeData.experiences?.length || 0} work experiences, 
            and {resumeData.education?.length || 0} education entries.
          </div>
        </div>
        
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '1rem', marginTop: '1rem' }}>
          <div>
            <strong>Experience:</strong> {resumeData.total_experience_years || resumeData.summary?.estimated_experience_years || 0} years
          </div>
          <div>
            <strong>Education:</strong> {resumeData.summary?.education_level || 'N/A'}
          </div>
          <div>
            <strong>Field:</strong> {resumeData.primary_field || resumeData.summary?.primary_field || 'N/A'}
          </div>
        </div>

        <button
          onClick={() => onResumeUploaded(null)}
          className="btn btn-secondary mt-4"
          style={{ fontSize: '0.9rem' }}
        >
          Upload Different Resume
        </button>
      </div>
    );
  }

  return (
    <div className="card">
      <h3 style={{ marginBottom: '1rem' }}>Upload Your Resume</h3>
      
      {error && (
        <div className="error">
          {error}
        </div>
      )}

      {isUploading ? (
        <div className="loading">
          <div className="spinner"></div>
          <p>Parsing your resume with AI...</p>
        </div>
      ) : (
        <div
          className={`upload-area ${isDragging ? 'dragover' : ''}`}
          onDragOver={handleDragOver}
          onDragLeave={handleDragLeave}
          onDrop={handleDrop}
          onClick={() => document.getElementById('resume-upload').click()}
        >
          <div style={{ fontSize: '3rem', marginBottom: '1rem' }}>📄</div>
          <h4 style={{ marginBottom: '0.5rem' }}>
            {isDragging ? 'Drop your resume here' : 'Upload your resume'}
          </h4>
          <p style={{ color: '#64748b', marginBottom: '1rem' }}>
            Drag and drop your resume, or click to browse
          </p>
          
          <input
            type="file"
            accept=".pdf,.docx,.doc,.txt"
            onChange={handleFileSelect}
            style={{ display: 'none' }}
            id="resume-upload"
          />
          
          <button className="btn btn-primary">
            📁 Choose File
          </button>
          
          <p style={{ fontSize: '0.8rem', color: '#64748b', marginTop: '1rem' }}>
            Supports PDF, DOCX, DOC, and TXT files up to 10MB
          </p>
        </div>
      )}
    </div>
  );
};

export default ResumeUpload;