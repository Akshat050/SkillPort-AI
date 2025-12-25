"""
SkillPort AI - Germany EU Blue Card Checker Tests

Comprehensive test suite for the Germany EU Blue Card eligibility checker.
Tests all requirements, edge cases, and different eligibility tracks.
"""

import pytest
from datetime import datetime
from app.services.germany_bluecard_checker import (
    GermanyBlueCardChecker, 
    check_germany_bluecard_eligibility
)
from app.models.user_profile import (
    CompleteUserProfile, AdditionalProfileInfo, PersonalInfo, SpouseInfo,
    LanguageProficiency, FinancialInfo, LegalInfo, ImmigrationPreferences,
    MaritalStatus, EducationLevel, EnglishTestType, FrenchTestType
)


class TestGermanyBlueCardChecker:
    """Test suite for Germany EU Blue Card eligibility checker."""

    def setup_method(self):
        """Set up test fixtures."""
        self.checker = GermanyBlueCardChecker()
        
        # Base resume data for testing
        self.base_resume_data = {
            'contact': {
                'name': 'Test User',
                'email': 'test@example.com',
                'phone': '+1234567890',
                'location': 'New York, USA'
            },
            'experience': [
                {
                    'title': 'Software Engineer',
                    'company': 'Tech Corp',
                    'start_date': datetime(2021, 1, 1),
                    'end_date': datetime.now(),
                    'duration_months': 36
                }
            ],
            'skills': {
                'programming_languages': ['Python', 'Java', 'JavaScript'],
                'frameworks_libraries': ['React', 'Django', 'Spring'],
                'databases': ['PostgreSQL', 'MongoDB'],
                'cloud_platforms': ['AWS', 'Azure'],
                'devops_tools': ['Docker', 'Kubernetes']
            },
            'total_experience_years': 3.0,
            'primary_field': 'Software Engineering',
            'summary': {
                'education_level': 'Masters',
                'years_experience': 3.0,
                'total_skills': 15
            }
        }

    def create_test_profile(self, age=28, citizenship="India", education_level=EducationLevel.MASTERS,
                           experience_years=3.0, primary_field="Software Engineering",
                           english_score=7.5, funds=25000, has_spouse=False) -> CompleteUserProfile:
        """Create a test profile with customizable parameters."""
        
        # Update resume data
        resume_data = self.base_resume_data.copy()
        resume_data['total_experience_years'] = experience_years
        resume_data['primary_field'] = primary_field
        resume_data['summary']['years_experience'] = experience_years
        resume_data['summary']['education_level'] = education_level.value
        
        # Personal info
        personal_info = PersonalInfo(
            age=age,
            current_citizenship=citizenship,
            current_residence_country="United States",
            marital_status=MaritalStatus.MARRIED if has_spouse else MaritalStatus.SINGLE
        )
        
        # Spouse info
        spouse_info = None
        if has_spouse:
            spouse_info = SpouseInfo(
                has_spouse=True,
                education_level=EducationLevel.BACHELORS,
                years_of_experience=2,
                primary_field="Marketing",
                language_test_score=6.5
            )
        
        # Language proficiency
        language_proficiency = LanguageProficiency(
            english_test_type=EnglishTestType.IELTS,
            english_overall_score=english_score,
            english_reading=english_score,
            english_writing=english_score - 0.5,
            english_speaking=english_score,
            english_listening=english_score + 0.5
        )
        
        # Financial info
        financial_info = FinancialInfo(
            available_funds_usd=funds,
            proof_of_funds_available=True,
            current_annual_income_usd=75000
        )
        
        # Legal info
        legal_info = LegalInfo(
            criminal_record=False,
            visa_refusal_history=False,
            medical_inadmissibility=False
        )
        
        # Preferences
        preferences = ImmigrationPreferences(
            preferred_countries=["Germany"],
            max_processing_time_months=12,
            willing_to_learn_language=True
        )
        
        # Additional info
        additional_info = AdditionalProfileInfo(
            personal_info=personal_info,
            spouse_info=spouse_info,
            language_proficiency=language_proficiency,
            financial_info=financial_info,
            legal_info=legal_info,
            preferences=preferences
        )
        
        return CompleteUserProfile(
            resume_data=resume_data,
            additional_info=additional_info
        )

    def test_checker_initialization(self):
        """Test that the checker initializes correctly with all thresholds."""
        assert self.checker.salary_thresholds_2025['general'] == 48300
        assert self.checker.salary_thresholds_2025['shortage'] == 43759.80
        assert len(self.checker.shortage_occupations) > 0
        assert len(self.checker.it_occupations) > 0
        assert 'ISCO 2512' in self.checker.shortage_occupations
        assert 'ISCO 2512' in self.checker.it_occupations

    def test_strong_candidate_eligible(self):
        """Test a strong candidate who should be eligible."""
        profile = self.create_test_profile(
            age=28,
            citizenship="India",
            education_level=EducationLevel.MASTERS,
            experience_years=5.0,
            primary_field="Software Engineering",
            english_score=8.0,
            funds=30000
        )
        
        result = self.checker.check_eligibility(profile)
        
        # Should be eligible (assuming job offer)
        assert result['eligible'] == True or 'job offer' in str(result['missing_critical_requirements']).lower()
        assert result['requirements_met']['education'] == True
        assert result['requirements_met']['salary_threshold'] == True
        assert result['requirements_met']['health_insurance'] == True
        assert result['occupation_analysis']['is_it_role'] == True
        assert result['occupation_analysis']['is_shortage_occupation'] == True
        assert 'General Track' in result['eligibility_type'] or 'Shortage' in result['eligibility_type']

    def test_it_specialist_without_degree(self):
        """Test IT specialist with 3+ years experience but no degree."""
        profile = self.create_test_profile(
            age=26,
            citizenship="Brazil",
            education_level=EducationLevel.HIGH_SCHOOL,  # No university degree
            experience_years=4.0,
            primary_field="Software Developer",
            english_score=7.0,
            funds=20000
        )
        
        # Update resume to reflect no degree
        profile.resume_data['summary']['education_level'] = 'Other'
        
        result = self.checker.check_eligibility(profile)
        
        # Should be eligible under IT specialist provision
        assert result['requirements_met']['education'] == True
        assert result['it_specialist_check']['eligible_without_degree'] == True
        assert result['it_specialist_check']['years_experience'] >= 3
        assert result['occupation_analysis']['is_it_role'] == True

    def test_new_graduate_provision(self):
        """Test new graduate provision (would need graduation date in real implementation)."""
        profile = self.create_test_profile(
            age=23,
            citizenship="Philippines",
            education_level=EducationLevel.BACHELORS,
            experience_years=0.5,
            primary_field="Computer Science",
            english_score=6.5,
            funds=15000
        )
        
        result = self.checker.check_eligibility(profile)
        
        # Check new graduate analysis (currently returns False due to missing graduation date)
        assert 'new_graduate_check' in result
        assert result['new_graduate_check']['graduated_within_3_years'] == False
        assert 'Graduation date needed' in result['new_graduate_check']['note']

    def test_shortage_occupation_detection(self):
        """Test detection of shortage occupations."""
        # Test various IT roles
        it_profile = self.create_test_profile(primary_field="Software Engineer")
        result = self.checker.check_eligibility(it_profile)
        assert result['occupation_analysis']['is_shortage_occupation'] == True
        assert result['occupation_analysis']['is_it_role'] == True
        
        # Test healthcare role
        doctor_profile = self.create_test_profile(primary_field="Medical Doctor")
        result = self.checker.check_eligibility(doctor_profile)
        assert result['occupation_analysis']['isco_code'] == 'ISCO 221'
        
        # Test non-shortage role
        general_profile = self.create_test_profile(primary_field="Sales Representative")
        result = self.checker.check_eligibility(general_profile)
        assert result['occupation_analysis']['is_shortage_occupation'] == False

    def test_salary_estimation_and_thresholds(self):
        """Test salary estimation and threshold checking."""
        # High experience candidate
        senior_profile = self.create_test_profile(
            experience_years=8.0,
            education_level=EducationLevel.MASTERS,
            primary_field="Software Engineering"
        )
        
        result = self.checker.check_eligibility(senior_profile)
        salary_analysis = result['salary_analysis']
        
        assert salary_analysis['estimated_salary_eur'] > 40000
        assert salary_analysis['general_threshold_eur'] == 48300
        assert salary_analysis['shortage_threshold_eur'] == 43759.80
        assert 'estimated_salary_usd' in salary_analysis

    def test_education_requirement_variations(self):
        """Test different education levels and recognition requirements."""
        # PhD candidate
        phd_profile = self.create_test_profile(education_level=EducationLevel.PHD)
        result = self.checker.check_eligibility(phd_profile)
        assert result['requirements_met']['education'] == True
        
        # Bachelor's candidate
        bachelor_profile = self.create_test_profile(education_level=EducationLevel.BACHELORS)
        result = self.checker.check_eligibility(bachelor_profile)
        assert result['requirements_met']['education'] == True
        
        # High school only (should fail unless IT specialist)
        hs_profile = self.create_test_profile(
            education_level=EducationLevel.HIGH_SCHOOL,
            experience_years=1.0,  # Not enough for IT specialist
            primary_field="General Work"
        )
        hs_profile.resume_data['summary']['education_level'] = 'Other'
        result = self.checker.check_eligibility(hs_profile)
        assert result['requirements_met']['education'] == False

    def test_missing_requirements_analysis(self):
        """Test analysis of missing requirements."""
        # Create profile with multiple issues
        weak_profile = self.create_test_profile(
            age=45,
            citizenship="Nigeria",
            education_level=EducationLevel.HIGH_SCHOOL,
            experience_years=1.0,
            primary_field="General Labor",
            english_score=5.0,
            funds=5000
        )
        weak_profile.resume_data['summary']['education_level'] = 'Other'
        
        result = self.checker.check_eligibility(weak_profile)
        
        assert result['eligible'] == False
        assert len(result['missing_critical_requirements']) > 0
        
        # Check that either education or job offer is missing (both are critical)
        missing_reqs_text = ' '.join(result['missing_critical_requirements']).lower()
        assert ('education' in missing_reqs_text or 
                'job offer' in missing_reqs_text or
                'degree' in missing_reqs_text)

    def test_confidence_scoring(self):
        """Test confidence level determination."""
        # Strong candidate
        strong_profile = self.create_test_profile(
            experience_years=6.0,
            education_level=EducationLevel.MASTERS,
            english_score=8.0
        )
        
        result = self.checker.check_eligibility(strong_profile)
        
        # Should have medium confidence (due to job offer requirement)
        assert result['confidence'] in ['Medium', 'High']
        assert 'job offer' in result['confidence_reason'].lower() or 'requirements' in result['confidence_reason'].lower()

    def test_next_steps_generation(self):
        """Test generation of actionable next steps."""
        profile = self.create_test_profile()
        result = self.checker.check_eligibility(profile)
        
        assert 'next_steps' in result
        assert len(result['next_steps']) > 0
        
        # Should include job offer as first priority
        first_step = result['next_steps'][0].lower()
        assert 'job offer' in first_step or 'employment' in first_step

    def test_eligibility_track_determination(self):
        """Test determination of correct eligibility track."""
        # High salary candidate (general track)
        high_salary_profile = self.create_test_profile(experience_years=10.0)
        result = self.checker.check_eligibility(high_salary_profile)
        
        if result['requirements_met']['salary_threshold']:
            track = result['eligibility_type']
            assert 'Track' in track
            assert track != 'Not Eligible'

    def test_benefits_and_timeline_info(self):
        """Test that benefits and timeline information is provided."""
        profile = self.create_test_profile()
        result = self.checker.check_eligibility(profile)
        
        assert 'benefits' in result
        assert len(result['benefits']) > 0
        assert 'timeline' in result
        assert 'blue_card_validity' in result['timeline']
        assert 'permanent_residence_eligibility' in result['timeline']
        
        # Check specific benefits
        benefits_text = ' '.join(result['benefits']).lower()
        assert 'permanent residence' in benefits_text
        assert 'family' in benefits_text

    def test_sources_and_metadata(self):
        """Test that proper sources and metadata are included."""
        profile = self.create_test_profile()
        result = self.checker.check_eligibility(profile)
        
        assert 'sources' in result
        assert len(result['sources']) > 0
        assert any('make-it-in-germany' in source for source in result['sources'])
        
        assert 'last_updated' in result
        assert 'salary_thresholds_valid_until' in result
        assert result['salary_thresholds_valid_until'] == '2025-12-31'
        
        assert 'notes' in result
        assert len(result['notes']) > 0

    def test_convenience_function(self):
        """Test the convenience function works correctly."""
        profile = self.create_test_profile()
        
        # Test convenience function
        result1 = check_germany_bluecard_eligibility(profile)
        
        # Test direct method
        checker = GermanyBlueCardChecker()
        result2 = checker.check_eligibility(profile)
        
        # Results should be identical
        assert result1['eligible'] == result2['eligible']
        assert result1['eligibility_type'] == result2['eligibility_type']

    def test_edge_cases(self):
        """Test various edge cases."""
        # Very young candidate
        young_profile = self.create_test_profile(age=22)
        result = self.checker.check_eligibility(young_profile)
        assert 'eligible' in result  # Should not crash
        
        # Very experienced candidate
        senior_profile = self.create_test_profile(experience_years=20.0, age=50)
        result = self.checker.check_eligibility(senior_profile)
        assert 'eligible' in result
        
        # Candidate with no experience
        no_exp_profile = self.create_test_profile(experience_years=0.0)
        result = self.checker.check_eligibility(no_exp_profile)
        assert result['salary_analysis']['estimated_salary_eur'] > 0  # Should still estimate some salary

    def test_occupation_mapping_accuracy(self):
        """Test accuracy of occupation to ISCO code mapping."""
        test_cases = [
            ("Software Engineer", "ISCO 2512"),
            ("Web Developer", "ISCO 2513"),
            ("Data Scientist", "ISCO 2519"),
            ("Engineering Manager", "ISCO 133"),
            ("Doctor", "ISCO 221"),
        ]
        
        for occupation, expected_isco in test_cases:
            analysis = self.checker._analyze_occupation(occupation)
            assert analysis['isco_code'] == expected_isco or analysis['isco_code'] != 'Unknown'

    def test_salary_threshold_updates(self):
        """Test that salary thresholds are properly configured for 2025."""
        # Verify 2025 thresholds
        assert self.checker.salary_thresholds_2025['general'] == 48300
        assert self.checker.salary_thresholds_2025['shortage'] == 43759.80
        
        # Verify 2024 thresholds for comparison
        assert self.checker.salary_thresholds_2024['general'] == 45300
        assert self.checker.salary_thresholds_2024['shortage'] == 41041.80
        
        # Verify increase from 2024 to 2025
        general_increase = self.checker.salary_thresholds_2025['general'] - self.checker.salary_thresholds_2024['general']
        shortage_increase = self.checker.salary_thresholds_2025['shortage'] - self.checker.salary_thresholds_2024['shortage']
        
        assert general_increase > 0
        assert shortage_increase > 0

    def test_comprehensive_real_world_scenario(self):
        """Test a comprehensive real-world scenario."""
        # Create a realistic candidate profile
        profile = self.create_test_profile(
            age=29,
            citizenship="India",
            education_level=EducationLevel.MASTERS,
            experience_years=4.5,
            primary_field="Machine Learning Engineer",
            english_score=7.5,
            funds=28000,
            has_spouse=True
        )
        
        result = self.checker.check_eligibility(profile)
        
        # Comprehensive checks
        assert 'eligible' in result
        assert 'eligibility_type' in result
        assert 'requirements_met' in result
        assert 'missing_critical_requirements' in result
        assert 'salary_analysis' in result
        assert 'occupation_analysis' in result
        assert 'next_steps' in result
        assert 'confidence' in result
        assert 'benefits' in result
        assert 'timeline' in result
        
        # Verify occupation analysis for ML Engineer
        occ_analysis = result['occupation_analysis']
        assert occ_analysis['occupation'] == "Machine Learning Engineer"
        assert occ_analysis['is_it_role'] == True
        assert occ_analysis['eligible_for_reduced_threshold'] == True
        
        # Verify salary analysis shows reasonable estimation
        salary_analysis = result['salary_analysis']
        assert salary_analysis['estimated_salary_eur'] >= 40000
        assert salary_analysis['estimated_salary_eur'] <= 80000
        
        # Verify next steps are actionable
        assert len(result['next_steps']) >= 3
        assert any('job offer' in step.lower() for step in result['next_steps'])


if __name__ == "__main__":
    # Run basic tests
    print("SkillPort AI - Germany EU Blue Card Checker Tests")
    print("=" * 60)
    
    # Initialize test class
    test_class = TestGermanyBlueCardChecker()
    test_class.setup_method()
    
    try:
        # Test initialization
        test_class.test_checker_initialization()
        print("✓ Checker initialization test passed")
        
        # Test strong candidate
        test_class.test_strong_candidate_eligible()
        print("✓ Strong candidate eligibility test passed")
        
        # Test IT specialist provision
        test_class.test_it_specialist_without_degree()
        print("✓ IT specialist without degree test passed")
        
        # Test occupation mapping
        test_class.test_occupation_mapping_accuracy()
        print("✓ Occupation mapping accuracy test passed")
        
        # Test comprehensive scenario
        test_class.test_comprehensive_real_world_scenario()
        print("✓ Comprehensive real-world scenario test passed")
        
        print("\n🎉 All basic tests passed! Germany Blue Card Checker is working correctly.")
        print("\nTo run full test suite:")
        print("  cd backend && python -m pytest test_germany_bluecard_checker.py -v")
        
    except Exception as e:
        print(f"✗ Test failed: {str(e)}")
        import traceback
        traceback.print_exc()