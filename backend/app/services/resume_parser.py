"""
SkillPort AI - Resume Parser Service

This module provides comprehensive resume parsing functionality to extract
structured information from PDF and DOCX resume files.
"""

import re
from datetime import datetime
from typing import Dict, List, Optional, Tuple
import pdfplumber
from docx import Document
import spacy

from ..data.skills_database import SKILLS_DATABASE, find_skill_category


class ResumeParser:
    """
    Comprehensive resume parser that extracts structured information from resumes.

    Supports PDF and DOCX formats and extracts:
    - Contact information (name, email, phone, LinkedIn)
    - Education history
    - Work experience
    - Technical and soft skills
    - Certifications
    - Profile strength scoring
    """

    def __init__(self):
        """
        Initialize the Resume Parser with NLP model and skills database.
        """
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            raise RuntimeError(
                "SpaCy model 'en_core_web_sm' not found. "
                "Please run: python -m spacy download en_core_web_sm"
            )

        self.skills_db = SKILLS_DATABASE

        # Compile regex patterns for better performance
        self.email_pattern = re.compile(
            r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        )
        self.phone_pattern = re.compile(
            r'[\+\(]?[1-9][0-9 .\-\(\)]{8,}[0-9]'
        )
        self.linkedin_pattern = re.compile(
            r'(?:https?://)?(?:www\.)?linkedin\.com/in/([\w-]+)',
            re.IGNORECASE
        )
        self.year_pattern = re.compile(r'\b(19|20)\d{2}\b')

    def parse_resume(self, file_path: str, file_type: str) -> Dict:
        """
        Main entry point to parse a resume file.

        Args:
            file_path (str): Path to the resume file
            file_type (str): File type, either 'pdf' or 'docx'

        Returns:
            Dict: Comprehensive parsed resume data containing:
                - raw_text: Original extracted text
                - contact: Contact information
                - education: List of educational qualifications
                - experience: List of work experiences
                - skills: Categorized skills
                - certifications: List of certifications
                - summary: High-level summary statistics
                - profile_strength: Scoring and feedback

        Raises:
            ValueError: If file_type is not supported
            FileNotFoundError: If file_path does not exist
        """
        if file_type.lower() not in ['pdf', 'docx']:
            raise ValueError(f"Unsupported file type: {file_type}. Use 'pdf' or 'docx'.")

        # Extract raw text
        raw_text = self._extract_text(file_path, file_type)

        if not raw_text or len(raw_text.strip()) < 50:
            raise ValueError("Resume contains insufficient text content")

        # Extract all components
        contact = self._extract_contact(raw_text)
        education = self._extract_education(raw_text)
        experience = self._extract_experience(raw_text)
        skills = self._extract_skills(raw_text)
        certifications = self._extract_certifications(raw_text)

        # Calculate summary statistics
        total_skills_count = sum(len(v) for v in skills.values())
        years_experience = self._estimate_years_experience(raw_text)
        education_level = self._determine_education_level(raw_text)

        summary = {
            'total_skills': total_skills_count,
            'years_experience': years_experience,
            'education_level': education_level,
            'total_certifications': len(certifications),
            'has_contact_info': bool(contact.get('email') or contact.get('phone'))
        }

        # Assemble parsed data
        parsed_data = {
            'raw_text': raw_text,
            'contact': contact,
            'education': education,
            'experience': experience,
            'skills': skills,
            'certifications': certifications,
            'summary': summary
        }

        # Calculate profile strength
        profile_strength = self._calculate_profile_strength(parsed_data)
        parsed_data['profile_strength'] = profile_strength

        return parsed_data

    def _extract_text(self, file_path: str, file_type: str) -> str:
        """
        Extract text content from PDF or DOCX files.

        Args:
            file_path (str): Path to the file
            file_type (str): Type of file ('pdf' or 'docx')

        Returns:
            str: Extracted text content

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

        return text.strip()

    def _extract_contact(self, text: str) -> Dict:
        """
        Extract contact information from resume text.

        Args:
            text (str): Resume text

        Returns:
            Dict: Contact information with keys: name, email, phone, linkedin
        """
        contact = {
            'name': None,
            'email': None,
            'phone': None,
            'linkedin': None
        }

        lines = text.split('\n')
        
        # Extract name - look for name in first few lines, avoiding common resume headers
        skip_words = {'resume', 'cv', 'curriculum', 'vitae', 'professional', 'summary', 'objective', 'contact', 'information'}
        
        for line in lines[:10]:  # Check first 10 lines
            line_clean = line.strip()
            if len(line_clean) > 2 and len(line_clean) < 50:
                line_lower = line_clean.lower()
                # Skip lines with common resume headers or contact info
                if (not any(word in line_lower for word in skip_words) and 
                    not self.email_pattern.search(line_clean) and 
                    not self.phone_pattern.search(line_clean) and
                    not line_lower.startswith(('email:', 'phone:', 'tel:', 'mobile:'))):
                    
                    # Use SpaCy to check if it contains a person name
                    try:
                        doc = self.nlp(line_clean)
                        for ent in doc.ents:
                            if ent.label_ == "PERSON" and len(ent.text.split()) <= 4:
                                contact['name'] = ent.text
                                break
                        if contact['name']:
                            break
                    except Exception:
                        # Fallback: if line looks like a name (2-4 words, title case)
                        words = line_clean.split()
                        if (2 <= len(words) <= 4 and 
                            all(word[0].isupper() and word[1:].islower() for word in words if word.isalpha())):
                            contact['name'] = line_clean
                            break

        # Extract email
        email_match = self.email_pattern.search(text)
        if email_match:
            contact['email'] = email_match.group(0)

        # Extract phone
        phone_match = self.phone_pattern.search(text)
        if phone_match:
            contact['phone'] = phone_match.group(0).strip()

        # Extract LinkedIn
        linkedin_match = self.linkedin_pattern.search(text)
        if linkedin_match:
            contact['linkedin'] = f"linkedin.com/in/{linkedin_match.group(1)}"

        return contact

    def _extract_education(self, text: str) -> List[Dict]:
        """
        Extract education information from resume text.

        Args:
            text (str): Resume text

        Returns:
            List[Dict]: List of education entries with degree, institution, and year
        """
        education_list = []

        # Degree patterns
        degree_patterns = [
            r'\b(?:Bachelor(?:\'s)?|B\.?S\.?|B\.?A\.?|B\.?Tech|B\.?E\.?)\b',
            r'\b(?:Master(?:\'s)?|M\.?S\.?|M\.?A\.?|MBA|M\.?Tech|M\.?E\.?)\b',
            r'\b(?:Ph\.?D\.?|Doctorate|Doctoral)\b',
            r'\b(?:Associate|A\.?S\.?|A\.?A\.?)\b',
            r'\b(?:Diploma|Certificate)\b'
        ]

        # Institution keywords
        institution_keywords = [
            'university', 'college', 'institute', 'school',
            'academy', 'polytechnic', 'conservatory'
        ]

        lines = text.split('\n')

        for i, line in enumerate(lines):
            line_lower = line.lower()

            # Check if line contains a degree
            for pattern in degree_patterns:
                if re.search(pattern, line, re.IGNORECASE):
                    entry = {
                        'degree': line.strip(),
                        'institution': None,
                        'year': None
                    }

                    # Look for institution in nearby lines
                    for j in range(max(0, i-2), min(len(lines), i+3)):
                        nearby_line_lower = lines[j].lower()
                        if any(keyword in nearby_line_lower for keyword in institution_keywords):
                            entry['institution'] = lines[j].strip()
                            break

                    # Look for year in current and nearby lines
                    search_text = ' '.join(lines[max(0, i-1):min(len(lines), i+2)])
                    years = self.year_pattern.findall(search_text)
                    if years:
                        entry['year'] = years[-1]  # Take most recent year

                    education_list.append(entry)
                    break

        # Remove duplicates based on degree
        seen_degrees = set()
        unique_education = []
        for edu in education_list:
            degree_key = edu['degree'].lower()[:30]
            if degree_key not in seen_degrees:
                seen_degrees.add(degree_key)
                unique_education.append(edu)

        return unique_education

    def _extract_experience(self, text: str) -> List[Dict]:
        """
        Extract work experience from resume text.

        Args:
            text (str): Resume text

        Returns:
            List[Dict]: List of experience entries with title, company, and duration
        """
        experience_list = []

        # Job title indicators
        title_indicators = [
            'engineer', 'developer', 'manager', 'analyst', 'consultant',
            'architect', 'designer', 'scientist', 'specialist', 'lead',
            'director', 'coordinator', 'administrator', 'officer', 'associate',
            'intern', 'trainee', 'programmer', 'technician', 'supervisor'
        ]

        # Words that indicate it's a description, not a title
        description_starters = [
            'led', 'managed', 'developed', 'implemented', 'worked', 'collaborated',
            'responsible', 'created', 'designed', 'built', 'deployed', 'maintained'
        ]

        # Enhanced date pattern for duration
        date_pattern = re.compile(
            r'(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* ?\d{4}\s*[-–—]\s*(?:(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* ?\d{4}|Present|Current)|'
            r'\d{4}\s*[-–—]\s*(?:\d{4}|Present|Current)',
            re.IGNORECASE
        )

        lines = text.split('\n')

        for i, line in enumerate(lines):
            line_stripped = line.strip()
            line_lower = line_stripped.lower()

            # Skip empty lines or very long lines (likely paragraphs)
            if not line_stripped or len(line_stripped) > 100:
                continue

            # Skip lines that start with bullets or dashes (likely job descriptions)
            if line_stripped.startswith(('-', '•', '◦', '▪', '▫', '‣')):
                continue
            
            # Skip lines that start with description verbs
            first_word = line_stripped.split()[0].lower() if line_stripped.split() else ''
            if first_word in description_starters:
                continue

            # Check if line contains a job title
            if any(indicator in line_lower for indicator in title_indicators):
                # Skip if it's a long sentence (likely a summary)
                word_count = len(line_stripped.split())
                if word_count > 10:
                    continue

                entry = {
                    'title': line_stripped,
                    'company': None,
                    'duration': None
                }

                # Look for company in next 1-2 lines
                for j in range(i+1, min(len(lines), i+3)):
                    next_line = lines[j].strip()
                    if next_line and len(next_line) < 100:
                        # Avoid lines with job title indicators or bullets
                        if (not any(indicator in next_line.lower() for indicator in title_indicators) and
                            not next_line.startswith(('-', '•', '◦', '▪', '▫', '‣'))):
                            # Check if it's not a date line
                            if not date_pattern.search(next_line):
                                entry['company'] = next_line
                                break

                # Look for duration in current and nearby lines
                search_text = ' '.join(lines[max(0, i-1):min(len(lines), i+4)])
                duration_match = date_pattern.search(search_text)
                if duration_match:
                    entry['duration'] = duration_match.group(0)

                experience_list.append(entry)

        # Remove duplicates and limit results
        seen_titles = set()
        unique_experience = []
        for exp in experience_list[:15]:  # Limit to 15 entries
            title_key = exp['title'].lower()[:30]
            if title_key not in seen_titles:
                seen_titles.add(title_key)
                unique_experience.append(exp)

        return unique_experience

    def _extract_skills(self, text: str) -> Dict:
        """
        Extract and categorize skills from resume text.

        Args:
            text (str): Resume text

        Returns:
            Dict: Skills organized by category
        """
        text_lower = text.lower()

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

        # Search for each skill in the database
        for category, skills in self.skills_db.items():
            for skill in skills:
                # Use word boundaries for more accurate matching
                pattern = r'\b' + re.escape(skill.lower()) + r'\b'
                if re.search(pattern, text_lower):
                    # Determine the appropriate category key
                    if category == 'certifications':
                        category_key = 'certifications_found'
                    else:
                        category_key = category

                    # Add skill if not already present
                    if skill not in found_skills[category_key]:
                        found_skills[category_key].append(skill)

        return found_skills

    def _extract_certifications(self, text: str) -> List[str]:
        """
        Extract certifications from resume text.

        Args:
            text (str): Resume text

        Returns:
            List[str]: List of certification strings found
        """
        certifications = []

        # Keywords indicating certifications
        cert_keywords = ['certified', 'certification', 'certificate']

        # Common certification acronyms
        cert_acronyms = [
            'AWS', 'Azure', 'GCP', 'PMP', 'CISSP', 'CPA', 'CFA',
            'CEH', 'CISM', 'CISA', 'ITIL', 'CSM', 'PSM', 'CKA', 'CKAD',
            'RHCE', 'CCNA', 'CCNP', 'MBA', 'PhD', 'Ph.D.'
        ]

        lines = text.split('\n')

        for line in lines:
            line_lower = line.lower()

            # Check for certification keywords
            if any(keyword in line_lower for keyword in cert_keywords):
                certifications.append(line.strip())
                continue

            # Check for certification acronyms
            for acronym in cert_acronyms:
                if re.search(r'\b' + re.escape(acronym) + r'\b', line):
                    certifications.append(line.strip())
                    break

        # Remove duplicates while preserving order
        seen = set()
        unique_certs = []
        for cert in certifications:
            cert_lower = cert.lower()
            if cert_lower not in seen and len(cert) < 150:
                seen.add(cert_lower)
                unique_certs.append(cert)

        return unique_certs[:15]  # Limit to 15 certifications

    def _calculate_profile_strength(self, parsed_data: Dict) -> Dict:
        """
        Calculate profile strength score and provide feedback.

        Args:
            parsed_data (Dict): Parsed resume data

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
        education_level = parsed_data['summary']['education_level']
        if education_level == 'PhD':
            breakdown['education'] = 20
        elif education_level == 'Masters':
            breakdown['education'] = 15
        elif education_level == 'Bachelors':
            breakdown['education'] = 10
        else:
            breakdown['education'] = 0
            feedback.append("Add your educational qualifications to strengthen your profile")

        # Experience scoring (30 points)
        years_exp = parsed_data['summary']['years_experience']
        if years_exp >= 10:
            breakdown['experience'] = 30
        elif years_exp >= 5:
            breakdown['experience'] = 20
        elif years_exp >= 2:
            breakdown['experience'] = 10
        elif years_exp >= 1:
            breakdown['experience'] = 5
        else:
            breakdown['experience'] = 0
            feedback.append("Add more work experience details to improve your profile")

        # Skills scoring (30 points)
        total_skills = parsed_data['summary']['total_skills']
        if total_skills >= 20:
            breakdown['skills'] = 30
        elif total_skills >= 10:
            breakdown['skills'] = 20
        elif total_skills >= 5:
            breakdown['skills'] = 10
        else:
            breakdown['skills'] = 5
            feedback.append("Include more technical and soft skills in your resume")

        # Certifications scoring (10 points)
        cert_count = parsed_data['summary']['total_certifications']
        if cert_count >= 3:
            breakdown['certifications'] = 10
        elif cert_count >= 1:
            breakdown['certifications'] = 5
        else:
            breakdown['certifications'] = 0
            feedback.append("Consider adding professional certifications to boost credibility")

        # Contact scoring (10 points)
        contact = parsed_data['contact']
        if contact.get('email'):
            breakdown['contact'] += 5
        else:
            feedback.append("Add a professional email address")

        if contact.get('linkedin'):
            breakdown['contact'] += 5
        else:
            feedback.append("Add your LinkedIn profile URL")

        # Calculate total score
        total_score = sum(breakdown.values())
        percentage = (total_score / 100) * 100

        # Add general feedback based on score
        if total_score >= 80:
            feedback.insert(0, "Excellent profile! You have a strong resume.")
        elif total_score >= 60:
            feedback.insert(0, "Good profile with room for improvement.")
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

    def _estimate_years_experience(self, text: str) -> int:
        """
        Estimate total years of experience from resume text by parsing job durations.

        Args:
            text (str): Resume text

        Returns:
            int: Estimated years of experience
        """
        from datetime import datetime
        import calendar
        
        current_date = datetime.now()
        job_periods = []
        
        # Enhanced date pattern to capture various formats
        date_patterns = [
            # "Jan 2020 - Present", "January 2020 - Current"
            r'(?P<start_month>Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (?P<start_year>\d{4})\s*[-–—]\s*(?P<end>Present|Current)',
            # "Jan 2020 - Dec 2022"
            r'(?P<start_month>Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (?P<start_year>\d{4})\s*[-–—]\s*(?P<end_month>Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (?P<end_year>\d{4})',
            # "2020 - Present", "2020 - Current"
            r'(?P<start_year>\d{4})\s*[-–—]\s*(?P<end>Present|Current)',
            # "2020 - 2022"
            r'(?P<start_year>\d{4})\s*[-–—]\s*(?P<end_year>\d{4})',
            # "Jan 2020 to Present"
            r'(?P<start_month>Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (?P<start_year>\d{4})\s*(?:to|until)\s*(?P<end>Present|Current)',
            # "Jan 2020 to Dec 2022"
            r'(?P<start_month>Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (?P<start_year>\d{4})\s*(?:to|until)\s*(?P<end_month>Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (?P<end_year>\d{4})'
        ]
        
        # Month name to number mapping
        month_map = {
            'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6,
            'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12
        }
        
        for pattern in date_patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)
            
            for match in matches:
                try:
                    groups = match.groupdict()
                    
                    # Parse start date
                    start_year = int(groups['start_year'])
                    start_month = 1  # Default to January
                    
                    if 'start_month' in groups and groups['start_month']:
                        start_month = month_map.get(groups['start_month'].lower()[:3], 1)
                    
                    start_date = datetime(start_year, start_month, 1)
                    
                    # Parse end date
                    if 'end' in groups and groups['end'] and groups['end'].lower() in ['present', 'current']:
                        end_date = current_date
                    else:
                        end_year = int(groups.get('end_year', start_year))
                        end_month = 12  # Default to December
                        
                        if 'end_month' in groups and groups['end_month']:
                            end_month = month_map.get(groups['end_month'].lower()[:3], 12)
                        
                        end_date = datetime(end_year, end_month, 1)
                    
                    # Add valid job period
                    if end_date > start_date:
                        job_periods.append((start_date, end_date))
                        
                except (ValueError, KeyError) as e:
                    # Skip invalid dates
                    continue
        
        # Remove duplicate periods and merge overlapping ones
        if job_periods:
            # Sort by start date
            job_periods.sort(key=lambda x: x[0])
            
            # Merge overlapping periods
            merged_periods = [job_periods[0]]
            for current_start, current_end in job_periods[1:]:
                last_start, last_end = merged_periods[-1]
                
                # If periods overlap or are adjacent, merge them
                if current_start <= last_end:
                    merged_periods[-1] = (last_start, max(last_end, current_end))
                else:
                    merged_periods.append((current_start, current_end))
            
            # Calculate total months from merged periods
            total_months = 0
            for start_date, end_date in merged_periods:
                months_diff = (end_date.year - start_date.year) * 12 + (end_date.month - start_date.month)
                total_months += months_diff
            
            # Convert to years
            years_experience = round(total_months / 12)
            return max(0, min(years_experience, 40))
        
        # If no date ranges found, fall back to simple year-based calculation
        years = self.year_pattern.findall(text)
        if years:
            year_ints = [int(year) for year in years if 1970 <= int(year) <= current_date.year]
            if year_ints:
                min_year = min(year_ints)
                estimated_years = current_date.year - min_year
                return min(estimated_years, 40)
        
        return 0

    def _determine_education_level(self, text: str) -> str:
        """
        Determine the highest education level from resume text.

        Args:
            text (str): Resume text

        Returns:
            str: Education level ('PhD', 'Masters', 'Bachelors', or 'Other')
        """
        text_lower = text.lower()

        # Check for PhD/Doctorate
        if re.search(r'\b(?:ph\.?d\.?|doctorate|doctoral)\b', text_lower):
            return 'PhD'

        # Check for Masters
        if re.search(r'\b(?:master(?:\'s)?|m\.?s\.?|m\.?a\.?|mba|m\.?tech|m\.?e\.?)\b', text_lower):
            return 'Masters'

        # Check for Bachelors
        if re.search(r'\b(?:bachelor(?:\'s)?|b\.?s\.?|b\.?a\.?|b\.?tech|b\.?e\.?)\b', text_lower):
            return 'Bachelors'

        return 'Other'


# Convenience function for quick parsing
def parse_resume_file(file_path: str, file_type: str) -> Dict:
    """
    Convenience function to parse a resume file.

    Args:
        file_path (str): Path to the resume file
        file_type (str): File type ('pdf' or 'docx')

    Returns:
        Dict: Parsed resume data
    """
    parser = ResumeParser()
    return parser.parse_resume(file_path, file_type)


if __name__ == "__main__":
    # Example usage
    print("SkillPort AI - Resume Parser Service")
    print("=" * 50)
    print("ResumeParser initialized successfully")
    print("\nUsage:")
    print("  parser = ResumeParser()")
    print("  result = parser.parse_resume('path/to/resume.pdf', 'pdf')")
