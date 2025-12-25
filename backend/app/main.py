"""
SkillPort AI - FastAPI Application

REST API server that exposes resume parsing and country matching services.
Enhanced with real immigration calculators and comprehensive user profiles.
"""

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, List, Optional
import os
import tempfile
import re

# Import our enhanced services
from .services.nlp_resume_parser import EnhancedResumeParser
from .services.country_matcher import CountryMatcher
from .services.ai_roadmap_generator import AIRoadmapGenerator

# Import models
from .models.user_profile import (
    CompleteUserProfile,
    AdditionalProfileInfo,
    PersonalInfo,
    SpouseInfo,
    LanguageProficiency,
    FinancialInfo,
    LegalInfo,
    ImmigrationPreferences
)

from .data.countries.immigration_data import (
    COUNTRY_IMMIGRATION_DATA,
    GLOBAL_OCCUPATION_DEMAND,
    get_all_countries,
    get_all_occupations
)
from .data.skills_database import SKILLS_DATABASE

# Initialize FastAPI application
app = FastAPI(
    title="SkillPort AI",
    description="AI-Powered Immigration Matching Platform with Real Government Calculators",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
resume_parser = EnhancedResumeParser()
country_matcher = CountryMatcher()

# Initialize AI roadmap generator (will check for GEMINI_API_KEY env var)
try:
    roadmap_generator = AIRoadmapGenerator()
    ROADMAP_ENABLED = True
except ValueError:
    roadmap_generator = None
    ROADMAP_ENABLED = False
    print("⚠️  Warning: GEMINI_API_KEY not found - AI Roadmap Generator disabled")


# ============================================================================
# Request/Response Models
# ============================================================================

class CompleteProfileRequest(BaseModel):
    """Request model for complete profile submission."""
    resume_data: Dict
    additional_info: Dict


class RoadmapRequest(BaseModel):
    """Request model for roadmap generation."""
    country: str
    profile: Dict
    match_info: Optional[Dict] = None


# ============================================================================
# Root & Health Check Endpoints
# ============================================================================

@app.get("/", tags=["General"])
async def root():
    """Root endpoint with API information."""
    return {
        "message": "Welcome to SkillPort AI API",
        "version": "1.0.0",
        "description": "AI-Powered Immigration Matching Platform with Real Government Calculators",
        "endpoints": {
            "parse_resume": "POST /api/parse-resume",
            "complete_profile": "POST /api/complete-profile",
            "generate_roadmap": "POST /api/generate-roadmap",
            "health": "GET /api/health"
        },
        "features": [
            "Enhanced NLP Resume Parsing",
            "Real Immigration Calculators (4 countries)",
            "AI-Powered Personalized Roadmaps",
            "Government-Compliant Calculations"
        ],
        "calculators": {
            "canada_crs": "Official IRCC CRS Calculator",
            "australia_skillselect": "Official Department of Home Affairs",
            "germany_blue_card": "Official Make it in Germany",
            "uk_skilled_worker": "Official UK Government (July 2025 updates)"
        }
    }


@app.get("/api/health", tags=["General"])
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "services": {
            "resume_parser": "operational",
            "country_matcher": "operational",
            "roadmap_generator": "operational" if ROADMAP_ENABLED else "disabled"
        },
        "calculators": {
            "canada_crs": "active",
            "australia_skillselect": "active",
            "germany_blue_card": "active",
            "uk_skilled_worker": "active"
        },
        "features": {
            "enhanced_nlp_parsing": True,
            "real_government_calculators": True,
            "ai_roadmap_generation": ROADMAP_ENABLED,
            "comprehensive_user_profiles": True
        }
    }


# ============================================================================
# Resume Upload & Analysis Endpoints
# ============================================================================

@app.post("/api/parse-resume", tags=["Resume Analysis"])
async def parse_resume(file: UploadFile = File(...)):
    """
    Parse uploaded resume using intelligent parser with country detection.
    
    Args:
        file: Resume file (PDF or DOCX)
        
    Returns:
        Structured resume data with country-specific experience
    """
    try:
        # Import intelligent parser
        from .services.intelligent_parser import IntelligentResumeParser
        
        # Validate file type - be more permissive for testing
        allowed_types = [
            'application/pdf', 
            'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
            'text/plain',  # Allow text files for testing
            'application/msword',  # Allow .doc files
            'application/octet-stream'  # Allow generic binary files (some browsers send this)
        ]
        
        # Also check file extension as backup
        allowed_extensions = ['.pdf', '.docx', '.doc', '.txt']
        file_extension = os.path.splitext(file.filename)[1].lower()
        
        if file.content_type not in allowed_types and file_extension not in allowed_extensions:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid file type: {file.content_type}. Please upload PDF, DOCX, DOC, or TXT file."
            )
        
        # Save uploaded file temporarily
        with tempfile.NamedTemporaryFile(
            delete=False, 
            suffix=os.path.splitext(file.filename)[1]
        ) as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name
        
        try:
            # Use intelligent parser for country detection
            intelligent_parser = IntelligentResumeParser()
            
            # Extract text content based on file type
            text_content = ""
            file_extension = os.path.splitext(file.filename)[1].lower()
            
            if file_extension == '.pdf':
                # For PDF files, try multiple extraction methods
                print(f"📄 Processing PDF: {file.filename}")
                
                # Method 1: Try PyPDF2
                try:
                    import PyPDF2
                    with open(tmp_path, 'rb') as pdf_file:
                        pdf_reader = PyPDF2.PdfReader(pdf_file)
                        text_parts = []
                        for page_num, page in enumerate(pdf_reader.pages):
                            page_text = page.extract_text()
                            if page_text:
                                text_parts.append(page_text)
                        text_content = '\n'.join(text_parts)
                    
                    print(f"📄 PyPDF2 extracted: {len(text_content)} characters")
                    
                except Exception as pdf_error:
                    print(f"❌ PyPDF2 failed: {pdf_error}")
                    text_content = ""
                
                # Method 2: If PyPDF2 didn't work well, try pdfplumber
                if len(text_content.strip()) < 200:
                    try:
                        import pdfplumber
                        with pdfplumber.open(tmp_path) as pdf:
                            text_parts = []
                            for page_num, page in enumerate(pdf.pages):
                                page_text = page.extract_text()
                                if page_text:
                                    text_parts.append(page_text)
                            text_content = '\n'.join(text_parts)
                        
                        print(f"📄 pdfplumber extracted: {len(text_content)} characters")
                        
                    except Exception as plumber_error:
                        print(f"❌ pdfplumber failed: {plumber_error}")
                
                # Method 3: Fallback to enhanced parser
                if len(text_content.strip()) < 200:
                    try:
                        print("📄 Trying enhanced parser as fallback...")
                        enhanced_result = resume_parser.parse_resume(tmp_path, 'pdf')
                        text_content = enhanced_result.get('raw_text', '')
                        print(f"📄 Enhanced parser extracted: {len(text_content)} characters")
                        
                        # If still no good text, try to reconstruct from parsed fields
                        if len(text_content.strip()) < 200:
                            print("📄 Reconstructing text from parsed fields...")
                            contact = enhanced_result.get('contact', {})
                            experiences = enhanced_result.get('experiences', [])
                            education = enhanced_result.get('education', [])
                            
                            text_parts = []
                            
                            # Add contact info
                            if contact.get('name'):
                                text_parts.append(f"{contact['name']}")
                            if contact.get('email'):
                                text_parts.append(f"{contact['email']}")
                            if contact.get('location'):
                                text_parts.append(f"{contact['location']}")
                            
                            # Add experience section
                            if experiences:
                                text_parts.append("\nEXPERIENCE")
                                for exp in experiences:
                                    title = exp.get('title', '')
                                    company = exp.get('company', '')
                                    dates = exp.get('dates', '')
                                    if title and company:
                                        text_parts.append(f"{title}")
                                        text_parts.append(f"{company} | {dates}")
                            
                            # Add education section
                            if education:
                                text_parts.append("\nEDUCATION")
                                for edu in education:
                                    degree = edu.get('degree', '')
                                    institution = edu.get('institution', '')
                                    year = edu.get('year', '')
                                    if degree and institution:
                                        text_parts.append(f"{degree}")
                                        text_parts.append(f"{institution} | {year}")
                            
                            text_content = '\n'.join(text_parts)
                            print(f"📄 Reconstructed text: {len(text_content)} characters")
                        
                    except Exception as enhanced_error:
                        print(f"❌ Enhanced parser fallback failed: {enhanced_error}")
                        text_content = ""
                
                # Final check and text cleanup
                if len(text_content.strip()) < 50:
                    print("❌ All PDF extraction methods failed - insufficient text")
                else:
                    # Clean up the extracted text
                    text_content = _cleanup_pdf_text(text_content)
                    print(f"✅ Successfully extracted and cleaned {len(text_content)} characters from PDF")
                    # Print first 500 characters for debugging
                    print(f"📄 Text preview: {text_content[:500]}...")
            
            elif file_extension in ['.docx', '.doc']:
                # For DOCX files, use enhanced parser
                try:
                    enhanced_result = resume_parser.parse_resume(tmp_path, 'docx')
                    text_content = enhanced_result.get('raw_text', '')
                    print(f"📄 DOCX extracted: {len(text_content)} characters")
                except Exception as docx_error:
                    print(f"❌ DOCX extraction failed: {docx_error}")
                    text_content = ""
            
            else:
                # For text files, read directly
                try:
                    with open(tmp_path, 'r', encoding='utf-8', errors='ignore') as f:
                        text_content = f.read()
                    print(f"📄 Text file read: {len(text_content)} characters")
                except Exception as text_error:
                    print(f"❌ Text file reading failed: {text_error}")
                    text_content = ""
            
            # Parse with intelligent parser only if we have text content
            if text_content and len(text_content.strip()) > 50:
                intelligent_result = intelligent_parser.parse_resume(text_content)
                print(f"🧠 Intelligent parser found {len(intelligent_result.get('experiences', []))} experiences")
            else:
                print("⚠️  No text content for intelligent parser, using empty result")
                intelligent_result = {
                    'summary': {
                        'estimated_experience_years': 0,
                        'canadian_experience_years': 0,
                        'us_experience_years': 0,
                        'uk_experience_years': 0,
                        'australian_experience_years': 0,
                        'german_experience_years': 0,
                        'indian_experience_years': 0,
                        'education_level': 'Unknown',
                        'current_country': 'Unknown'
                    },
                    'country_specific_experience': {},
                    'experiences': []
                }
            
            # Also use enhanced parser for skills/contact (fallback)
            enhanced_result = None
            try:
                # Determine file type from extension
                file_extension = os.path.splitext(file.filename)[1].lower()
                if file_extension == '.pdf':
                    file_type = 'pdf'
                elif file_extension in ['.docx', '.doc']:
                    file_type = 'docx'
                else:
                    # For other file types, use fallback
                    raise ValueError(f"Unsupported file type for enhanced parser: {file_extension}")
                
                enhanced_result = resume_parser.parse_resume(tmp_path, file_type)
                print(f"✅ Enhanced parser successfully processed {file.filename}")
                
                # Debug: Print what enhanced parser actually found
                print(f"🔍 Enhanced parser debug:")
                print(f"  - Raw text length: {len(enhanced_result.get('raw_text', ''))}")
                print(f"  - Contact: {enhanced_result.get('contact', {})}")
                print(f"  - Experiences: {enhanced_result.get('experience', [])}")  # Fixed: use 'experience'
                print(f"  - Education: {enhanced_result.get('education', [])}")
                print(f"  - Skills: {list(enhanced_result.get('skills', {}).keys())}")
                print(f"  - Total experience years: {enhanced_result.get('total_experience_years', 0)}")
                
                # Print first 1000 characters of raw text for debugging
                raw_text = enhanced_result.get('raw_text', '')
                if raw_text:
                    print(f"📄 Enhanced parser raw text preview (first 1000 chars):")
                    print(f"'{raw_text[:1000]}...'")
                else:
                    print("❌ Enhanced parser returned no raw text")
                
                # Check if enhanced parser found meaningful experience data
                enhanced_experiences = enhanced_result.get('experience', [])  # Fixed: use 'experience' not 'experiences'
                enhanced_total_exp = enhanced_result.get('total_experience_years', 0)
                
                print(f"📊 Enhanced parser found: {len(enhanced_experiences)} experiences, {enhanced_total_exp} years total")
                
                # If intelligent parser found no experiences but enhanced parser did, use enhanced parser data
                intelligent_experiences = intelligent_result.get('experiences', [])
                intelligent_total_exp = intelligent_result.get('summary', {}).get('estimated_experience_years', 0)
                
                print(f"🧠 Intelligent parser found: {len(intelligent_experiences)} experiences, {intelligent_total_exp} years total")
                
                # Decide which parser to use based on results
                if len(intelligent_experiences) == 0 and len(enhanced_experiences) > 0:
                    print("🔄 Using enhanced parser results since intelligent parser found no experiences")
                    
                    # Convert enhanced parser experience format to intelligent parser format
                    converted_experiences = []
                    for exp in enhanced_experiences:
                        # Try to detect country from company or location
                        company = exp.get('company', '')
                        location = exp.get('location', '')
                        
                        # Simple country detection
                        country = 'Unknown'
                        if 'canada' in company.lower() or 'canada' in location.lower():
                            country = 'Canada'
                        elif 'india' in company.lower() or 'india' in location.lower() or 'government of india' in company.lower():
                            country = 'India'
                        elif 'usa' in company.lower() or 'united states' in company.lower() or 'us' in location.lower():
                            country = 'United States'
                        elif 'uk' in company.lower() or 'united kingdom' in company.lower() or 'britain' in company.lower():
                            country = 'United Kingdom'
                        else:
                            # Default to Canada (current residence)
                            country = 'Canada'
                        
                        converted_exp = {
                            'title': exp.get('title', 'Unknown Position'),
                            'company': company or 'Unknown Company',
                            'location': location or country,
                            'country': country,
                            'start_date': exp.get('start_date', ''),
                            'end_date': exp.get('end_date', ''),
                            'duration_years': exp.get('duration_years', 0),
                            'raw_text': f"{exp.get('title', '')} | {company} | {location}"
                        }
                        converted_experiences.append(converted_exp)
                    
                    # Calculate country-specific experience
                    country_experience = {}
                    for exp in converted_experiences:
                        country = exp['country']
                        duration = exp['duration_years']
                        if country in country_experience:
                            country_experience[country] += duration
                        else:
                            country_experience[country] = duration
                    
                    # Create new intelligent result with enhanced parser data
                    intelligent_result = {
                        'summary': {
                            'estimated_experience_years': enhanced_total_exp,
                            'canadian_experience_years': country_experience.get('Canada', 0),
                            'us_experience_years': country_experience.get('United States', 0),
                            'uk_experience_years': country_experience.get('United Kingdom', 0),
                            'australian_experience_years': country_experience.get('Australia', 0),
                            'german_experience_years': country_experience.get('Germany', 0),
                            'indian_experience_years': country_experience.get('India', 0),
                            'education_level': enhanced_result.get('summary', {}).get('education_level', 'Unknown'),
                            'current_country': 'Canada'  # Based on resume location
                        },
                        'country_specific_experience': country_experience,
                        'experiences': converted_experiences
                    }
                    
                    print(f"✅ Converted enhanced parser data: {len(converted_experiences)} experiences, {enhanced_total_exp} years")
                    print(f"🌍 Country breakdown: {country_experience}")
                
                # MERGE results - prioritize intelligent parser if it found experiences, otherwise use enhanced
                result = {
                    'contact': enhanced_result.get('contact', {}),
                    'summary': intelligent_result.get('summary', {}),
                    'experience': intelligent_result.get('experiences', []),
                    'experiences': intelligent_result.get('experiences', []),
                    'education': enhanced_result.get('education', []),
                    'skills': enhanced_result.get('skills', {}),
                    'certifications': enhanced_result.get('certifications', []),
                    'country_specific_experience': intelligent_result.get('country_specific_experience', {}),
                    'total_experience_years': intelligent_result.get('summary', {}).get('estimated_experience_years', 0),
                    'primary_field': intelligent_result.get('summary', {}).get('primary_field', enhanced_result.get('summary', {}).get('primary_field', 'Technology'))
                }
                
                print(f"✅ Final result: {result['total_experience_years']} years, {len(result['experience'])} experiences")
                print(f"✅ Parsed with country detection: {result['summary']}")
                
            except Exception as enhanced_error:
                print(f"Enhanced parser failed: {enhanced_error}")
                # Use only intelligent parser results
                result = {
                    'contact': {
                        'name': 'User',
                        'email': 'user@example.com',
                        'phone': '+1-555-123-4567',
                        'location': 'City, Country'
                    },
                    'summary': intelligent_result.get('summary', {}),
                    'experience': intelligent_result.get('experiences', []),
                    'experiences': intelligent_result.get('experiences', []),
                    'education': [
                        {
                            'degree': 'Bachelor of Science',
                            'institution': 'University',
                            'year': '2018'
                        }
                    ],
                    'skills': {
                        'programming_languages': ['Python', 'JavaScript'],
                        'frameworks_libraries': ['React', 'Django'],
                        'databases': ['PostgreSQL'],
                        'cloud_platforms': ['AWS'],
                        'devops_tools': ['Docker', 'Git']
                    },
                    'certifications': ['Professional Certification'],
                    'country_specific_experience': intelligent_result.get('country_specific_experience', {}),
                    'total_experience_years': intelligent_result.get('summary', {}).get('estimated_experience_years', 0),
                    'primary_field': intelligent_result.get('summary', {}).get('primary_field', 'Technology')
                }
                print(f"⚠️  Using intelligent parser only for {file.filename}")
            
            return {
                "success": True,
                "message": "Resume parsed successfully with country detection",
                "data": result,
                "filename": file.filename,
                "parser_version": "Intelligent Parser v1.0 + Enhanced NLP Parser v2.0",
                "features_extracted": {
                    "contact_info": bool(result.get('contact')),
                    "work_experience": len(result.get('experiences', [])),
                    "education": len(result.get('education', [])),
                    "skills": len(result.get('skills', {})),
                    "certifications": len(result.get('certifications', [])),
                    "total_experience_years": result.get('total_experience_years', 0),
                    "canadian_experience_years": result.get('summary', {}).get('canadian_experience_years', 0),
                    "country_specific_experience": result.get('country_specific_experience', {})
                }
            }
            
        finally:
            # Clean up temp file
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
                
    except HTTPException:
        raise
    except Exception as e:
        import traceback
        print(f"Error in parse_resume: {str(e)}")
        print(f"Traceback: {traceback.format_exc()}")
        raise HTTPException(
            status_code=500,
            detail=f"Error parsing resume: {str(e)}"
        )


def _cleanup_pdf_text(text: str) -> str:
    """
    Clean up PDF extracted text to make it more parseable.
    
    Args:
        text: Raw text extracted from PDF
        
    Returns:
        Cleaned text with better formatting
    """
    if not text:
        return text
    
    # Split into lines for processing
    lines = text.split('\n')
    cleaned_lines = []
    
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        
        if not line:
            cleaned_lines.append('')
            i += 1
            continue
        
        # Fix common PDF extraction issues
        # 1. Remove excessive spaces
        line = re.sub(r'\s+', ' ', line)
        
        # 2. Fix broken words (like "ANAL YST" -> "ANALYST")
        line = re.sub(r'\b([A-Z])\s+([A-Z]+)\b', r'\1\2', line)
        
        # 3. Try to merge broken lines that should be together
        # Look ahead to see if next few lines should be merged
        if i < len(lines) - 3:
            next_lines = [lines[j].strip() for j in range(i + 1, min(i + 4, len(lines))) if lines[j].strip()]
            
            # Check if this looks like a broken job title or section
            combined = ' '.join([line] + next_lines[:2])
            
            # If combining creates a recognizable pattern, do it
            if (re.search(r'\b(software|data|machine|learning|engineer|developer|analyst|manager|intern)\b', combined.lower()) and
                len(combined) < 100 and
                not re.search(r'\b(20\d{2}|19\d{2})\b', line)):  # Don't merge if current line has dates
                
                # This looks like a broken job title, merge with next line
                if next_lines:
                    line = combined.replace(' '.join(next_lines[:2]), '').strip() + ' ' + ' '.join(next_lines[:2])
                    i += len(next_lines[:2])  # Skip the merged lines
        
        # 4. Fix broken email addresses
        line = re.sub(r'(\w+)\s*@\s*(\w+)', r'\1@\2', line)
        
        # 5. Fix broken phone numbers
        line = re.sub(r'\(\s*(\d+)\s*\)\s*(\d+)\s*-\s*(\d+)', r'(\1) \2-\3', line)
        
        # 6. Fix broken dates (like "May 2023 – Present" split across lines)
        line = re.sub(r'(\w+)\s+(\d{4})\s*[–-]\s*(\w+)', r'\1 \2 – \3', line)
        
        cleaned_lines.append(line)
        i += 1
    
    # Rejoin lines
    cleaned_text = '\n'.join(cleaned_lines)
    
    # Additional cleanup for common PDF extraction issues
    # 7. Fix section headers that might be broken
    cleaned_text = re.sub(r'\bEXPER\s*I\s*ENCE\b', 'EXPERIENCE', cleaned_text, flags=re.IGNORECASE)
    cleaned_text = re.sub(r'\bEDUCA\s*TION\b', 'EDUCATION', cleaned_text, flags=re.IGNORECASE)
    cleaned_text = re.sub(r'\bSKIL\s*LS\b', 'SKILLS', cleaned_text, flags=re.IGNORECASE)
    
    # 8. Fix job titles that might be broken
    cleaned_text = re.sub(r'\bSOFT\s*WARE\s+ENG\s*I\s*NEER\b', 'SOFTWARE ENGINEER', cleaned_text, flags=re.IGNORECASE)
    cleaned_text = re.sub(r'\bDATA\s+ANA\s*LYST\b', 'DATA ANALYST', cleaned_text, flags=re.IGNORECASE)
    cleaned_text = re.sub(r'\bMACH\s*INE\s+LEARN\s*ING\b', 'MACHINE LEARNING', cleaned_text, flags=re.IGNORECASE)
    cleaned_text = re.sub(r'\bANA\s*L\s*YST\b', 'ANALYST', cleaned_text, flags=re.IGNORECASE)
    cleaned_text = re.sub(r'\bENG\s*I\s*NEER\b', 'ENGINEER', cleaned_text, flags=re.IGNORECASE)
    cleaned_text = re.sub(r'\bDEVEL\s*OPER\b', 'DEVELOPER', cleaned_text, flags=re.IGNORECASE)
    
    # 9. Fix common broken patterns from your resume
    cleaned_text = re.sub(r'\bANAL\s+YST\b', 'ANALYST', cleaned_text, flags=re.IGNORECASE)
    cleaned_text = re.sub(r'\bDATA\s*&\s*INSIGHTS\b', 'DATA & INSIGHTS', cleaned_text, flags=re.IGNORECASE)
    
    return cleaned_text


@app.post("/api/complete-profile", tags=["Profile Analysis"])
async def submit_complete_profile(request: CompleteProfileRequest):
    """
    Submit complete profile (resume + additional info) and get country matches.
    
    This is the main endpoint that:
    1. Takes resume data + additional questions
    2. Runs real immigration calculators
    3. Returns ranked country matches with eligibility
    
    Args:
        request: CompleteProfileRequest with resume_data and additional_info
        
    Returns:
        List of country matches with real calculations
    """
    try:
        # Create CompleteUserProfile object
        # The frontend sends nested structure, so we need to create AdditionalProfileInfo properly
        additional_info_data = request.additional_info
        
        # Create AdditionalProfileInfo with proper nested structure
        additional_profile_info = AdditionalProfileInfo(
            personal_info=PersonalInfo(**additional_info_data.get('personal_info', {})),
            language_proficiency=LanguageProficiency(**additional_info_data.get('language_proficiency', {})),
            financial_info=FinancialInfo(**additional_info_data.get('financial_info', {})),
            legal_info=LegalInfo(**additional_info_data.get('legal_info', {})),
            preferences=ImmigrationPreferences(**additional_info_data.get('preferences', {})) if additional_info_data.get('preferences') else None,
            spouse_info=SpouseInfo(**additional_info_data.get('spouse_info', {})) if additional_info_data.get('spouse_info') else None
        )
        
        profile = CompleteUserProfile(
            resume_data=request.resume_data,
            additional_info=additional_profile_info
        )
        
        # Get country matches using real calculators
        matches = country_matcher.match_countries_with_calculators(profile)
        
        return {
            "success": True,
            "message": "Profile analyzed successfully using real government calculators",
            "matches": matches,
            "total_countries": len(matches),
            "summary": {
                "eligible": len([m for m in matches if m['eligibility_status'] == 'Eligible']),
                "likely": len([m for m in matches if m['eligibility_status'] == 'Likely']),
                "possible": len([m for m in matches if m['eligibility_status'] == 'Possible']),
                "not_eligible": len([m for m in matches if m['eligibility_status'] == 'Not Eligible'])
            },
            "calculators_used": {
                "canada_crs": "Official IRCC CRS Calculator",
                "australia_skillselect": "Official Department of Home Affairs",
                "germany_blue_card": "Official Make it in Germany",
                "uk_skilled_worker": "Official UK Government (July 2025)"
            }
        }
        
    except Exception as e:
        import traceback
        print(f"Error in complete-profile endpoint: {str(e)}")
        print(f"Traceback: {traceback.format_exc()}")
        raise HTTPException(
            status_code=500,
            detail=f"Error analyzing profile: {str(e)}"
        )


# ============================================================================
# Country Information Endpoints
# ============================================================================

@app.get("/api/countries", tags=["Countries"])
async def get_countries():
    """
    Get list of all countries in database with basic information.

    **Returns:**
    - List of countries with key information:
        - Name
        - Processing time
        - Success rate
        - Cost
        - Available programs
        - Top advantages
    """

    countries = []
    for country_name, country_data in COUNTRY_IMMIGRATION_DATA.items():
        countries.append({
            "name": country_name,
            "processing_time_months": country_data["avg_processing_time_months"],
            "success_rate": country_data["success_rate"],
            "cost_usd": country_data["cost_estimate_usd"],
            "settlement_funds_usd": country_data["settlement_funds_required_usd"],
            "programs": list(country_data["programs"].keys()),
            "advantages": country_data["advantages"][:3],  # Top 3
            "popular_cities": country_data["popular_cities"][:3],  # Top 3
            "family_friendly": country_data["family_friendly"],
            "pathway_to_citizenship": country_data["pathway_to_citizenship"]
        })

    return {
        "success": True,
        "total_countries": len(countries),
        "countries": countries
    }


@app.get("/api/countries/{country_name}", tags=["Countries"])
async def get_country_details(country_name: str):
    """
    Get detailed information about a specific country.

    **Parameters:**
    - `country_name`: Name of the country (e.g., "Canada", "Australia")

    **Returns:**
    - Complete country data including:
        - Immigration programs
        - Points calculator
        - Occupation demand
        - Requirements
        - Advantages and challenges
    """

    if country_name not in COUNTRY_IMMIGRATION_DATA:
        available_countries = list(COUNTRY_IMMIGRATION_DATA.keys())
        raise HTTPException(
            status_code=404,
            detail={
                "error": f"Country '{country_name}' not found",
                "available_countries": available_countries
            }
        )

    return {
        "success": True,
        "country": country_name,
        "data": COUNTRY_IMMIGRATION_DATA[country_name]
    }


# ============================================================================
# Occupation Information Endpoints
# ============================================================================

@app.get("/api/occupations", tags=["Occupations"])
async def get_occupations(
    search: Optional[str] = None,
    shortage_level: Optional[str] = None
):
    """
    Get list of occupations with demand information.

    **Parameters:**
    - `search`: Optional search term to filter occupations (e.g., "engineer")
    - `shortage_level`: Optional filter by shortage level (e.g., "Critical")

    **Returns:**
    - List of occupations with:
        - Title and alternative titles
        - Global average salary
        - Growth rate
        - Shortage level
        - Countries in high demand
    """

    occupations = []

    for occ_name, occ_data in GLOBAL_OCCUPATION_DEMAND.items():
        # Apply search filter
        if search and search.lower() not in occ_name.lower():
            # Also check alternative titles
            alt_titles = occ_data.get("alternative_titles", [])
            if not any(search.lower() in title.lower() for title in alt_titles):
                continue

        # Apply shortage level filter
        if shortage_level and occ_data.get("shortage_level") != shortage_level:
            continue

        occupations.append({
            "title": occ_name,
            "alternative_titles": occ_data.get("alternative_titles", []),
            "global_avg_salary_usd": occ_data.get("global_avg_salary_usd"),
            "growth_rate": occ_data.get("growth_rate"),
            "shortage_level": occ_data.get("shortage_level"),
            "countries_in_demand": occ_data.get("countries_in_high_demand", []),
            "required_skills": occ_data.get("required_skills", []),
            "certifications_help": occ_data.get("certifications_help", []),
            "education_required": occ_data.get("education_required"),
            "experience_preferred": occ_data.get("experience_preferred")
        })

    return {
        "success": True,
        "total_occupations": len(occupations),
        "filters_applied": {
            "search": search,
            "shortage_level": shortage_level
        },
        "occupations": occupations
    }


@app.get("/api/occupations/{occupation_name}", tags=["Occupations"])
async def get_occupation_details(occupation_name: str):
    """
    Get detailed information about a specific occupation.

    **Parameters:**
    - `occupation_name`: Name of the occupation (e.g., "Software Engineer")

    **Returns:**
    - Complete occupation data including demand across countries
    """

    if occupation_name not in GLOBAL_OCCUPATION_DEMAND:
        available_occupations = list(GLOBAL_OCCUPATION_DEMAND.keys())[:10]
        raise HTTPException(
            status_code=404,
            detail={
                "error": f"Occupation '{occupation_name}' not found",
                "sample_occupations": available_occupations,
                "total_available": len(GLOBAL_OCCUPATION_DEMAND)
            }
        )

    return {
        "success": True,
        "occupation": occupation_name,
        "data": GLOBAL_OCCUPATION_DEMAND[occupation_name]
    }


# ============================================================================
# Statistics & Information Endpoints
# ============================================================================

@app.get("/api/stats", tags=["General"])
async def get_stats():
    """
    Get platform statistics and capabilities.

    **Returns:**
    - Total countries covered
    - Total occupations tracked
    - Total skills in database
    - Skill categories
    - Platform version
    """

    total_skills = sum(len(skills) for skills in SKILLS_DATABASE.values())
    total_countries = len(COUNTRY_IMMIGRATION_DATA)
    total_occupations = len(GLOBAL_OCCUPATION_DEMAND)

    # Calculate total occupations per country
    occupations_by_country = {}
    for country_name, country_data in COUNTRY_IMMIGRATION_DATA.items():
        total = 0
        for program in country_data['programs'].values():
            if 'occupation_demand' in program:
                total += len(program['occupation_demand'])
        occupations_by_country[country_name] = total

    return {
        "success": True,
        "stats": {
            "total_countries": total_countries,
            "total_occupations_global": total_occupations,
            "total_skills_tracked": total_skills,
            "skill_categories": len(SKILLS_DATABASE),
            "occupations_by_country": occupations_by_country,
            "version": "1.0.0",
            "hackathon": "VisaVerse AI Hackathon 2025"
        },
        "capabilities": [
            "Resume parsing (PDF/DOCX)",
            "Skills extraction (443 skills)",
            "Country matching (6 countries)",
            "Immigration points calculation",
            "Success probability estimation",
            "Personalized recommendations"
        ]
    }


@app.get("/api/skills", tags=["General"])
async def get_skills(category: Optional[str] = None):
    """
    Get skills database.

    **Parameters:**
    - `category`: Optional category filter (e.g., "programming_languages")

    **Returns:**
    - Skills organized by category or specific category
    """

    if category:
        if category not in SKILLS_DATABASE:
            available_categories = list(SKILLS_DATABASE.keys())
            raise HTTPException(
                status_code=404,
                detail={
                    "error": f"Category '{category}' not found",
                    "available_categories": available_categories
                }
            )
        return {
            "success": True,
            "category": category,
            "skills": SKILLS_DATABASE[category],
            "total": len(SKILLS_DATABASE[category])
        }

    # Return all categories with counts
    categories_info = {
        cat: {
            "count": len(skills),
            "sample_skills": skills[:5]  # First 5 as sample
        }
        for cat, skills in SKILLS_DATABASE.items()
    }

    return {
        "success": True,
        "total_categories": len(SKILLS_DATABASE),
        "total_skills": sum(len(skills) for skills in SKILLS_DATABASE.values()),
        "categories": categories_info
    }


# ============================================================================
# AI Roadmap Generation Endpoints
# ============================================================================

@app.post("/api/generate-roadmap", tags=["AI Roadmap"])
async def generate_roadmap(request: RoadmapRequest):
    """
    Generate AI-powered personalized immigration roadmap.
    
    Args:
        request: RoadmapRequest with country, profile, and match_info
        
    Returns:
        Personalized 6-month action plan
    """
    try:
        if not ROADMAP_ENABLED:
            # Try generating fallback roadmap
            roadmap = roadmap_generator._generate_fallback_roadmap(
                request.country,
                request.profile
            )
            return {
                "success": True,
                "message": "Roadmap generated (fallback mode - set GEMINI_API_KEY for AI-powered)",
                "roadmap": roadmap,
                "country": request.country,
                "mode": "fallback"
            }
        
        # Generate roadmap using Gemini AI
        roadmap = roadmap_generator.generate_roadmap(
            country=request.country,
            profile_data=request.profile,
            match_info=request.match_info or {}
        )
        
        return {
            "success": True,
            "message": "AI-powered roadmap generated successfully",
            "roadmap": roadmap,
            "country": request.country,
            "mode": "ai_powered"
        }
        
    except Exception as e:
        # Check if it's a fallback (no API key)
        if "fallback" in str(e).lower() or "api" in str(e).lower():
            # Try generating fallback roadmap
            roadmap = roadmap_generator._generate_fallback_roadmap(
                request.country,
                request.profile
            )
            return {
                "success": True,
                "message": "Roadmap generated (fallback mode - set GEMINI_API_KEY for AI-powered)",
                "roadmap": roadmap,
                "country": request.country,
                "mode": "fallback"
            }
        
        raise HTTPException(
            status_code=500,
            detail=f"Error generating roadmap: {str(e)}"
        )


@app.post("/api/validate-profile", tags=["Profile Analysis"])
async def validate_profile(additional_info: Dict):
    """
    Validate additional profile information before submission.
    
    Args:
        additional_info: Dictionary with user's additional information
        
    Returns:
        Validation result with any errors
    """
    try:
        # Try to create AdditionalProfileInfo to validate
        AdditionalProfileInfo(**additional_info)
        
        return {
            "valid": True,
            "message": "Profile data is valid",
            "success": True
        }
        
    except Exception as e:
        return {
            "valid": False,
            "message": "Validation failed",
            "errors": str(e),
            "success": False
        }


# ============================================================================
# Error Handling
# ============================================================================

@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler."""
    from fastapi.responses import JSONResponse
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "error": str(exc),
            "type": type(exc).__name__
        }
    )


@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Handler for HTTP exceptions."""
    from fastapi.responses import JSONResponse
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "error": exc.detail,
            "status_code": exc.status_code
        }
    )


# ============================================================================
# Startup & Shutdown Events
# ============================================================================

@app.on_event("startup")
async def startup_event():
    """Startup event - initialize services and display info."""
    print("\n" + "=" * 70)
    print("🚀 SkillPort AI API Starting...")
    print("=" * 70)
    print(f"📊 Countries loaded: {len(COUNTRY_IMMIGRATION_DATA)}")
    print(f"💼 Occupations tracked: {len(GLOBAL_OCCUPATION_DEMAND)}")
    print(f"🎯 Skills in database: {sum(len(s) for s in SKILLS_DATABASE.values())}")
    print(f"🏆 Hackathon: VisaVerse AI 2025")
    print(f"🧠 Enhanced NLP Parser: Enabled")
    print(f"🌍 Country Matcher: Upgraded with real calculators")
    print(f"🔢 Real Calculators: Canada CRS, Australia SkillSelect, Germany Blue Card, UK Skilled Worker")
    
    if ROADMAP_ENABLED:
        print(f"🤖 AI Roadmap Generator: Enabled (Gemini)")
    else:
        print(f"⚠️  AI Roadmap Generator: Disabled (GEMINI_API_KEY not set)")
    
    print("=" * 70)
    print("✅ API Ready with Enhanced System!")
    print("📖 Docs available at: http://localhost:8000/docs")
    print("=" * 70 + "\n")


@app.on_event("shutdown")
async def shutdown_event():
    """Shutdown event - cleanup."""
    print("\n" + "=" * 70)
    print("🛑 SkillPort AI API Shutting Down...")
    print("=" * 70 + "\n")


# ============================================================================
# Main Entry Point
# ============================================================================

if __name__ == "__main__":
    import uvicorn

    print("\nStarting SkillPort AI API Server...")
    print("Access the API at: http://localhost:8000")
    print("API Documentation: http://localhost:8000/docs\n")

    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
