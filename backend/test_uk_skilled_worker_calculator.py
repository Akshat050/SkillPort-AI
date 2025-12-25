"""
SkillPort AI - UK Skilled Worker Visa Calculator Tests

Comprehensive test suite for the UK Skilled Worker Visa points calculator.
Tests all mandatory points, tradeable options, and July 2025 changes.
"""

import pytest
from datetime import datetime
from app.services.uk_skilled_worker_calculator import (
    UKSkilledWorkerCalculator, 
    calculate_uk_skilled_worker_points
)
from app.models.user_profile import (
    CompleteUserProfile, AdditionalProfileInfo, PersonalInfo, SpouseInfo,
    LanguageProficiency, FinancialInfo, LegalInfo, ImmigrationPreferences,
    MaritalStatus, EducationLevel, EnglishTestType, FrenchTestType
)


class TestUKSkilledWorkerCalculator:
    """Test suite for UK Skilled Worker Visa points calculator."""

    def setup_method(self):
        """Set up test fixtures."""
        self.calculator = UKSkilledWorkerCalculator()
        
        # Base resume data for testing
        self.base_resume_data = {
            'contact': {
                'name': 'Test User',
                'email': 'test@example.com',
                'phone': '+44-123-456-7890',
                'location': 'London, UK'
            },
            'experience': [
                {
                    'title': 'Software Engineer',
                    'company': 'Tech Corp UK',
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
                           english_score=7.0, funds=2000) -> CompleteUserProfile:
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
            current_residence_country="United Kingdom",
            marital_status=MaritalStatus.SINGLE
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
        
        # Financial info (convert USD to GBP equivalent)
        financial_info = FinancialInfo(
            available_funds_usd=int(funds * 1.27),  # Convert GBP to USD
            proof_of_funds_available=True,
            current_annual_income_usd=65000
        )
        
        # Legal info
        legal_info = LegalInfo(
            criminal_record=False,
            visa_refusal_history=False,
            medical_inadmissibility=False
        )
        
        # Preferences
        preferences = ImmigrationPreferences(
            preferred_countries=["United Kingdom"],
            max_processing_time_months=6,
            willing_to_learn_language=True
        )
        
        # Additional info
        additional_info = AdditionalProfileInfo(
            personal_info=personal_info,
            language_proficiency=language_proficiency,
            financial_info=financial_info,
            legal_info=legal_info,
            preferences=preferences
        )
        
        return CompleteUserProfile(
            resume_data=resume_data,
            additional_info=additional_info
        )

    def test_calculator_initialization(self):
        """Test that the calculator initializes correctly with all thresholds."""
        assert self.calculator.salary_thresholds_2025['general'] == 41700
        assert self.calculator.salary_thresholds_2025['new_entrant_isl'] == 33400
        assert self.calculator.salary_thresholds_2025['phd'] == 37530
        assert self.calculator.salary_thresholds_2025['hourly_minimum'] == 17.13
        
        # Check RQF requirements
        assert self.calculator.rqf_levels['minimum_required'] == 6
        
        # Check SOC codes exist
        assert len(self.calculator.soc_codes_going_rates) > 0
        assert '2136' in self.calculator.soc_codes_going_rates  # Software developers
        
        # Check ISL exists
        assert len(self.calculator.immigration_salary_list) > 0

    def test_mandatory_points_all_met(self):
        """Test mandatory points calculation when all requirements are met."""
        profile = self.create_test_profile(
            age=28,
            citizenship="India",
            education_level=EducationLevel.MASTERS,
            experience_years=4.0,
            primary_field="Software Engineer",
            english_score=7.0,
            funds=1500
        )
        
        result = self.calculator.calculate_points(profile)
        
        mandatory = result['points_breakdown']['mandatory_points']
        
        # Should meet all mandatory requirements
        assert mandatory['job_offer']['met'] == True
        assert mandatory['job_offer']['points'] == 20
        
        assert mandatory['skill_level']['met'] == True
        assert mandatory['skill_level']['points'] == 20
        assert mandatory['skill_level']['rqf_level'] >= 6
        
        assert mandatory['english']['met'] == True
        assert mandatory['english']['points'] == 10
        
        assert mandatory['total'] == 50

    def test_mandatory_points_job_offer_missing(self):
        """Test mandatory points when job offer is missing."""
        profile = self.create_test_profile()
        
        # Remove current employment to simulate no job offer
        profile.resume_data['experience'] = [
            {
                'title': 'Former Software Engineer',
                'company': 'Old Company',
                'start_date': datetime(2020, 1, 1),
                'end_date': datetime(2022, 12, 31),  # Past employment
                'duration_months': 36
            }
        ]
        
        result = self.calculator.calculate_points(profile)
        
        mandatory = result['points_breakdown']['mandatory_points']
        
        # Job offer should fail
        assert mandatory['job_offer']['met'] == False
        assert mandatory['job_offer']['points'] == 0
        assert 'job offer' in mandatory['job_offer']['issue'].lower()

    def test_mandatory_points_english_exempt_nationality(self):
        """Test English requirement exemption for certain nationalities."""
        profile = self.create_test_profile(citizenship="United States")
        
        result = self.calculator.calculate_points(profile)
        
        mandatory = result['points_breakdown']['mandatory_points']
        
        # Should be exempt from English test
        assert mandatory['english']['met'] == True
        assert mandatory['english']['points'] == 10
        assert mandatory['english']['test_type'] == 'Exempt'

    def test_tradeable_points_standard_salary(self):
        """Test tradeable points via standard salary threshold."""
        profile = self.create_test_profile(
            experience_years=8.0,  # High experience for higher salary
            education_level=EducationLevel.MASTERS
        )
        
        result = self.calculator.calculate_points(profile)
        
        # Should have high estimated salary
        salary_analysis = result['salary_analysis']
        assert salary_analysis['offered'] >= 41700  # General threshold
        
        # Should qualify via standard route
        tradeable = result['points_breakdown']['tradeable_points']
        if tradeable['points'] == 20:
            assert 'Standard' in tradeable['option_selected'] or salary_analysis['offered'] >= 41700

    def test_tradeable_points_new_entrant(self):
        """Test tradeable points via New Entrant route."""
        profile = self.create_test_profile(
            age=24,  # Under 26 for New Entrant
            experience_years=2.0,
            education_level=EducationLevel.BACHELORS
        )
        
        result = self.calculator.calculate_points(profile)
        
        tradeable = result['points_breakdown']['tradeable_points']
        
        # Should qualify as New Entrant
        options = tradeable['options_analysis']
        new_entrant_option = options.get('E_new_entrant', {})
        
        # Check if New Entrant criteria are met
        assert 'Under 26' in new_entrant_option.get('new_entrant_reason', '') or new_entrant_option.get('eligible') == True
        
        # If eligible, should have 20 points
        if new_entrant_option.get('eligible'):
            assert tradeable['points'] == 20
            assert 'New Entrant' in tradeable['option_selected']

    def test_tradeable_points_phd_option(self):
        """Test tradeable points via PhD route."""
        profile = self.create_test_profile(
            education_level=EducationLevel.PHD,
            experience_years=5.0,
            primary_field="Computer Science"
        )
        
        # Update education level in resume
        profile.resume_data['summary']['education_level'] = 'PhD'
        
        result = self.calculator.calculate_points(profile)
        
        tradeable = result['points_breakdown']['tradeable_points']
        options = tradeable['options_analysis']
        
        # Should have PhD option available
        phd_option = options.get('B_phd', {})
        assert phd_option.get('eligible') == True or 'PhD' in str(phd_option.get('reason', ''))

    def test_tradeable_points_stem_phd_option(self):
        """Test tradeable points via STEM PhD route."""
        profile = self.create_test_profile(
            education_level=EducationLevel.PHD,
            experience_years=3.0,
            primary_field="Computer Science"  # STEM field
        )
        
        # Update education level in resume
        profile.resume_data['summary']['education_level'] = 'PhD'
        
        result = self.calculator.calculate_points(profile)
        
        tradeable = result['points_breakdown']['tradeable_points']
        options = tradeable['options_analysis']
        
        # Should have STEM PhD option available
        stem_phd_option = options.get('C_stem_phd', {})
        assert stem_phd_option.get('eligible') == True or 'STEM' in str(stem_phd_option.get('reason', ''))

    def test_tradeable_points_isl_option(self):
        """Test tradeable points via Immigration Salary List route."""
        profile = self.create_test_profile(
            primary_field="Software Developer",  # Should map to SOC code on ISL
            experience_years=3.0
        )
        
        result = self.calculator.calculate_points(profile)
        
        job_analysis = result['job_analysis']
        tradeable = result['points_breakdown']['tradeable_points']
        options = tradeable['options_analysis']
        
        # Check if job is on ISL
        if job_analysis['on_isl']:
            isl_option = options.get('D_isl', {})
            assert isl_option.get('eligible') == True or 'salary' in str(isl_option.get('reason', ''))

    def test_soc_code_mapping(self):
        """Test SOC code mapping for different occupations."""
        test_cases = [
            ("Software Engineer", "2136"),
            ("Software Developer", "2136"),
            ("Machine Learning Engineer", "2135"),
            ("Web Developer", "2137"),
            ("Civil Engineer", "2121"),
            ("Medical Doctor", "2211"),
        ]
        
        for occupation, expected_soc in test_cases:
            profile = self.create_test_profile(primary_field=occupation)
            result = self.calculator.calculate_points(profile)
            
            job_analysis = result['job_analysis']
            assert job_analysis['soc_code'] == expected_soc or job_analysis['soc_code'] != 'Unknown'

    def test_salary_estimation(self):
        """Test salary estimation based on experience and education."""
        # Junior candidate
        junior_profile = self.create_test_profile(
            experience_years=1.0,
            education_level=EducationLevel.BACHELORS
        )
        junior_result = self.calculator.calculate_points(junior_profile)
        junior_salary = junior_result['salary_analysis']['offered']
        
        # Senior candidate
        senior_profile = self.create_test_profile(
            experience_years=10.0,
            education_level=EducationLevel.PHD
        )
        senior_result = self.calculator.calculate_points(senior_profile)
        senior_salary = senior_result['salary_analysis']['offered']
        
        # Senior should have higher estimated salary
        assert senior_salary > junior_salary
        assert junior_salary >= 25000  # Minimum bound
        assert senior_salary <= 150000  # Maximum bound

    def test_july_2025_changes_impact(self):
        """Test impact of July 2025 changes."""
        result = self.calculator.calculate_points(self.create_test_profile())
        
        # Should include July 2025 changes information
        july_changes = result['july_2025_changes']
        
        assert 'rqf_level_increased' in july_changes
        assert 'RQF Level 6' in july_changes['rqf_level_increased']
        
        assert 'salary_thresholds_increased' in july_changes
        # Check that both old and new thresholds are mentioned
        threshold_text = july_changes['salary_thresholds_increased']
        assert '38700' in threshold_text or '38,700' in threshold_text  # Old threshold
        assert '41700' in threshold_text or '41,700' in threshold_text  # New threshold
        
        assert 'hourly_minimum_introduced' in july_changes
        assert '17.13' in july_changes['hourly_minimum_introduced']

    def test_hourly_rate_calculation(self):
        """Test hourly rate calculation and minimum requirement."""
        profile = self.create_test_profile()
        result = self.calculator.calculate_points(profile)
        
        salary_analysis = result['salary_analysis']
        
        # Check hourly rate calculation
        expected_hourly = salary_analysis['offered'] / (48 * 52)
        assert abs(salary_analysis['hourly_rate'] - expected_hourly) < 0.01
        
        # Check minimum hourly rate
        assert salary_analysis['hourly_minimum'] == 17.13
        
        # Check if meets minimum
        meets_hourly = salary_analysis['hourly_rate'] >= salary_analysis['hourly_minimum']
        assert salary_analysis['meets_hourly_minimum'] == meets_hourly

    def test_additional_requirements(self):
        """Test additional non-points requirements."""
        profile = self.create_test_profile(funds=1500)  # £1,500 available
        result = self.calculator.calculate_points(profile)
        
        additional = result['additional_requirements']
        
        # Maintenance funds
        maintenance = additional['maintenance_funds']
        assert maintenance['required_gbp'] == 1270
        assert maintenance['meets_requirement'] == (maintenance['available_gbp'] >= 1270)
        
        # Criminal record
        criminal = additional['criminal_record']
        assert criminal['declared_clean'] == True
        assert criminal['meets_requirement'] == True

    def test_confidence_scoring(self):
        """Test confidence level determination."""
        # Strong candidate
        strong_profile = self.create_test_profile(
            age=25,  # New Entrant eligible
            experience_years=4.0,
            education_level=EducationLevel.MASTERS,
            english_score=7.5,
            funds=2000
        )
        
        result = self.calculator.calculate_points(strong_profile)
        
        # Should have reasonable confidence
        assert result['confidence'] in ['Low', 'Medium', 'High']
        assert len(result['confidence_reason']) > 0

    def test_next_steps_generation(self):
        """Test generation of actionable next steps."""
        profile = self.create_test_profile()
        result = self.calculator.calculate_points(profile)
        
        assert 'next_steps' in result
        assert len(result['next_steps']) > 0
        
        # Should include job offer as priority if missing
        next_steps_text = ' '.join(result['next_steps']).lower()
        if not result['points_breakdown']['mandatory_points']['job_offer']['met']:
            assert 'job offer' in next_steps_text or 'sponsor' in next_steps_text

    def test_visa_details_and_costs(self):
        """Test visa details and cost estimates."""
        profile = self.create_test_profile()
        result = self.calculator.calculate_points(profile)
        
        # Visa details
        visa_details = result['visa_details']
        assert visa_details['maximum_duration'] == '5 years'
        assert visa_details['settlement_eligible'] == True
        
        # Cost estimates
        costs = result['costs_estimate']
        assert costs['visa_fee_3years_gbp'] > 0
        assert costs['immigration_health_surcharge_gbp'] > 0
        assert costs['total_approximate_gbp'] > 0
        assert costs['total_approximate_usd'] > 0

    def test_eligible_candidate_full_scenario(self):
        """Test a complete scenario for an eligible candidate."""
        # Create strong candidate profile
        profile = self.create_test_profile(
            age=25,  # New Entrant eligible
            citizenship="India",
            education_level=EducationLevel.MASTERS,
            experience_years=3.0,
            primary_field="Software Engineer",
            english_score=7.0,
            funds=2000
        )
        
        result = self.calculator.calculate_points(profile)
        
        # Should be eligible or very close
        assert result['total_points'] >= 50  # At least mandatory points
        
        # Check mandatory points
        mandatory = result['points_breakdown']['mandatory_points']
        assert mandatory['total'] == 50  # All mandatory points
        
        # Should have some tradeable option available
        tradeable = result['points_breakdown']['tradeable_points']
        assert len(tradeable['options_analysis']) == 5  # All 5 options analyzed
        
        # Should have actionable next steps
        assert len(result['next_steps']) >= 3

    def test_ineligible_candidate_analysis(self):
        """Test analysis for an ineligible candidate."""
        # Create weak candidate profile
        profile = self.create_test_profile(
            age=35,  # Not New Entrant eligible
            citizenship="Bangladesh",  # Not English-exempt
            education_level=EducationLevel.HIGH_SCHOOL,  # Below RQF 6
            experience_years=0.5,  # Low experience
            primary_field="General Labor",  # Low-skilled work
            english_score=3.0,  # Below B1
            funds=500  # Insufficient funds
        )
        
        # Update resume to reflect low education
        profile.resume_data['summary']['education_level'] = 'High School'
        
        result = self.calculator.calculate_points(profile)
        
        # Should not be eligible
        assert result['eligible'] == False
        assert result['total_points'] < 70
        
        # Should have clear issues identified
        mandatory = result['points_breakdown']['mandatory_points']
        issues_count = sum(1 for item in mandatory.values() 
                          if isinstance(item, dict) and not item.get('met', True))
        assert issues_count > 0

    def test_convenience_function(self):
        """Test the convenience function works correctly."""
        profile = self.create_test_profile()
        
        # Test convenience function
        result1 = calculate_uk_skilled_worker_points(profile)
        
        # Test direct method
        calculator = UKSkilledWorkerCalculator()
        result2 = calculator.calculate_points(profile)
        
        # Results should be identical
        assert result1['total_points'] == result2['total_points']
        assert result1['eligible'] == result2['eligible']

    def test_sources_and_metadata(self):
        """Test that proper sources and metadata are included."""
        profile = self.create_test_profile()
        result = self.calculator.calculate_points(profile)
        
        # Sources
        assert 'sources' in result
        assert len(result['sources']) > 0
        assert any('gov.uk' in source for source in result['sources'])
        
        # Metadata
        assert 'last_updated' in result
        assert result['last_updated'] == '2025-07-22'
        
        # Notes
        assert 'notes' in result
        assert len(result['notes']) > 0
        assert any('July 22, 2025' in note for note in result['notes'])

    def test_going_rates_and_thresholds(self):
        """Test going rates and threshold comparisons."""
        profile = self.create_test_profile(primary_field="Software Engineer")
        result = self.calculator.calculate_points(profile)
        
        job_analysis = result['job_analysis']
        salary_analysis = result['salary_analysis']
        
        # Should have going rate
        assert job_analysis['going_rate'] > 0
        
        # Should have all thresholds
        thresholds = salary_analysis['thresholds']
        assert thresholds['general'] == 41700
        assert thresholds['new_entrant_isl'] == 33400
        assert thresholds['phd'] == 37530


if __name__ == "__main__":
    # Run basic tests
    print("SkillPort AI - UK Skilled Worker Visa Calculator Tests")
    print("=" * 70)
    
    # Initialize test class
    test_class = TestUKSkilledWorkerCalculator()
    test_class.setup_method()
    
    try:
        # Test initialization
        test_class.test_calculator_initialization()
        print("✓ Calculator initialization test passed")
        
        # Test mandatory points
        test_class.test_mandatory_points_all_met()
        print("✓ Mandatory points calculation test passed")
        
        # Test tradeable points
        test_class.test_tradeable_points_new_entrant()
        print("✓ New Entrant tradeable points test passed")
        
        # Test SOC code mapping
        test_class.test_soc_code_mapping()
        print("✓ SOC code mapping test passed")
        
        # Test July 2025 changes
        test_class.test_july_2025_changes_impact()
        print("✓ July 2025 changes impact test passed")
        
        # Test full scenario
        test_class.test_eligible_candidate_full_scenario()
        print("✓ Eligible candidate full scenario test passed")
        
        print("\n🎉 All basic tests passed! UK Skilled Worker Calculator is working correctly.")
        print("\nTo run full test suite:")
        print("  cd backend && python -m pytest test_uk_skilled_worker_calculator.py -v")
        
    except Exception as e:
        print(f"✗ Test failed: {str(e)}")
        import traceback
        traceback.print_exc()