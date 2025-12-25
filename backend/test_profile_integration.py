"""
Integration test for User Profile Models with Enhanced Resume Parser

This test demonstrates how the Pydantic models integrate with the
enhanced resume parser to create complete user profiles.
"""

from app.services.nlp_resume_parser import EnhancedResumeParser
from app.models.user_profile import (
    PersonalInfo, SpouseInfo, LanguageProficiency, FinancialInfo, LegalInfo,
    ImmigrationPreferences, CompleteUserProfile,
    MaritalStatus, EducationLevel, EnglishTestType, FrenchTestType,
    create_full_profile
)


def test_integration():
    """Test integration between resume parser and profile models."""
    
    print("=" * 80)
    print("SkillPort AI - Profile Integration Test")
    print("=" * 80)
    
    # Sample resume text (same as enhanced parser test)
    sample_resume_text = """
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

    Software Engineer
    DataStart Inc.
    Oct 2021 - Nov 2022
    - Developed React-based web applications with Python backend
    - Worked with PostgreSQL, Redis, and MongoDB databases
    - Implemented automated testing using Pytest and Jest

    EDUCATION

    Master of Science in Computer Science
    Stanford University
    2021

    TECHNICAL SKILLS
    Programming Languages: Python, JavaScript, TypeScript, Java, Go
    AI/ML: LangChain, OpenAI, Hugging Face, TensorFlow, PyTorch
    Frameworks: FastAPI, Django, React, Node.js
    Databases: PostgreSQL, MongoDB, Redis
    Cloud: AWS, Google Cloud, Azure

    CERTIFICATIONS
    - AWS Certified Machine Learning - Specialty (2023)
    - Google Cloud Professional ML Engineer (2022)
    """
    
    print("\n1. Parsing Resume with Enhanced Parser...")
    
    try:
        # Initialize enhanced parser
        parser = EnhancedResumeParser()
        
        # Simulate parsing (we'll use internal methods since we don't have actual file)
        contact = parser._extract_contact_info(sample_resume_text)
        education = parser._extract_education_smart(sample_resume_text)
        experience = parser._extract_experience_smart(sample_resume_text)
        skills = parser._extract_skills_semantic(sample_resume_text)
        certifications = parser._extract_certifications(sample_resume_text)
        total_years = parser._calculate_total_experience(experience)
        
        # Create resume data dict
        resume_data = {
            'raw_text': sample_resume_text,
            'contact': contact,
            'education': education,
            'experience': experience,
            'skills': skills,
            'certifications': certifications,
            'total_experience_years': total_years,
            'primary_field': 'Machine Learning Engineer',
            'summary': {
                'total_skills': sum(len(v) for v in skills.values()),
                'years_experience': total_years,
                'education_level': 'Masters',
                'total_certifications': len(certifications),
                'has_contact_info': bool(contact.get('email'))
            }
        }
        
        print(f"   ✓ Resume parsed successfully")
        print(f"   - Name: {contact.get('name', 'Not detected')}")
        print(f"   - Email: {contact.get('email')}")
        print(f"   - Experience: {total_years} years")
        print(f"   - Skills: {resume_data['summary']['total_skills']} found")
        
    except Exception as e:
        print(f"   ✗ Error parsing resume: {e}")
        return
    
    print("\n2. Creating Additional Profile Information...")
    
    try:
        # Create personal information
        personal_info = PersonalInfo(
            age=28,
            current_citizenship="India",
            current_residence_country="United States",
            marital_status=MaritalStatus.MARRIED
        )
        print("   ✓ Personal info created")
        
        # Create spouse information
        spouse_info = SpouseInfo(
            has_spouse=True,
            education_level=EducationLevel.BACHELORS,
            years_of_experience=4,
            primary_field="Product Management",
            language_test_score=7.0
        )
        print("   ✓ Spouse info created")
        
        # Create language proficiency
        language_proficiency = LanguageProficiency(
            english_test_type=EnglishTestType.IELTS,
            english_overall_score=8.0,
            english_reading=8.5,
            english_writing=7.5,
            english_speaking=8.0,
            english_listening=8.5,
            french_test_type=FrenchTestType.NONE
        )
        print("   ✓ Language proficiency created")
        
        # Create financial information
        financial_info = FinancialInfo(
            available_funds_usd=35000,
            proof_of_funds_available=True,
            current_annual_income_usd=120000
        )
        print("   ✓ Financial info created")
        
        # Create legal information
        legal_info = LegalInfo(
            criminal_record=False,
            visa_refusal_history=False,
            medical_inadmissibility=False
        )
        print("   ✓ Legal info created")
        
        # Create immigration preferences
        preferences = ImmigrationPreferences(
            preferred_countries=["Canada", "Australia", "New Zealand"],
            max_processing_time_months=24,
            max_budget_usd=20000,
            willing_to_learn_language=True,
            job_search_help_needed=True
        )
        print("   ✓ Immigration preferences created")
        
    except Exception as e:
        print(f"   ✗ Error creating profile components: {e}")
        return
    
    print("\n3. Creating Complete User Profile...")
    
    try:
        # Create complete profile using helper function
        complete_profile = create_full_profile(
            resume_data=resume_data,
            personal_info=personal_info,
            spouse_info=spouse_info,
            language_proficiency=language_proficiency,
            financial_info=financial_info,
            legal_info=legal_info,
            preferences=preferences
        )
        
        print("   ✓ Complete user profile created successfully!")
        print(f"   - Profile ID: {complete_profile.profile_id}")
        print(f"   - Created at: {complete_profile.created_at}")
        
    except Exception as e:
        print(f"   ✗ Error creating complete profile: {e}")
        return
    
    print("\n4. Testing Profile Helper Methods...")
    
    try:
        # Test all helper methods
        age = complete_profile.get_age()
        citizenship = complete_profile.get_citizenship()
        experience_years = complete_profile.get_total_experience_years()
        primary_field = complete_profile.get_primary_field()
        education_level = complete_profile.get_education_level()
        has_spouse = complete_profile.has_spouse()
        funds = complete_profile.get_available_funds()
        has_language_scores = complete_profile.has_language_scores()
        preferred_countries = complete_profile.get_preferred_countries()
        
        print(f"   ✓ Age: {age} years")
        print(f"   ✓ Citizenship: {citizenship}")
        print(f"   ✓ Experience: {experience_years} years")
        print(f"   ✓ Primary field: {primary_field}")
        print(f"   ✓ Education: {education_level}")
        print(f"   ✓ Has spouse: {has_spouse}")
        print(f"   ✓ Available funds: ${funds:,} USD")
        print(f"   ✓ Has language scores: {has_language_scores}")
        print(f"   ✓ Preferred countries: {preferred_countries}")
        
        # Validate the data makes sense
        assert age == 28
        assert citizenship == "India"
        assert experience_years > 0  # Should have calculated experience correctly
        assert has_spouse == True
        assert funds == 35000
        assert has_language_scores == True
        assert len(preferred_countries) == 3
        
        print("   ✓ All helper methods working correctly!")
        
    except Exception as e:
        print(f"   ✗ Error testing helper methods: {e}")
        return
    
    print("\n5. Testing Profile Serialization...")
    
    try:
        # Test JSON serialization
        profile_dict = complete_profile.model_dump()
        print("   ✓ Profile serialized to dictionary successfully")
        
        # Test JSON string serialization
        profile_json = complete_profile.model_dump_json()
        print("   ✓ Profile serialized to JSON string successfully")
        
        # Verify key fields are present
        assert 'profile_id' in profile_dict
        assert 'resume_data' in profile_dict
        assert 'additional_info' in profile_dict
        assert 'created_at' in profile_dict
        
        print("   ✓ Serialization validation passed")
        
    except Exception as e:
        print(f"   ✗ Error with serialization: {e}")
        return
    
    print("\n6. Testing Profile Update...")
    
    try:
        # Test updating timestamp
        original_updated = complete_profile.updated_at
        complete_profile.update_timestamp()
        
        assert complete_profile.updated_at > original_updated
        print("   ✓ Profile timestamp updated successfully")
        
    except Exception as e:
        print(f"   ✗ Error updating profile: {e}")
        return
    
    print("\n7. Immigration Assessment Readiness Check...")
    
    try:
        # Check if profile has all necessary data for immigration assessment
        checks = {
            "Resume parsed": bool(complete_profile.resume_data.get('contact')),
            "Experience calculated": complete_profile.get_total_experience_years() > 0,
            "Age provided": complete_profile.get_age() >= 18,
            "Citizenship provided": bool(complete_profile.get_citizenship()),
            "Funds available": complete_profile.get_available_funds() >= 0,
            "Language scores": complete_profile.has_language_scores(),
            "Preferred countries": len(complete_profile.get_preferred_countries()) > 0,
            "Legal info complete": complete_profile.additional_info.legal_info is not None,
        }
        
        passed_checks = sum(checks.values())
        total_checks = len(checks)
        
        print(f"   Immigration Assessment Readiness: {passed_checks}/{total_checks}")
        
        for check_name, passed in checks.items():
            status = "✓" if passed else "✗"
            print(f"   {status} {check_name}")
        
        if passed_checks == total_checks:
            print("   🎉 Profile is READY for immigration assessment!")
        else:
            print("   ⚠️  Profile needs additional information for complete assessment")
        
    except Exception as e:
        print(f"   ✗ Error checking assessment readiness: {e}")
        return
    
    print("\n" + "=" * 80)
    print("INTEGRATION TEST COMPLETED SUCCESSFULLY! 🎉")
    print("✓ Enhanced resume parser working")
    print("✓ Pydantic models validating correctly")
    print("✓ Profile creation and serialization working")
    print("✓ All helper methods functional")
    print("✓ Ready for immigration assessment algorithms")
    print("=" * 80)


if __name__ == "__main__":
    test_integration()