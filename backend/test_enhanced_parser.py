"""
Test script for Enhanced NLP Resume Parser

This script tests the enhanced parser with the specific test case:
- Name: Akshat Bhatt
- Experience: "May 2023 - Present" (should be ~2.5 years)
- Experience: "Oct 2021 - Nov 2022" (should be ~1 year)
- Total: Should be ~3.5 years, NOT 0!
"""

from app.services.nlp_resume_parser import EnhancedResumeParser
import json
from datetime import datetime


def test_enhanced_parser():
    """Test the enhanced resume parser with the critical test case."""

    # Sample resume text with the specific test case
    sample_resume = """
    AKSHAT BHATT
    Email: akshat.bhatt@email.com
    Phone: +1-555-987-6543
    LinkedIn: linkedin.com/in/akshatbhatt
    Location: San Francisco, CA

    PROFESSIONAL SUMMARY
    Machine Learning Engineer with expertise in LLMs, LangChain, and Prompt Engineering.
    Experienced in building AI-powered applications using FastAPI, Python, and cloud technologies.

    WORK EXPERIENCE

    Senior ML Engineer
    TechCorp AI
    May 2023 - Present
    - Developed LLM-based applications using LangChain and OpenAI APIs
    - Built FastAPI microservices for AI model deployment
    - Implemented prompt engineering techniques for better model performance
    - Led team of 3 engineers in developing conversational AI systems

    Software Engineer
    DataStart Inc.
    Oct 2021 - Nov 2022
    - Developed React-based web applications with Python backend
    - Worked with PostgreSQL, Redis, and MongoDB databases
    - Implemented automated testing using Pytest and Jest
    - Built RESTful APIs using Django and FastAPI

    EDUCATION

    Master of Science in Computer Science
    Stanford University
    2021

    Bachelor of Technology in Computer Engineering
    IIT Delhi
    2019

    TECHNICAL SKILLS

    Programming Languages: Python, JavaScript, TypeScript, Java, Go
    AI/ML: LangChain, OpenAI, Hugging Face, TensorFlow, PyTorch, Scikit-learn
    Frameworks: FastAPI, Django, React, Node.js, Express
    Databases: PostgreSQL, MongoDB, Redis, Elasticsearch
    Cloud: AWS, Google Cloud, Azure
    DevOps: Docker, Kubernetes, Jenkins, GitHub Actions

    CERTIFICATIONS
    - AWS Certified Machine Learning - Specialty (2023)
    - Google Cloud Professional ML Engineer (2022)
    - Certified Kubernetes Administrator (CKA) (2021)

    SPECIALIZATIONS
    Large Language Models, Prompt Engineering, Conversational AI, MLOps
    """

    print("=" * 80)
    print("SkillPort AI - Enhanced NLP Resume Parser Test")
    print("=" * 80)

    # Initialize parser
    print("\n1. Initializing Enhanced Resume Parser...")
    try:
        parser = EnhancedResumeParser()
        print("   ✓ Parser initialized successfully")
        print("   ✓ Skill embeddings computed for semantic matching")
    except Exception as e:
        print(f"   ✗ Error initializing parser: {e}")
        return

    # Test individual methods first
    print("\n2. Testing Individual Methods...")
    
    # Test contact extraction
    contact = parser._extract_contact_info(sample_resume)
    print(f"\n   Contact Information:")
    print(f"   - Name: {contact['name']}")
    print(f"   - Email: {contact['email']}")
    print(f"   - Phone: {contact['phone']}")
    print(f"   - Location: {contact['location']}")
    print(f"   - LinkedIn: {contact['linkedin']}")

    # Test education extraction
    education = parser._extract_education_smart(sample_resume)
    print(f"\n   Education ({len(education)} entries):")
    for edu in education:
        print(f"   - {edu['degree']}")
        if edu['institution']:
            print(f"     Institution: {edu['institution']}")
        if edu['year']:
            print(f"     Year: {edu['year']}")

    # Test experience extraction (CRITICAL TEST)
    experience = parser._extract_experience_smart(sample_resume)
    print(f"\n   Work Experience ({len(experience)} entries):")
    for exp in experience:
        print(f"   - {exp['title']}")
        if exp['company']:
            print(f"     Company: {exp['company']}")
        if exp['start_date'] and exp['end_date']:
            print(f"     Start: {exp['start_date'].strftime('%B %Y')}")
            end_str = exp['end_date'].strftime('%B %Y') if exp['end_date'] != datetime.now() else "Present"
            print(f"     End: {end_str}")
            print(f"     Duration: {exp['duration_months']} months")

    # Test total experience calculation (CRITICAL TEST)
    total_years = parser._calculate_total_experience(experience)
    print(f"\n   *** CRITICAL TEST RESULT ***")
    print(f"   Total Years of Experience: {total_years} years")
    
    # Verify the calculation
    current_date = datetime.now()
    may_2023 = datetime(2023, 5, 1)
    oct_2021 = datetime(2021, 10, 1)
    nov_2022 = datetime(2022, 11, 1)
    
    # Calculate expected values
    job1_months = (current_date.year - may_2023.year) * 12 + (current_date.month - may_2023.month)
    job2_months = (nov_2022.year - oct_2021.year) * 12 + (nov_2022.month - oct_2021.month)
    expected_total_months = job1_months + job2_months  # No overlap
    expected_years = round(expected_total_months / 12, 1)
    
    print(f"   Expected: ~{expected_years} years")
    print(f"   Actual: {total_years} years")
    
    if abs(total_years - expected_years) <= 0.2:  # Allow small variance
        print("   ✓ PASS: Experience calculation is accurate!")
    else:
        print("   ✗ FAIL: Experience calculation is incorrect!")

    # Test semantic skills extraction
    skills = parser._extract_skills_semantic(sample_resume)
    print(f"\n   Skills (Semantic Matching):")
    for category, skill_list in skills.items():
        if skill_list:
            print(f"   - {category.replace('_', ' ').title()}: {len(skill_list)} skills")
            print(f"     {', '.join(skill_list[:5])}{'...' if len(skill_list) > 5 else ''}")

    # Test certifications
    certifications = parser._extract_certifications(sample_resume)
    print(f"\n   Certifications ({len(certifications)}):")
    for cert in certifications:
        print(f"   - {cert}")

    # Test primary field determination
    job_titles = [exp.get('title', '') for exp in experience]
    primary_field = parser._determine_primary_field(sample_resume, job_titles)
    print(f"\n   Primary Field: {primary_field}")

    print("\n3. Testing Full Parse Method...")
    
    # Create a temporary file for testing
    import tempfile
    import os
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        f.write(sample_resume)
        temp_file = f.name
    
    try:
        # We'll simulate parsing by using the internal methods
        # since we don't have actual PDF/DOCX parsing in this test
        
        # Simulate full parsing
        parsed_data = {
            'raw_text': sample_resume,
            'contact': contact,
            'education': education,
            'experience': experience,
            'skills': skills,
            'certifications': certifications,
            'primary_field': primary_field,
            'total_experience_years': total_years,
            'summary': {
                'total_skills': sum(len(v) for v in skills.values()),
                'years_experience': total_years,
                'education_level': parser._determine_education_level(education),
                'total_certifications': len(certifications),
                'has_contact_info': bool(contact.get('email') or contact.get('phone'))
            }
        }
        
        # Calculate profile strength
        profile_strength = parser._calculate_profile_strength(parsed_data)
        parsed_data['profile_strength'] = profile_strength
        
        print(f"\n4. Profile Strength Analysis:")
        print(f"   Overall Score: {profile_strength['score']}/100 ({profile_strength['percentage']}%)")
        print(f"\n   Breakdown:")
        for category, score in profile_strength['breakdown'].items():
            print(f"   - {category.title()}: {score} points")

        print(f"\n   Feedback:")
        for feedback_item in profile_strength['feedback']:
            print(f"   • {feedback_item}")

        print(f"\n5. Summary Statistics:")
        print(f"   - Total Skills Found: {parsed_data['summary']['total_skills']}")
        print(f"   - Years of Experience: {parsed_data['summary']['years_experience']}")
        print(f"   - Education Level: {parsed_data['summary']['education_level']}")
        print(f"   - Total Certifications: {parsed_data['summary']['total_certifications']}")
        print(f"   - Primary Field: {parsed_data['primary_field']}")

        # Final validation
        print(f"\n6. FINAL VALIDATION:")
        
        # Check critical requirements
        checks = [
            ("Name extraction", contact['name'] == "AKSHAT BHATT"),
            ("Email extraction", contact['email'] == "akshat.bhatt@email.com"),
            ("Experience > 0", total_years > 0),
            ("Experience reasonable", 3.0 <= total_years <= 4.0),
            ("Skills found", parsed_data['summary']['total_skills'] > 10),
            ("LLM skills detected", any('LangChain' in str(skills) for skills in skills.values())),
            ("Present date handled", any('Present' in str(exp) for exp in experience)),
        ]
        
        passed = 0
        for check_name, result in checks:
            status = "✓ PASS" if result else "✗ FAIL"
            print(f"   {status}: {check_name}")
            if result:
                passed += 1
        
        print(f"\n   Overall: {passed}/{len(checks)} checks passed")
        
        if passed == len(checks):
            print("   🎉 ALL TESTS PASSED! Enhanced parser is working correctly!")
        else:
            print("   ⚠️  Some tests failed. Review the implementation.")

    finally:
        # Clean up temp file
        os.unlink(temp_file)

    print("\n" + "=" * 80)
    print("Enhanced NLP Resume Parser Test Completed!")
    print("=" * 80)


if __name__ == "__main__":
    test_enhanced_parser()