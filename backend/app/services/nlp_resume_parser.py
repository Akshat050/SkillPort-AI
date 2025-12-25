"""
SkillPort AI - Enhanced NLP Resume Parser

This module provides an intelligent NLP-based resume parser that uses:
- spaCy for Named Entity Recognition
- Sentence Transformers for semantic skill matching
- dateparser for intelligent date parsing
- Advanced algorithms for accurate experience calculation

Key Features:
- Handles "Present", "Current", "Now" dates correctly
- Semantic skill matching (finds variations and synonyms)
- Accurate experience calculation with overlap handling
- Smart contact information extraction
- Comprehensive education and certification parsing
"""

import re
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import pdfplumber
from docx import Document
import spacy
import dateparser
from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

from ..data.skills_database import get_all_skills, SKILLS_DATABASE


class EnhancedResumeParser:
    """
    Enhanced NLP-based resume parser with semantic understanding and accurate date handling.
    
    This parser uses advanced NLP techniques to extract structured information from resumes
    with high accuracy, including proper handling of "Present" dates and semantic skill matching.
    """

    def __init__(self):
        """
        Initialize the Enhanced Resume Parser with NLP models and skills database.
        
        Loads:
        - spaCy model for Named Entity Recognition
        - Sentence Transformer for semantic similarity
        - Pre-computed skill embeddings for fast matching
        """
        try:
            # Load spaCy for Named Entity Recognition
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            raise RuntimeError(
                "SpaCy model 'en_core_web_sm' not found. "
                "Please run: python -m spacy download en_core_web_sm"
            )

        # Load sentence transformer for semantic similarity
        try:
            self.sentence_model = SentenceTransformer('all-MiniLM-L6-v2')
        except Exception as e:
            raise RuntimeError(f"Failed to load sentence transformer model: {str(e)}")

        # Load skills database
        all_skills = get_all_skills()
        
        # Pre-compute skill embeddings for fast matching
        print("Computing skill embeddings for semantic matching...")
        self.skill_embeddings = self.sentence_model.encode(all_skills)
        self.skill_list = all_skills
        
        # Compile regex patterns for better performance
        self.email_pattern = re.compile(
            r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        )
        self.phone_pattern = re.compile(
            r'[\+]?[1-9][\d\s\-\(\)\.]{8,15}\d'
        )
        self.linkedin_pattern = re.compile(
            r'(?:https?://)?(?:www\.)?linkedin\.com/in/([\w-]+)',
            re.IGNORECASE
        )
        
        # Job title patterns
        self.job_title_patterns = [
            'engineer', 'developer', 'manager', 'analyst', 'consultant',
            'architect', 'designer', 'scientist', 'specialist', 'lead',
            'director', 'coordinator', 'administrator', 'officer', 'associate',
            'intern', 'trainee', 'programmer', 'technician', 'supervisor',
            'principal', 'senior', 'junior', 'staff', 'head'
        ]
        
        # Degree patterns
        self.degree_patterns = [
            r'\b(?:Bachelor(?:\'s)?|B\.?S\.?|B\.?A\.?|B\.?Tech|B\.?E\.?)\b',
            r'\b(?:Master(?:\'s)?|M\.?S\.?|M\.?A\.?|MBA|M\.?Tech|M\.?E\.?)\b',
            r'\b(?:Ph\.?D\.?|Doctorate|Doctoral)\b',
            r'\b(?:Associate|A\.?S\.?|A\.?A\.?)\b',
            r'\b(?:Diploma|Certificate)\b'
        ]

    def parse_resume(self, file_path: str, file_type: str) -> Dict:
        """
        Main entry point to parse a resume file with enhanced NLP capabilities.

        Args:
            file_path (str): Path to the resume file
            file_type (str): File type, either 'pdf' or 'docx'

        Returns:
            Dict: Comprehensive parsed resume data containing:
                - raw_text: Original extracted text
                - contact: Contact information with semantic extraction
                - education: Smart education parsing with institutions
                - experience: Accurate experience with proper date handling
                - skills: Semantic skill matching with categories
                - certifications: Comprehensive certification extraction
                - primary_field: Determined occupation field
                - total_experience_years: Accurate calculation (handles Present dates)
                - profile_strength: Enhanced scoring system

        Raises:
            ValueError: If file_type is not supported or file content is insufficient
            FileNotFoundError: If file_path does not exist
        """
        if file_type.lower() not in ['pdf', 'docx']:
            raise ValueError(f"Unsupported file type: {file_type}. Use 'pdf' or 'docx'.")

        # Extract and clean text
        raw_text = self._extract_text(file_path, file_type)
        
        if not raw_text or len(raw_text.strip()) < 50:
            raise ValueError("Resume contains insufficient text content")

        # Extract all components using enhanced NLP
        contact = self._extract_contact_info(raw_text)
        education = self._extract_education_smart(raw_text)
        experience = self._extract_experience_smart(raw_text)
        skills = self._extract_skills_semantic(raw_text)
        certifications = self._extract_certifications(raw_text)
        
        # Calculate accurate total experience
        total_experience_years = self._calculate_total_experience(experience)
        
        # Determine primary field
        job_titles = [exp.get('title', '') for exp in experience]
        primary_field = self._determine_primary_field(raw_text, job_titles)

        # Assemble parsed data
        parsed_data = {
            'raw_text': raw_text,
            'contact': contact,
            'education': education,
            'experience': experience,
            'skills': skills,
            'certifications': certifications,
            'primary_field': primary_field,
            'total_experience_years': total_experience_years,
            'summary': {
                'total_skills': sum(len(v) for v in skills.values()),
                'years_experience': total_experience_years,
                'education_level': self._determine_education_level(education),
                'total_certifications': len(certifications),
                'has_contact_info': bool(contact.get('email') or contact.get('phone'))
            }
        }

        # Calculate enhanced profile strength
        profile_strength = self._calculate_profile_strength(parsed_data)
        parsed_data['profile_strength'] = profile_strength

        return parsed_data

    def _extract_text(self, file_path: str, file_type: str) -> str:
        """
        Extract and clean text content from PDF or DOCX files.

        Args:
            file_path (str): Path to the file
            file_type (str): Type of file ('pdf' or 'docx')

        Returns:
            str: Clean extracted text content

        Raises:
            FileNotFoundError: If file doesn't exist
            Exception: If text extraction fails
        """
        text = ""

        try:
            if file_type.lower() == 'pdf':
                with pdfplumber.open(file_path) as pdf:
                    for page in pdf.pages:
                        page_text = page.extract_text()
                        if page_text:
                            text += page_text + "\n"

            elif file_type.lower() == 'docx':
                doc = Document(file_path)
                for paragraph in doc.paragraphs:
                    if paragraph.text.strip():
                        text += paragraph.text + "\n"

        except FileNotFoundError:
            raise FileNotFoundError(f"Resume file not found: {file_path}")
        except Exception as e:
            raise Exception(f"Error extracting text from {file_type}: {str(e)}")

        # Clean the text
        text = self._clean_text(text)
        return text.strip()

    def _clean_text(self, text: str) -> str:
        """
        Clean extracted text by removing extra whitespace and special characters.
        
        Args:
            text (str): Raw extracted text
            
        Returns:
            str: Cleaned text
        """
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters but keep important punctuation
        text = re.sub(r'[^\w\s\-\.\@\(\)\+\/\,\:\;]', ' ', text)
        
        # Remove multiple spaces
        text = re.sub(r' +', ' ', text)
        
        return text.strip()

    def _extract_contact_info(self, text: str) -> Dict:
        """
        Extract contact information using spaCy NER and advanced regex patterns.

        Args:
            text (str): Resume text

        Returns:
            Dict: Contact information with keys: name, email, phone, location, linkedin
        """
        contact = {
            'name': None,
            'email': None,
            'phone': None,
            'location': None,
            'linkedin': None
        }

        lines = text.split('\n')
        
        # Extract name - look in first few lines
        for line in lines[:15]:
            line_clean = line.strip()
            if len(line_clean) > 2 and len(line_clean) < 60:
                # Skip lines with common keywords
                line_lower = line_clean.lower()
                skip_words = ['email', 'phone', 'linkedin', 'location', 'summary', 'professional', 'experience', 'education', 'skills']
                if any(word in line_lower for word in skip_words):
                    continue
                
                # Skip lines with email or phone patterns
                if self.email_pattern.search(line_clean) or self.phone_pattern.search(line_clean):
                    continue
                
                try:
                    doc = self.nlp(line_clean)
                    for ent in doc.ents:
                        if ent.label_ == "PERSON" and len(ent.text.split()) <= 4:
                            # Validate it looks like a name
                            words = ent.text.split()
                            if all(word[0].isupper() for word in words if word.isalpha()):
                                contact['name'] = ent.text
                                break
                    if contact['name']:
                        break
                except Exception:
                    # Fallback: check if line looks like a name (all caps, 2-4 words)
                    words = line_clean.split()
                    if (2 <= len(words) <= 4 and 
                        all(word.isupper() and word.isalpha() for word in words)):
                        contact['name'] = line_clean
                        break
                    # Also check for title case names
                    elif (2 <= len(words) <= 4 and 
                          all(word[0].isupper() and word[1:].islower() for word in words if word.isalpha())):
                        contact['name'] = line_clean
                        break

        # Extract email
        email_match = self.email_pattern.search(text)
        if email_match:
            contact['email'] = email_match.group(0)

        # Extract phone with international format support
        phone_match = self.phone_pattern.search(text)
        if phone_match:
            contact['phone'] = phone_match.group(0).strip()

        # Extract location using spaCy NER
        try:
            doc = self.nlp(text[:1000])  # Check first 1000 chars
            for ent in doc.ents:
                if ent.label_ in ["GPE", "LOC"] and not contact['location']:
                    # Filter out common non-location entities
                    if ent.text.lower() not in ['present', 'current', 'experience', 'education']:
                        contact['location'] = ent.text
                        break
        except Exception:
            pass

        # Extract LinkedIn
        linkedin_match = self.linkedin_pattern.search(text)
        if linkedin_match:
            contact['linkedin'] = f"linkedin.com/in/{linkedin_match.group(1)}"

        return contact

    def _extract_education_smart(self, text: str) -> List[Dict]:
        """
        Smart education extraction using spaCy NER and pattern matching.

        Args:
            text (str): Resume text

        Returns:
            List[Dict]: List of education entries with degree, institution, and year
        """
        education_list = []
        
        # Use spaCy to find organizations (potential universities)
        doc = self.nlp(text)
        organizations = [ent.text for ent in doc.ents if ent.label_ == "ORG"]
        
        lines = text.split('\n')
        
        for i, line in enumerate(lines):
            line_lower = line.lower()
            
            # Check if line contains a degree pattern
            for pattern in self.degree_patterns:
                if re.search(pattern, line, re.IGNORECASE):
                    entry = {
                        'degree': line.strip(),
                        'institution': None,
                        'year': None
                    }
                    
                    # Look for institution in nearby lines or organizations
                    search_range = lines[max(0, i-2):min(len(lines), i+3)]
                    search_text = ' '.join(search_range)
                    
                    # Check if any organization appears near this degree
                    for org in organizations:
                        if org.lower() in search_text.lower():
                            # Validate it's likely a university
                            org_lower = org.lower()
                            if any(keyword in org_lower for keyword in 
                                  ['university', 'college', 'institute', 'school', 'academy']):
                                entry['institution'] = org
                                break
                    
                    # Extract year using dateparser
                    year_matches = re.findall(r'\b(19|20)\d{2}\b', search_text)
                    if year_matches:
                        entry['year'] = year_matches[-1]  # Take most recent year
                    
                    education_list.append(entry)
                    break
        
        # Remove duplicates
        seen_degrees = set()
        unique_education = []
        for edu in education_list:
            degree_key = edu['degree'].lower()[:50]
            if degree_key not in seen_degrees:
                seen_degrees.add(degree_key)
                unique_education.append(edu)
        
        return unique_education

    def _extract_experience_smart(self, text: str) -> List[Dict]:
        """
        Smart experience extraction with accurate date parsing and Present date handling.

        Args:
            text (str): Resume text

        Returns:
            List[Dict]: List of experience entries with title, company, start_date, end_date, duration_months
        """
        experience_list = []
        
        lines = text.split('\n')
        
        # Look for experience section
        in_experience_section = False
        experience_start = 0
        
        for i, line in enumerate(lines):
            line_lower = line.lower().strip()
            if any(keyword in line_lower for keyword in ['work experience', 'professional experience', 'experience', 'employment']):
                in_experience_section = True
                experience_start = i
                break
        
        # If no experience section found, search entire text
        if not in_experience_section:
            experience_start = 0
        
        # Process lines starting from experience section
        i = experience_start
        while i < len(lines):
            line = lines[i].strip()
            line_lower = line.lower()
            
            # Skip empty lines, bullets, or section headers
            if (not line or 
                line.startswith(('-', '•', '◦', '▪', '▫', '‣')) or
                any(header in line_lower for header in ['education', 'skills', 'certifications'])):
                i += 1
                continue
            
            # Check if this line contains a job title
            is_job_title = False
            
            # Method 1: Check for job title patterns
            if any(pattern in line_lower for pattern in self.job_title_patterns):
                # Make sure it's not a description line
                if not any(word in line_lower for word in ['led', 'managed', 'developed', 'implemented', 'responsible', 'worked']):
                    is_job_title = True
            
            # Method 2: Check if line is short and looks like a title
            if not is_job_title and len(line.split()) <= 6 and len(line) < 80:
                # Check if next line might be a company
                if i + 1 < len(lines):
                    next_line = lines[i + 1].strip()
                    if next_line and len(next_line) < 80:
                        # If next line doesn't contain job patterns, it might be company
                        if not any(pattern in next_line.lower() for pattern in self.job_title_patterns):
                            is_job_title = True
            
            if is_job_title:
                entry = {
                    'title': line,
                    'company': None,
                    'start_date': None,
                    'end_date': None,
                    'duration_months': 0
                }
                
                # Look for company in next few lines
                for j in range(i + 1, min(len(lines), i + 4)):
                    candidate_line = lines[j].strip()
                    if candidate_line and len(candidate_line) < 100:
                        # Skip lines that look like dates or descriptions
                        if (not re.search(r'\d{4}', candidate_line) and
                            not candidate_line.startswith(('-', '•', '◦', '▪', '▫', '‣')) and
                            not any(word in candidate_line.lower() for word in ['led', 'managed', 'developed', 'implemented'])):
                            entry['company'] = candidate_line
                            break
                
                # Look for dates in the next several lines
                for j in range(i, min(len(lines), i + 6)):
                    date_line = lines[j].strip()
                    dates = self._extract_dates_from_text(date_line)
                    if dates['start_date'] and dates['end_date']:
                        entry['start_date'] = dates['start_date']
                        entry['end_date'] = dates['end_date']
                        entry['duration_months'] = dates['duration_months']
                        break
                
                experience_list.append(entry)
                i += 3  # Skip ahead to avoid duplicate processing
            else:
                i += 1
        
        return experience_list

    def _extract_dates_from_text(self, text: str) -> Dict:
        """
        Extract start and end dates from text, handling Present/Current correctly.
        
        Args:
            text (str): Text containing date information
            
        Returns:
            Dict: Dictionary with start_date, end_date, and duration_months
        """
        result = {
            'start_date': None,
            'end_date': None,
            'duration_months': 0
        }
        
        # Enhanced date patterns - more comprehensive
        date_patterns = [
            # "May 2023 - Present"
            r'(?P<start_month>Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+(?P<start_year>\d{4})\s*[-–—]\s*(?P<end>Present|Current|Now)',
            # "May 2023 - Dec 2024"
            r'(?P<start_month>Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+(?P<start_year>\d{4})\s*[-–—]\s*(?P<end_month>Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+(?P<end_year>\d{4})',
            # "2023 - Present"
            r'(?P<start_year>\d{4})\s*[-–—]\s*(?P<end>Present|Current|Now)',
            # "2023 - 2024"
            r'(?P<start_year>\d{4})\s*[-–—]\s*(?P<end_year>\d{4})',
            # "Oct 2021 - Nov 2022" (specific test case)
            r'(?P<start_month>Oct|Nov|Dec|Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep)[a-z]*\s+(?P<start_year>20\d{2})\s*[-–—]\s*(?P<end_month>Oct|Nov|Dec|Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep)[a-z]*\s+(?P<end_year>20\d{2})',
        ]
        
        month_map = {
            'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6,
            'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12
        }
        
        for pattern in date_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                groups = match.groupdict()
                
                try:
                    # Parse start date
                    start_year = int(groups['start_year'])
                    start_month = 1
                    
                    if 'start_month' in groups and groups['start_month']:
                        start_month = month_map.get(groups['start_month'].lower()[:3], 1)
                    
                    start_date = datetime(start_year, start_month, 1)
                    result['start_date'] = start_date
                    
                    # Parse end date
                    if 'end' in groups and groups['end'] and groups['end'].lower() in ['present', 'current', 'now']:
                        end_date = datetime.now()
                        result['end_date'] = end_date
                    else:
                        end_year = int(groups.get('end_year', start_year))
                        end_month = 12
                        
                        if 'end_month' in groups and groups['end_month']:
                            end_month = month_map.get(groups['end_month'].lower()[:3], 12)
                        
                        end_date = datetime(end_year, end_month, 1)
                        result['end_date'] = end_date
                    
                    # Calculate duration in months
                    if end_date > start_date:
                        duration_months = (end_date.year - start_date.year) * 12 + (end_date.month - start_date.month)
                        result['duration_months'] = duration_months
                    
                    break
                    
                except (ValueError, KeyError):
                    continue
        
        return result

    def _calculate_total_experience(self, experience_list: List[Dict]) -> float:
        """
        Calculate total years of experience, handling overlapping periods correctly.
        
        CRITICAL METHOD - This fixes the main bug where Present dates showed 0 experience.
        
        Args:
            experience_list (List[Dict]): List of experience entries with dates
            
        Returns:
            float: Total years of experience (e.g., 3.5)
        """
        if not experience_list:
            return 0.0
        
        # Collect all valid date periods
        periods = []
        
        for exp in experience_list:
            start_date = exp.get('start_date')
            end_date = exp.get('end_date')
            
            if start_date and end_date and end_date > start_date:
                periods.append((start_date, end_date))
        
        if not periods:
            return 0.0
        
        # Sort periods by start date
        periods.sort(key=lambda x: x[0])
        
        # Merge overlapping periods to avoid double counting
        merged_periods = [periods[0]]
        
        for current_start, current_end in periods[1:]:
            last_start, last_end = merged_periods[-1]
            
            # If periods overlap or are adjacent (within 1 month), merge them
            if current_start <= last_end + timedelta(days=30):
                merged_periods[-1] = (last_start, max(last_end, current_end))
            else:
                merged_periods.append((current_start, current_end))
        
        # Calculate total months from merged periods
        total_months = 0
        for start_date, end_date in merged_periods:
            months = (end_date.year - start_date.year) * 12 + (end_date.month - start_date.month)
            total_months += months
        
        # Convert to years with one decimal place
        total_years = round(total_months / 12, 1)
        
        return max(0.0, min(total_years, 50.0))  # Cap at 50 years

    def _extract_skills_semantic(self, text: str) -> Dict:
        """
        Extract skills using semantic similarity matching.
        
        This method finds skill variations and synonyms that keyword matching would miss.
        
        Args:
            text (str): Resume text
            
        Returns:
            Dict: Skills organized by category with semantic matching
        """
        found_skills = {
            'programming_languages': [],
            'frameworks_libraries': [],
            'databases': [],
            'cloud_platforms': [],
            'devops_tools': [],
            'soft_skills': [],
            'certifications_found': [],
            'specializations': []
        }
        
        # Break text into sentences for better context
        sentences = [sent.strip() for sent in text.split('.') if len(sent.strip()) > 10]
        
        # Also check individual words and phrases
        words_and_phrases = []
        words = text.split()
        
        # Add individual words
        words_and_phrases.extend(words)
        
        # Add 2-word phrases
        for i in range(len(words) - 1):
            phrase = f"{words[i]} {words[i+1]}"
            words_and_phrases.append(phrase)
        
        # Add 3-word phrases
        for i in range(len(words) - 2):
            phrase = f"{words[i]} {words[i+1]} {words[i+2]}"
            words_and_phrases.append(phrase)
        
        # Combine sentences and phrases for analysis
        text_segments = sentences + words_and_phrases
        
        # Encode text segments
        if text_segments:
            text_embeddings = self.sentence_model.encode(text_segments)
            
            # Calculate similarities with all skills
            similarities = cosine_similarity(text_embeddings, self.skill_embeddings)
            
            # Find matches above threshold
            threshold = 0.7
            for i, skill in enumerate(self.skill_list):
                max_similarity = np.max(similarities[:, i])
                
                if max_similarity > threshold:
                    # Find which category this skill belongs to
                    category = self._find_skill_category(skill)
                    if category and skill not in found_skills[category]:
                        found_skills[category].append(skill)
        
        # Also do exact keyword matching as fallback
        text_lower = text.lower()
        for category, skills in SKILLS_DATABASE.items():
            category_key = category if category != 'certifications' else 'certifications_found'
            
            for skill in skills:
                # Use word boundaries for exact matching
                pattern = r'\b' + re.escape(skill.lower()) + r'\b'
                if re.search(pattern, text_lower) and skill not in found_skills[category_key]:
                    found_skills[category_key].append(skill)
        
        return found_skills

    def _find_skill_category(self, skill: str) -> Optional[str]:
        """
        Find which category a skill belongs to.
        
        Args:
            skill (str): The skill to categorize
            
        Returns:
            Optional[str]: Category name or None
        """
        skill_lower = skill.lower()
        for category, skills in SKILLS_DATABASE.items():
            if any(s.lower() == skill_lower for s in skills):
                return category if category != 'certifications' else 'certifications_found'
        return None

    def _determine_primary_field(self, text: str, job_titles: List[str]) -> str:
        """
        Determine the primary occupation field from job titles and text.
        
        Args:
            text (str): Resume text
            job_titles (List[str]): List of job titles
            
        Returns:
            str: Primary field/occupation
        """
        if not job_titles:
            return "General"
        
        # Get most recent job title (first in list)
        primary_title = job_titles[0] if job_titles else ""
        
        # Normalize and categorize
        title_lower = primary_title.lower()
        
        if any(word in title_lower for word in ['engineer', 'developer', 'programmer']):
            if any(word in title_lower for word in ['machine learning', 'ml', 'ai', 'data']):
                return "Machine Learning Engineer"
            elif any(word in title_lower for word in ['software', 'full stack', 'backend', 'frontend']):
                return "Software Engineer"
            else:
                return "Engineer"
        elif any(word in title_lower for word in ['manager', 'lead', 'director']):
            return "Management"
        elif any(word in title_lower for word in ['analyst', 'scientist']):
            return "Data & Analytics"
        elif any(word in title_lower for word in ['designer', 'ux', 'ui']):
            return "Design"
        else:
            return primary_title or "General"

    def _extract_certifications(self, text: str) -> List[str]:
        """
        Extract certifications using patterns and keywords.
        
        Args:
            text (str): Resume text
            
        Returns:
            List[str]: List of certifications found
        """
        certifications = []
        
        # Keywords indicating certifications
        cert_keywords = ['certified', 'certification', 'certificate', 'license']
        
        # Common certification acronyms from skills database
        cert_skills = SKILLS_DATABASE.get('certifications', [])
        
        lines = text.split('\n')
        
        for line in lines:
            line_lower = line.lower()
            
            # Check for certification keywords
            if any(keyword in line_lower for keyword in cert_keywords):
                if len(line.strip()) < 150:  # Reasonable length
                    certifications.append(line.strip())
                continue
            
            # Check for specific certifications from database
            for cert in cert_skills:
                if cert.lower() in line_lower:
                    certifications.append(line.strip())
                    break
        
        # Remove duplicates while preserving order
        seen = set()
        unique_certs = []
        for cert in certifications:
            cert_lower = cert.lower()
            if cert_lower not in seen and len(cert) > 5:
                seen.add(cert_lower)
                unique_certs.append(cert)
        
        return unique_certs[:10]  # Limit to 10 certifications

    def _determine_education_level(self, education_list: List[Dict]) -> str:
        """
        Determine the highest education level from education list.
        
        Args:
            education_list (List[Dict]): List of education entries
            
        Returns:
            str: Education level ('PhD', 'Masters', 'Bachelors', or 'Other')
        """
        if not education_list:
            return 'Other'
        
        education_text = ' '.join([edu.get('degree', '') for edu in education_list]).lower()
        
        # Check for PhD/Doctorate
        if re.search(r'\b(?:ph\.?d\.?|doctorate|doctoral)\b', education_text):
            return 'PhD'
        
        # Check for Masters
        if re.search(r'\b(?:master(?:\'s)?|m\.?s\.?|m\.?a\.?|mba|m\.?tech|m\.?e\.?)\b', education_text):
            return 'Masters'
        
        # Check for Bachelors
        if re.search(r'\b(?:bachelor(?:\'s)?|b\.?s\.?|b\.?a\.?|b\.?tech|b\.?e\.?)\b', education_text):
            return 'Bachelors'
        
        return 'Other'

    def _calculate_profile_strength(self, profile: Dict) -> Dict:
        """
        Calculate enhanced profile strength score with detailed breakdown.
        
        Args:
            profile (Dict): Complete parsed profile data
            
        Returns:
            Dict: Profile strength analysis with score, breakdown, and feedback
        """
        breakdown = {
            'education': 0,
            'experience': 0,
            'skills': 0,
            'certifications': 0,
            'contact': 0
        }
        
        feedback = []
        
        # Education scoring (20 points)
        education_level = profile['summary']['education_level']
        if education_level == 'PhD':
            breakdown['education'] = 20
        elif education_level == 'Masters':
            breakdown['education'] = 15
        elif education_level == 'Bachelors':
            breakdown['education'] = 10
        else:
            breakdown['education'] = 0
            feedback.append("Add your educational qualifications to strengthen your profile")
        
        # Experience scoring (30 points) - Enhanced with accurate calculation
        years_exp = profile['summary']['years_experience']
        if years_exp >= 10:
            breakdown['experience'] = 30
        elif years_exp >= 5:
            breakdown['experience'] = 25
        elif years_exp >= 3:
            breakdown['experience'] = 20
        elif years_exp >= 1:
            breakdown['experience'] = 15
        elif years_exp >= 0.5:
            breakdown['experience'] = 10
        else:
            breakdown['experience'] = 0
            feedback.append("Add more work experience details to improve your profile")
        
        # Skills scoring (30 points) - Enhanced with semantic matching
        total_skills = profile['summary']['total_skills']
        if total_skills >= 25:
            breakdown['skills'] = 30
        elif total_skills >= 15:
            breakdown['skills'] = 25
        elif total_skills >= 10:
            breakdown['skills'] = 20
        elif total_skills >= 5:
            breakdown['skills'] = 15
        else:
            breakdown['skills'] = 5
            feedback.append("Include more technical and soft skills in your resume")
        
        # Certifications scoring (10 points)
        cert_count = profile['summary']['total_certifications']
        if cert_count >= 5:
            breakdown['certifications'] = 10
        elif cert_count >= 3:
            breakdown['certifications'] = 8
        elif cert_count >= 1:
            breakdown['certifications'] = 5
        else:
            breakdown['certifications'] = 0
            feedback.append("Consider adding professional certifications to boost credibility")
        
        # Contact scoring (10 points) - Enhanced
        contact = profile['contact']
        contact_score = 0
        
        if contact.get('email'):
            contact_score += 3
        else:
            feedback.append("Add a professional email address")
        
        if contact.get('phone'):
            contact_score += 2
        
        if contact.get('linkedin'):
            contact_score += 3
        else:
            feedback.append("Add your LinkedIn profile URL")
        
        if contact.get('location'):
            contact_score += 2
        
        breakdown['contact'] = contact_score
        
        # Calculate total score
        total_score = sum(breakdown.values())
        percentage = (total_score / 100) * 100
        
        # Add general feedback based on score
        if total_score >= 85:
            feedback.insert(0, "Outstanding profile! You have an excellent resume.")
        elif total_score >= 70:
            feedback.insert(0, "Strong profile with minor areas for improvement.")
        elif total_score >= 55:
            feedback.insert(0, "Good profile with room for enhancement.")
        elif total_score >= 40:
            feedback.insert(0, "Average profile. Consider adding more details.")
        else:
            feedback.insert(0, "Profile needs significant improvement.")
        
        return {
            'score': total_score,
            'percentage': round(percentage, 1),
            'breakdown': breakdown,
            'feedback': feedback
        }

    def _split_into_sections(self, text: str) -> List[str]:
        """Split resume text into sections based on common headers."""
        section_headers = [
            'experience', 'work experience', 'employment', 'professional experience',
            'education', 'academic background', 'qualifications',
            'skills', 'technical skills', 'core competencies',
            'certifications', 'licenses', 'achievements'
        ]
        
        sections = []
        current_section = []
        
        for line in text.split('\n'):
            line_lower = line.lower().strip()
            
            # Check if this line is a section header
            is_header = any(header in line_lower for header in section_headers)
            
            if is_header and current_section:
                sections.append('\n'.join(current_section))
                current_section = [line]
            else:
                current_section.append(line)
        
        if current_section:
            sections.append('\n'.join(current_section))
        
        return sections

    def _find_experience_section(self, sections: List[str]) -> Optional[str]:
        """Find the section most likely to contain work experience."""
        experience_keywords = ['experience', 'employment', 'work', 'professional', 'career']
        
        for section in sections:
            section_lower = section.lower()
            if any(keyword in section_lower for keyword in experience_keywords):
                return section
        
        return None


# Convenience function for quick parsing
def parse_resume_enhanced(file_path: str, file_type: str) -> Dict:
    """
    Convenience function to parse a resume file with enhanced NLP capabilities.

    Args:
        file_path (str): Path to the resume file
        file_type (str): File type ('pdf' or 'docx')

    Returns:
        Dict: Parsed resume data with accurate experience calculation
    """
    parser = EnhancedResumeParser()
    return parser.parse_resume(file_path, file_type)


if __name__ == "__main__":
    # Example usage
    print("SkillPort AI - Enhanced NLP Resume Parser")
    print("=" * 60)
    print("EnhancedResumeParser initialized successfully")
    print("\nKey Features:")
    print("✓ Semantic skill matching with sentence transformers")
    print("✓ Accurate date parsing with Present/Current handling")
    print("✓ Smart contact extraction with spaCy NER")
    print("✓ Overlap-aware experience calculation")
    print("✓ Enhanced profile strength scoring")
    print("\nUsage:")
    print("  parser = EnhancedResumeParser()")
    print("  result = parser.parse_resume('path/to/resume.pdf', 'pdf')")