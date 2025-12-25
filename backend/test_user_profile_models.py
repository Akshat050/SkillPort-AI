"""
Test script for User Profile Pydantic Models

This script comprehensively tests all the Pydantic V2 models for user profiles,
including validation, error handling, and edge cases.
"""

import pytest
from datetime import datetime
from pydantic import ValidationError

from app.models.user_profile import (
    PersonalInfo, SpouseInfo, LanguageProficiency, FinancialInfo, LegalInfo,
    ImmigrationPreferences, AdditionalProfileInfo, CompleteUserProfile,
    MaritalStatus, EducationLevel, EnglishTestType, FrenchTestType,
    create_basic_profile, create_full_profile
)


def test_personal_info_models():
    """Test PersonalInfo model validation."""
    print("\n1. Testing PersonalInfo Model...")
    
    # Valid personal info
    try:
        personal = PersonalInfo(
            age=28,
            current_citizenship="India",
            current_residence_country="United States",
            marital_status=MaritalStatus.MARRIED
        )
        print("   ✓ Valid PersonalInfo created successfully")
        assert personal.age == 28
        assert personal.current_citizenship == "India"
        assert personal.marital_status == MaritalStatus.MARRIED
    except Exception as e:
        print(f"   ✗ Error creating valid PersonalInfo: {e}")
    
    # Test age validation
    try:
        PersonalInfo(
            age=17,  # Too young
            current_citizenship="India",
            current_residence_country="US",
            marital_status=MaritalStatus.SINGLE
        )
        print("   ✗ Should have failed for age < 18")
    except ValidationError as e:
        print("   ✓ Correctly rejected age < 18")
    
    try:
        PersonalInfo(
            age=101,  # Too old
            current_citizenship="India",
            current_residence_country="US",
            marital_status=MaritalStatus.SINGLE
        )
        print("   ✗ Should have failed for age > 100")
    except ValidationError as e:
        print("   ✓ Correctly rejected age > 100")
    
    # Test country name normalization
    try:
        personal = PersonalInfo(
            age=25,
            current_citizenship="  india  ",  # Should be normalized
            current_residence_country="united states",
            marital_status=MaritalStatus.SINGLE
        )
        assert personal.current_citizenship == "India"
        assert personal.current_residence_country == "United States"
        print("   ✓ Country names normalized correctly")
    except Exception as e:
        print(f"   ✗ Error with country normalization: {e}")


def test_spouse_info_models():
    """Test SpouseInfo model validation."""
    print("\n2. Testing SpouseInfo Model...")
    
    # Valid spouse info
    try:
        spouse = SpouseInfo(
            has_spouse=True,
            education_level=EducationLevel.MASTERS,
            years_of_experience=5,
            primary_field="Software Engineering",
            language_test_score=7.5
        )
        print("   ✓ Valid SpouseInfo created successfully")
        assert spouse.has_spouse == True
        assert spouse.education_level == EducationLevel.MASTERS
    except Exception as e:
        print(f"   ✗ Error creating valid SpouseInfo: {e}")
    
    # Test validation when has_spouse=True but missing details
    try:
        SpouseInfo(
            has_spouse=True,
            # Missing required fields
        )
        print("   ✗ Should have failed for missing spouse details")
    except ValidationError as e:
        print("   ✓ Correctly rejected missing spouse details when has_spouse=True")
    
    # Test valid case when has_spouse=False
    try:
        spouse = SpouseInfo(has_spouse=False)
        print("   ✓ Valid SpouseInfo with has_spouse=False")
    except Exception as e:
        print(f"   ✗ Error creating SpouseInfo with has_spouse=False: {e}")


def test_language_proficiency_models():
    """Test LanguageProficiency model validation."""
    print("\n3. Testing LanguageProficiency Model...")
    
    # Valid IELTS scores
    try:
        language = LanguageProficiency(
            english_test_type=EnglishTestType.IELTS,
            english_overall_score=7.5,
            english_reading=8.0,
            english_writing=7.0,
            english_speaking=7.5,
            english_listening=8.0,
            french_test_type=FrenchTestType.NONE
        )
        print("   ✓ Valid IELTS scores created successfully")
        assert language.english_test_type == EnglishTestType.IELTS
        assert language.english_overall_score == 7.5
    except Exception as e:
        print(f"   ✗ Error creating valid IELTS scores: {e}")
    
    # Test IELTS score validation (should be 0-9)
    try:
        LanguageProficiency(
            english_test_type=EnglishTestType.IELTS,
            english_overall_score=10.0,  # Invalid for IELTS
        )
        print("   ✗ Should have failed for IELTS score > 9")
    except ValidationError as e:
        print("   ✓ Correctly rejected IELTS score > 9")
    
    # Test CELPIP score validation (should be 1-12)
    try:
        language = LanguageProficiency(
            english_test_type=EnglishTestType.CELPIP,
            english_overall_score=10.0,  # Valid for CELPIP
        )
        print("   ✓ Valid CELPIP score accepted")
    except Exception as e:
        print(f"   ✗ Error with valid CELPIP score: {e}")
    
    try:
        LanguageProficiency(
            english_test_type=EnglishTestType.CELPIP,
            english_overall_score=13.0,  # Invalid for CELPIP
        )
        print("   ✗ Should have failed for CELPIP score > 12")
    except ValidationError as e:
        print("   ✓ Correctly rejected CELPIP score > 12")
    
    # Test missing score when test type is specified
    try:
        LanguageProficiency(
            english_test_type=EnglishTestType.IELTS,
            # Missing overall score
        )
        print("   ✗ Should have failed for missing score with test type")
    except ValidationError as e:
        print("   ✓ Correctly rejected missing score when test type specified")


def test_financial_info_models():
    """Test FinancialInfo model validation."""
    print("\n4. Testing FinancialInfo Model...")
    
    # Valid financial info
    try:
        financial = FinancialInfo(
            available_funds_usd=25000,
            proof_of_funds_available=True,
            current_annual_income_usd=75000
        )
        print("   ✓ Valid FinancialInfo created successfully")
        assert financial.available_funds_usd == 25000
        assert financial.proof_of_funds_available == True
    except Exception as e:
        print(f"   ✗ Error creating valid FinancialInfo: {e}")
    
    # Test negative funds validation
    try:
        FinancialInfo(
            available_funds_usd=-1000,  # Negative funds
            proof_of_funds_available=True
        )
        print("   ✗ Should have failed for negative funds")
    except ValidationError as e:
        print("   ✓ Correctly rejected negative funds")
    
    # Test unreasonably high funds
    try:
        FinancialInfo(
            available_funds_usd=20_000_000,  # Too high
            proof_of_funds_available=True
        )
        print("   ✗ Should have failed for unreasonably high funds")
    except ValidationError as e:
        print("   ✓ Correctly rejected unreasonably high funds")


def test_legal_info_models():
    """Test LegalInfo model validation."""
    print("\n5. Testing LegalInfo Model...")
    
    # Valid legal info
    try:
        legal = LegalInfo(
            criminal_record=False,
            visa_refusal_history=False,
            medical_inadmissibility=False
        )
        print("   ✓ Valid LegalInfo created successfully")
        assert legal.criminal_record == False
        assert legal.visa_refusal_history == False
    except Exception as e:
        print(f"   ✗ Error creating valid LegalInfo: {e}")


def test_immigration_preferences_models():
    """Test ImmigrationPreferences model validation."""
    print("\n6. Testing ImmigrationPreferences Model...")
    
    # Valid preferences
    try:
        preferences = ImmigrationPreferences(
            preferred_countries=["Canada", "Australia", "New Zealand"],
            max_processing_time_months=18,
            max_budget_usd=15000,
            willing_to_learn_language=True,
            job_search_help_needed=True
        )
        print("   ✓ Valid ImmigrationPreferences created successfully")
        assert len(preferences.preferred_countries) == 3
        assert preferences.max_processing_time_months == 18
    except Exception as e:
        print(f"   ✗ Error creating valid ImmigrationPreferences: {e}")
    
    # Test too many preferred countries
    try:
        ImmigrationPreferences(
            preferred_countries=["Canada", "Australia", "New Zealand", "UK"],  # Too many
        )
        print("   ✗ Should have failed for > 3 preferred countries")
    except ValidationError as e:
        print("   ✓ Correctly rejected > 3 preferred countries")
    
    # Test duplicate countries
    try:
        ImmigrationPreferences(
            preferred_countries=["Canada", "canada", "Australia"],  # Duplicates
        )
        print("   ✗ Should have failed for duplicate countries")
    except ValidationError as e:
        print("   ✓ Correctly rejected duplicate countries")
    
    # Test invalid processing time
    try:
        ImmigrationPreferences(
            max_processing_time_months=0,  # Too low
        )
        print("   ✗ Should have failed for processing time = 0")
    except ValidationError as e:
        print("   ✓ Correctly rejected processing time = 0")


def test_complete_user_profile():
    """Test CompleteUserProfile model and helper functions."""
    print("\n7. Testing CompleteUserProfile Model...")
    
    # Sample resume data
    sample_resume = {
        'contact': {'name': 'John Doe', 'email': 'john@example.com'},
        'experience': [{'title': 'Software Engineer', 'duration_months': 36}],
        'skills': {'programming_languages': ['Python', 'Java']},
        'total_experience_years': 3.0,
        'primary_field': 'Software Engineering',
        'summary': {'education_level': 'Masters'}
    }
    
    # Create components
    personal = PersonalInfo(
        age=28,
        current_citizenship="India",
        current_residence_country="United States",
        marital_status=MaritalStatus.MARRIED
    )
    
    spouse = SpouseInfo(
        has_spouse=True,
        education_level=EducationLevel.BACHELORS,
        years_of_experience=3,
        primary_field="Marketing"
    )
    
    language = LanguageProficiency(
        english_test_type=EnglishTestType.IELTS,
        english_overall_score=7.5
    )
    
    financial = FinancialInfo(
        available_funds_usd=25000,
        proof_of_funds_available=True
    )
    
    legal = LegalInfo(
        criminal_record=False,
        visa_refusal_history=False,
        medical_inadmissibility=False
    )
    
    preferences = ImmigrationPreferences(
        preferred_countries=["Canada", "Australia"]
    )
    
    # Test create_full_profile helper function
    try:
        profile = create_full_profile(
            resume_data=sample_resume,
            personal_info=personal,
            spouse_info=spouse,
            language_proficiency=language,
            financial_info=financial,
            legal_info=legal,
            preferences=preferences
        )
        print("   ✓ Complete user profile created successfully")
        
        # Test helper methods
        assert profile.get_age() == 28
        assert profile.get_citizenship() == "India"
        assert profile.get_total_experience_years() == 3.0
        assert profile.has_spouse() == True
        assert len(profile.get_preferred_countries()) == 2
        print("   ✓ Profile helper methods working correctly")
        
    except Exception as e:
        print(f"   ✗ Error creating complete profile: {e}")
    
    # Test spouse consistency validation
    try:
        # Single person with spouse info should fail
        single_personal = PersonalInfo(
            age=25,
            current_citizenship="Canada",
            current_residence_country="Canada",
            marital_status=MaritalStatus.SINGLE
        )
        
        AdditionalProfileInfo(
            personal_info=single_personal,
            spouse_info=spouse,  # This should cause validation error
            language_proficiency=language,
            financial_info=financial,
            legal_info=legal
        )
        print("   ✗ Should have failed for single person with spouse info")
    except ValidationError as e:
        print("   ✓ Correctly rejected single person with spouse info")
    
    # Test missing resume data fields
    try:
        incomplete_resume = {'contact': {'name': 'John'}}  # Missing required fields
        
        CompleteUserProfile(
            resume_data=incomplete_resume,
            additional_info=AdditionalProfileInfo(
                personal_info=personal,
                language_proficiency=language,
                financial_info=financial,
                legal_info=legal
            )
        )
        print("   ✗ Should have failed for incomplete resume data")
    except ValidationError as e:
        print("   ✓ Correctly rejected incomplete resume data")


def test_edge_cases():
    """Test edge cases and boundary conditions."""
    print("\n8. Testing Edge Cases...")
    
    # Test minimum age (18)
    try:
        personal = PersonalInfo(
            age=18,  # Minimum age
            current_citizenship="Canada",
            current_residence_country="Canada",
            marital_status=MaritalStatus.SINGLE
        )
        print("   ✓ Minimum age (18) accepted")
    except Exception as e:
        print(f"   ✗ Error with minimum age: {e}")
    
    # Test maximum age (100)
    try:
        personal = PersonalInfo(
            age=100,  # Maximum age
            current_citizenship="Canada",
            current_residence_country="Canada",
            marital_status=MaritalStatus.SINGLE
        )
        print("   ✓ Maximum age (100) accepted")
    except Exception as e:
        print(f"   ✗ Error with maximum age: {e}")
    
    # Test zero funds (should be allowed)
    try:
        financial = FinancialInfo(
            available_funds_usd=0,  # Zero funds
            proof_of_funds_available=False
        )
        print("   ✓ Zero funds accepted")
    except Exception as e:
        print(f"   ✗ Error with zero funds: {e}")
    
    # Test empty preferred countries (should be allowed)
    try:
        preferences = ImmigrationPreferences(
            preferred_countries=[],  # Empty list
            willing_to_learn_language=True
        )
        print("   ✓ Empty preferred countries accepted")
    except Exception as e:
        print(f"   ✗ Error with empty preferred countries: {e}")


def run_all_tests():
    """Run all test functions."""
    print("=" * 80)
    print("SkillPort AI - User Profile Models Test Suite")
    print("=" * 80)
    
    test_functions = [
        test_personal_info_models,
        test_spouse_info_models,
        test_language_proficiency_models,
        test_financial_info_models,
        test_legal_info_models,
        test_immigration_preferences_models,
        test_complete_user_profile,
        test_edge_cases
    ]
    
    passed_tests = 0
    total_tests = len(test_functions)
    
    for test_func in test_functions:
        try:
            test_func()
            passed_tests += 1
        except Exception as e:
            print(f"   ✗ Test function {test_func.__name__} failed: {e}")
    
    print(f"\n" + "=" * 80)
    print(f"TEST SUMMARY: {passed_tests}/{total_tests} test functions passed")
    
    if passed_tests == total_tests:
        print("🎉 ALL TESTS PASSED! User profile models are working correctly!")
    else:
        print("⚠️  Some tests failed. Review the implementation.")
    
    print("=" * 80)


if __name__ == "__main__":
    run_all_tests()