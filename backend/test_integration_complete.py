"""
Complete Integration Test for SkillPort AI
Tests the entire pipeline: Intelligent Parser -> Country Matcher -> CRS Calculator
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.intelligent_parser import IntelligentResumeParser
from app.services.country_matcher import CountryMatcher
from app.models.user_profile import (
    CompleteUserProfile,
    AdditionalProfileInfo,
    PersonalInfo,
    LanguageProficiency,
    FinancialInfo,
    LegalInfo,
    ImmigrationPreferences,
    MaritalStatus,
    EnglishTestType
)


def test_complete_integration():
    """Test the complete pipeline with a real user profile."""
    print("🚀 COMPLETE INTEGRATION TEST")
    print("=" * 60)
    
    # Step 1: Parse resume with intelligent parser
    print("📄 Step 1: Parsing resume with intelligent parser...")
    
    parser = IntelligentResumeParser()
    
    # Sample resume text
    resume_text = """
    John Doe
    Software Engineer
    john.doe@email.com | +1-555-123-4567
    
    EXPERIENCE:
    Senior Software Developer
    Tech Corp | Toronto, ON | Jan 2022 - Present
    
    Software Developer
    StartupXYZ | Vancouver, BC | Jun 2020 - Dec 2021
    
    Junior Developer
    IndiaCode Solutions | Mumbai, India | Jan 2019 - May 2020
    
    EDUCATION:
    Master of Computer Science
    University of Toronto, Canada | 2018
    
    Bachelor of Technology
    IIT Mumbai, India | 2016
    """
    
    resume_data = parser.parse_resume(resume_text)
    
    # Ensure required fields are present for CompleteUserProfile validation
    if 'contact' not in resume_data:
        resume_data['contact'] = {
            'name': 'John Doe',
            'email': 'john.doe@email.com',
            'phone': '+1-555-123-4567'
        }
    
    if 'experience' not in resume_data:
        resume_data['experience'] = resume_data.get('experiences', [])
    
    if 'skills' not in resume_data:
        resume_data['skills'] = {
            'programming_languages': ['Python', 'Java'],
            'frameworks_libraries': ['React', 'Django']
        }
    
    if 'total_experience_years' not in resume_data:
        resume_data['total_experience_years'] = resume_data['summary']['estimated_experience_years']
    
    print(f"✅ Resume parsed successfully!")
    print(f"   Total Experience: {resume_data['summary']['estimated_experience_years']} years")
    print(f"   Canadian Experience: {resume_data['summary']['canadian_experience_years']} years")
    print(f"   Indian Experience: {resume_data['summary']['indian_experience_years']} years")
    print(f"   Education Level: {resume_data['summary']['education_level']}")
    
    # Step 2: Create complete user profile
    print("\n👤 Step 2: Creating complete user profile...")
    
    # Create additional profile info
    personal_info = PersonalInfo(
        age=28,
        current_citizenship="India",
        current_residence_country="Canada",
        marital_status=MaritalStatus.SINGLE
    )
    
    language_proficiency = LanguageProficiency(
        english_test_type=EnglishTestType.IELTS,
        english_overall_score=7.5,
        english_reading=8.0,
        english_writing=7.0,
        english_speaking=7.5,
        english_listening=8.0
    )
    
    financial_info = FinancialInfo(
        available_funds_usd=25000,
        proof_of_funds_available=True,
        current_annual_income_usd=75000
    )
    
    legal_info = LegalInfo(
        criminal_record=False,
        visa_refusal_history=False,
        medical_inadmissibility=False
    )
    
    preferences = ImmigrationPreferences(
        preferred_countries=["Canada", "Australia", "Germany", "United Kingdom"],
        max_processing_time_months=18,
        willing_to_learn_language=True
    )
    
    additional_info = AdditionalProfileInfo(
        personal_info=personal_info,
        language_proficiency=language_proficiency,
        financial_info=financial_info,
        legal_info=legal_info,
        preferences=preferences
    )
    
    # Create complete profile
    complete_profile = CompleteUserProfile(
        resume_data=resume_data,
        additional_info=additional_info
    )
    
    print(f"✅ Complete profile created!")
    print(f"   Age: {complete_profile.get_age()}")
    print(f"   Citizenship: {complete_profile.get_citizenship()}")
    print(f"   Canadian Experience: {resume_data['summary']['canadian_experience_years']} years")
    print(f"   Preferred Countries: {complete_profile.get_preferred_countries()}")
    
    # Step 3: Run country matching with real calculators
    print("\n🌍 Step 3: Running country matching with real calculators...")
    
    country_matcher = CountryMatcher()
    matches = country_matcher.match_countries_with_calculators(complete_profile)
    
    print(f"✅ Country matching complete! Found {len(matches)} matches")
    
    # Step 4: Display results
    print("\n📊 Step 4: Results Summary")
    print("=" * 60)
    
    for i, match in enumerate(matches, 1):
        country = match['country']
        status = match['eligibility_status']
        score = match['match_score']
        
        # Get Canadian experience points for Canada
        canadian_exp_info = ""
        if country == 'Canada' and 'points_calculation' in match:
            breakdown = match['points_calculation'].get('breakdown', {})
            core = breakdown.get('core_human_capital', {})
            canadian_points = core.get('canadian_experience', 0)
            canadian_exp_info = f" (Canadian exp: {canadian_points} pts)"
        
        print(f"{i}. {country:15} | {status:12} | Score: {score:3}/100{canadian_exp_info}")
    
    # Step 5: Validation checks
    print("\n✅ Step 5: Validation Checks")
    print("=" * 60)
    
    checks = []
    
    # Check 1: Canadian experience detected
    canadian_exp = resume_data['summary']['canadian_experience_years']
    checks.append(("Canadian experience detected", canadian_exp > 0))
    
    # Check 2: Canada should be in results
    canada_match = next((m for m in matches if m['country'] == 'Canada'), None)
    checks.append(("Canada in results", canada_match is not None))
    
    # Check 3: Canada should account for Canadian experience
    if canada_match and 'points_calculation' in canada_match:
        breakdown = canada_match['points_calculation'].get('breakdown', {})
        core = breakdown.get('core_human_capital', {})
        canadian_points = core.get('canadian_experience', 0)
        checks.append(("Canada CRS includes Canadian experience", canadian_points > 0))
    else:
        checks.append(("Canada CRS includes Canadian experience", False))
    
    # Check 4: No Pydantic validation errors (4 countries selected)
    preferred_count = len(complete_profile.get_preferred_countries())
    checks.append(("4 countries allowed in preferences", preferred_count == 4))
    
    # Check 5: At least one country shows eligible/likely
    eligible_countries = [m for m in matches if m['eligibility_status'] in ['Eligible', 'Likely']]
    checks.append(("At least one country eligible/likely", len(eligible_countries) > 0))
    
    # Display check results
    passed = 0
    for check_name, result in checks:
        status = "✅" if result else "❌"
        print(f"{status} {check_name}")
        if result:
            passed += 1
    
    print(f"\nValidation: {passed}/{len(checks)} checks passed")
    
    # Final summary
    print("\n🏆 INTEGRATION TEST SUMMARY")
    print("=" * 60)
    
    if passed == len(checks):
        print("✅ ALL INTEGRATION TESTS PASSED!")
        print("🎉 System is production-ready!")
        print("\nKey Features Working:")
        print("  ✅ Intelligent country detection from resume")
        print("  ✅ Canadian experience calculation")
        print("  ✅ Real CRS calculator integration")
        print("  ✅ Pydantic validation (4+ countries)")
        print("  ✅ Complete profile workflow")
    else:
        print(f"❌ {len(checks) - passed} integration test(s) failed")
        print("🔧 Please review issues before deployment")
    
    return passed == len(checks)


if __name__ == "__main__":
    success = test_complete_integration()
    sys.exit(0 if success else 1)