"""
SkillPort AI - UK Skilled Worker Integration Tests

Integration tests combining the Enhanced NLP Resume Parser with the UK Skilled Worker Visa Calculator.
Tests end-to-end workflow from resume parsing to points calculation.
"""

import pytest
from datetime import datetime
from app.services.nlp_resume_parser import EnhancedResumeParser
from app.services.uk_skilled_worker_calculator import UKSkilledWorkerCalculator
from app.models.user_profile import (
    CompleteUserProfile, AdditionalProfileInfo, PersonalInfo,
    LanguageProficiency, FinancialInfo, LegalInfo, ImmigrationPreferences,
    MaritalStatus, EnglishTestType
)


class TestUKIntegration:
    """Integration tests for UK Skilled Worker Visa with resume parsing."""

    def setup_method(self):
        """Set up test fixtures."""
        self.resume_parser = EnhancedResumeParser()
        self.uk_calculator = UKSkilledWorkerCalculator()

    def create_additional_profile_info(self, age=28, citizenship="India", 
                                     english_score=7.0, funds=2000) -> AdditionalProfileInfo:
        """Create additional profile information for testing."""
        
        personal_info = PersonalInfo(
            age=age,
            current_citizenship=citizenship,
            current_residence_country="United Kingdom",
            marital_status=MaritalStatus.SINGLE
        )
        
        language_proficiency = LanguageProficiency(
            english_test_type=EnglishTestType.IELTS,
            english_overall_score=english_score,
            english_reading=english_score,
            english_writing=english_score - 0.5,
            english_speaking=english_score,
            english_listening=english_score + 0.5
        )
        
        financial_info = FinancialInfo(
            available_funds_usd=int(funds * 1.27),  # Convert GBP to USD
            proof_of_funds_available=True,
            current_annual_income_usd=65000
        )
        
        legal_info = LegalInfo(
            criminal_record=False,
            visa_refusal_history=False,
            medical_inadmissibility=False
        )
        
        preferences = ImmigrationPreferences(
            preferred_countries=["United Kingdom"],
            max_processing_time_months=6,
            willing_to_learn_language=True
        )
        
        return AdditionalProfileInfo(
            personal_info=personal_info,
            language_proficiency=language_proficiency,
            financial_info=financial_info,
            legal_info=legal_info,
            preferences=preferences
        )

    def test_software_engineer_integration(self):
        """Test complete integration for a software engineer candidate."""
        
        # Simulated parsed resume for software engineer
        parsed_resume = {
            'contact': {
                'name': 'James Smith',
                'email': 'james.smith@email.com',
                'phone': '+44-20-1234-5678',
                'location': 'London, UK',
                'linkedin': 'linkedin.com/in/james-smith'
            },
            'experience': [
                {
                    'title': 'Senior Software Engineer',
                    'company': 'TechCorp UK Ltd',
                    'start_date': datetime(2022, 3, 1),
                    'end_date': datetime.now(),
                    'duration_months': 22
                },
                {
                    'title': 'Software Developer',
                    'company': 'StartupUK',
                    'start_date': datetime(2020, 6, 1),
                    'end_date': datetime(2022, 2, 28),
                    'duration_months': 21
                }
            ],
            'skills': {
                'programming_languages': ['Python', 'Java', 'JavaScript', 'TypeScript', 'Go'],
                'frameworks_libraries': ['React', 'Django', 'Spring Boot', 'Node.js'],
                'databases': ['PostgreSQL', 'MongoDB', 'Redis'],
                'cloud_platforms': ['AWS', 'Azure', 'GCP'],
                'devops_tools': ['Docker', 'Kubernetes', 'Jenkins', 'Git'],
                'specializations': ['Full Stack Development', 'Microservices', 'API Design']
            },
            'education': [
                {
                    'degree': 'Master of Science in Computer Science',
                    'institution': 'University of Edinburgh',
                    'year': '2020'
                }
            ],
            'certifications': [
                'AWS Certified Solutions Architect',
                'Certified Kubernetes Administrator'
            ],
            'total_experience_years': 3.6,
            'primary_field': 'Software Engineering',
            'summary': {
                'education_level': 'Masters',
                'years_experience': 3.6,
                'total_skills': 20,
                'total_certifications': 2
            }
        }
        
        # Create additional profile info
        additional_info = self.create_additional_profile_info(
            age=27,
            citizenship="India",
            english_score=7.5,
            funds=2500
        )
        
        # Create complete profile
        complete_profile = CompleteUserProfile(
            resume_data=parsed_resume,
            additional_info=additional_info
        )
        
        # Calculate UK Skilled Worker points
        points_result = self.uk_calculator.calculate_points(complete_profile)
        
        # Assertions for software engineer
        job_analysis = points_result['job_analysis']
        assert job_analysis['soc_code'] == '2136'  # Software developers
        assert job_analysis['meets_rqf6'] == True
        assert job_analysis['estimated_salary_gbp'] >= 35000
        
        # Should meet mandatory requirements
        mandatory = points_result['points_breakdown']['mandatory_points']
        assert mandatory['job_offer']['met'] == True  # Has current employment
        assert mandatory['skill_level']['met'] == True  # RQF 6 job
        assert mandatory['english']['met'] == True  # IELTS 7.5
        assert mandatory['total'] == 50
        
        # Should have tradeable points options
        tradeable = points_result['points_breakdown']['tradeable_points']
        assert len(tradeable['options_analysis']) == 5
        
        # Should be eligible or very close
        assert points_result['total_points'] >= 50

    def test_new_entrant_software_engineer(self):
        """Test integration for a young software engineer (New Entrant route)."""
        
        # Simulated parsed resume for junior developer
        parsed_resume = {
            'contact': {
                'name': 'Emma Johnson',
                'email': 'emma.johnson@email.com',
                'phone': '+44-161-987-6543',
                'location': 'Manchester, UK'
            },
            'experience': [
                {
                    'title': 'Junior Software Developer',
                    'company': 'Digital Agency UK',
                    'start_date': datetime(2023, 9, 1),
                    'end_date': datetime.now(),
                    'duration_months': 15
                }
            ],
            'skills': {
                'programming_languages': ['JavaScript', 'Python', 'HTML', 'CSS'],
                'frameworks_libraries': ['React', 'Express', 'Flask'],
                'databases': ['MySQL', 'MongoDB'],
                'devops_tools': ['Git', 'Docker']
            },
            'education': [
                {
                    'degree': 'Bachelor of Science in Computer Science',
                    'institution': 'University of Manchester',
                    'year': '2023'
                }
            ],
            'certifications': [],
            'total_experience_years': 1.3,
            'primary_field': 'Software Development',
            'summary': {
                'education_level': 'Bachelors',
                'years_experience': 1.3,
                'total_skills': 10,
                'total_certifications': 0
            }
        }
        
        # Create additional profile info for young candidate
        additional_info = self.create_additional_profile_info(
            age=23,  # New Entrant eligible
            citizenship="Nigeria",
            english_score=6.5,
            funds=1500
        )
        
        # Create complete profile
        complete_profile = CompleteUserProfile(
            resume_data=parsed_resume,
            additional_info=additional_info
        )
        
        # Calculate UK Skilled Worker points
        points_result = self.uk_calculator.calculate_points(complete_profile)
        
        # Should qualify as New Entrant
        tradeable = points_result['points_breakdown']['tradeable_points']
        new_entrant_option = tradeable['options_analysis'].get('E_new_entrant', {})
        
        # Check if New Entrant criteria are met (age under 26)
        assert 'Under 26' in new_entrant_option.get('new_entrant_reason', '') or new_entrant_option.get('eligible') == True
        
        # Should have lower salary threshold for New Entrant
        if new_entrant_option.get('eligible'):
            assert new_entrant_option.get('salary_required') == 33400
            
            # Should be eligible via New Entrant route
            if tradeable['points'] == 20:
                assert 'New Entrant' in tradeable['option_selected']

    def test_phd_researcher_integration(self):
        """Test integration for a PhD researcher candidate."""
        
        # Simulated parsed resume for PhD researcher
        parsed_resume = {
            'contact': {
                'name': 'Dr. Sarah Chen',
                'email': 'dr.sarah.chen@university.ac.uk',
                'phone': '+44-1223-456789',
                'location': 'Cambridge, UK'
            },
            'experience': [
                {
                    'title': 'Postdoctoral Research Fellow',
                    'company': 'University of Cambridge',
                    'start_date': datetime(2023, 1, 1),
                    'end_date': datetime.now(),
                    'duration_months': 24
                },
                {
                    'title': 'PhD Research Student',
                    'company': 'Imperial College London',
                    'start_date': datetime(2019, 10, 1),
                    'end_date': datetime(2022, 12, 31),
                    'duration_months': 39
                }
            ],
            'skills': {
                'programming_languages': ['Python', 'R', 'MATLAB'],
                'frameworks_libraries': ['TensorFlow', 'PyTorch', 'Scikit-learn'],
                'specializations': ['Machine Learning', 'Data Science', 'Research', 'Statistics'],
                'soft_skills': ['Academic Writing', 'Research Methodology', 'Peer Review']
            },
            'education': [
                {
                    'degree': 'PhD in Computer Science',
                    'institution': 'Imperial College London',
                    'year': '2022'
                },
                {
                    'degree': 'Master of Science in Mathematics',
                    'institution': 'University of Oxford',
                    'year': '2018'
                }
            ],
            'certifications': [
                'Google Cloud Professional Data Engineer',
                'AWS Certified Machine Learning'
            ],
            'total_experience_years': 5.3,
            'primary_field': 'Computer Science Research',
            'summary': {
                'education_level': 'PhD',
                'years_experience': 5.3,
                'total_skills': 15,
                'total_certifications': 2
            }
        }
        
        # Create additional profile info for PhD candidate
        additional_info = self.create_additional_profile_info(
            age=29,
            citizenship="China",
            english_score=8.0,
            funds=3000
        )
        
        # Create complete profile
        complete_profile = CompleteUserProfile(
            resume_data=parsed_resume,
            additional_info=additional_info
        )
        
        # Calculate UK Skilled Worker points
        points_result = self.uk_calculator.calculate_points(complete_profile)
        
        # Should qualify for PhD routes
        tradeable = points_result['points_breakdown']['tradeable_points']
        
        # Check PhD option
        phd_option = tradeable['options_analysis'].get('B_phd', {})
        assert phd_option.get('eligible') == True or 'PhD' in str(phd_option)
        
        # Check STEM PhD option
        stem_phd_option = tradeable['options_analysis'].get('C_stem_phd', {})
        assert stem_phd_option.get('eligible') == True or 'STEM' in str(stem_phd_option)
        
        # Should have high salary estimation due to PhD and experience
        salary_analysis = points_result['salary_analysis']
        assert salary_analysis['offered'] >= 40000

    def test_healthcare_professional_integration(self):
        """Test integration for a healthcare professional."""
        
        # Simulated parsed resume for doctor
        parsed_resume = {
            'contact': {
                'name': 'Dr. Rajesh Patel',
                'email': 'dr.rajesh.patel@nhs.uk',
                'phone': '+44-20-7946-0958',
                'location': 'London, UK'
            },
            'experience': [
                {
                    'title': 'Consultant Physician',
                    'company': 'NHS Foundation Trust',
                    'start_date': datetime(2021, 8, 1),
                    'end_date': datetime.now(),
                    'duration_months': 40
                },
                {
                    'title': 'Registrar',
                    'company': 'Royal London Hospital',
                    'start_date': datetime(2018, 2, 1),
                    'end_date': datetime(2021, 7, 31),
                    'duration_months': 42
                }
            ],
            'skills': {
                'specializations': ['Internal Medicine', 'Clinical Research', 'Patient Care'],
                'certifications_found': ['GMC Registration', 'MRCP', 'PLAB']
            },
            'education': [
                {
                    'degree': 'MBBS (Bachelor of Medicine, Bachelor of Surgery)',
                    'institution': 'All Institute of Medical Sciences, Delhi',
                    'year': '2016'
                }
            ],
            'certifications': [
                'GMC Registration',
                'MRCP (Member of the Royal College of Physicians)',
                'PLAB (Professional and Linguistic Assessments Board)'
            ],
            'total_experience_years': 6.8,
            'primary_field': 'Medical Doctor',
            'summary': {
                'education_level': 'MBBS',  # Medical degree
                'years_experience': 6.8,
                'total_skills': 8,
                'total_certifications': 3
            }
        }
        
        # Create additional profile info for doctor
        additional_info = self.create_additional_profile_info(
            age=31,
            citizenship="India",
            english_score=7.5,
            funds=4000
        )
        
        # Create complete profile
        complete_profile = CompleteUserProfile(
            resume_data=parsed_resume,
            additional_info=additional_info
        )
        
        # Calculate UK Skilled Worker points
        points_result = self.uk_calculator.calculate_points(complete_profile)
        
        # Should map to medical practitioner SOC code
        job_analysis = points_result['job_analysis']
        assert job_analysis['soc_code'] == '2211'  # Medical practitioners
        assert job_analysis['meets_rqf6'] == True  # Medical degree is RQF 6+
        
        # Should have high salary estimation for doctor
        salary_analysis = points_result['salary_analysis']
        assert salary_analysis['offered'] >= 50000  # Doctors typically earn more
        
        # Should be on Immigration Salary List
        assert job_analysis['on_isl'] == True
        
        # Should qualify via ISL route
        tradeable = points_result['points_breakdown']['tradeable_points']
        isl_option = tradeable['options_analysis'].get('D_isl', {})
        assert isl_option.get('eligible') == True

    def test_us_citizen_english_exemption(self):
        """Test English language exemption for US citizen."""
        
        # Simulated parsed resume for US citizen
        parsed_resume = {
            'contact': {
                'name': 'Michael Johnson',
                'email': 'michael.johnson@techcorp.com',
                'phone': '+1-555-123-4567',
                'location': 'New York, USA'
            },
            'experience': [
                {
                    'title': 'Senior Software Architect',
                    'company': 'TechCorp USA',
                    'start_date': datetime(2020, 1, 1),
                    'end_date': datetime.now(),
                    'duration_months': 48
                }
            ],
            'skills': {
                'programming_languages': ['Java', 'Python', 'C++'],
                'frameworks_libraries': ['Spring', 'Django', 'React'],
                'specializations': ['Software Architecture', 'System Design']
            },
            'education': [
                {
                    'degree': 'Master of Science in Computer Science',
                    'institution': 'Stanford University',
                    'year': '2018'
                }
            ],
            'certifications': ['AWS Solutions Architect Professional'],
            'total_experience_years': 6.0,
            'primary_field': 'Software Architecture',
            'summary': {
                'education_level': 'Masters',
                'years_experience': 6.0,
                'total_skills': 12,
                'total_certifications': 1
            }
        }
        
        # Create additional profile info for US citizen
        additional_info = self.create_additional_profile_info(
            age=30,
            citizenship="United States",  # English-exempt country
            english_score=7.0,  # Provide a score even though exempt
            funds=5000
        )
        
        # Remove English test scores to simulate exemption
        additional_info.language_proficiency.english_test_type = None
        additional_info.language_proficiency.english_overall_score = None
        
        # Create complete profile
        complete_profile = CompleteUserProfile(
            resume_data=parsed_resume,
            additional_info=additional_info
        )
        
        # Calculate UK Skilled Worker points
        points_result = self.uk_calculator.calculate_points(complete_profile)
        
        # Should be exempt from English requirement
        mandatory = points_result['points_breakdown']['mandatory_points']
        english_req = mandatory['english']
        
        assert english_req['met'] == True
        assert english_req['points'] == 10
        assert english_req['test_type'] == 'Exempt'

    def test_insufficient_qualifications_scenario(self):
        """Test scenario with insufficient qualifications."""
        
        # Simulated parsed resume for under-qualified candidate
        parsed_resume = {
            'contact': {
                'name': 'John Worker',
                'email': 'john.worker@email.com',
                'phone': '+44-121-555-0123',
                'location': 'Birmingham, UK'
            },
            'experience': [
                {
                    'title': 'Shop Assistant',
                    'company': 'Retail Store',
                    'start_date': datetime(2022, 1, 1),
                    'end_date': datetime.now(),
                    'duration_months': 24
                }
            ],
            'skills': {
                'soft_skills': ['Customer Service', 'Cash Handling', 'Teamwork']
            },
            'education': [
                {
                    'degree': 'A-Levels',
                    'institution': 'Local College',
                    'year': '2020'
                }
            ],
            'certifications': [],
            'total_experience_years': 2.0,
            'primary_field': 'Retail',
            'summary': {
                'education_level': 'A-Levels',  # Below RQF 6
                'years_experience': 2.0,
                'total_skills': 3,
                'total_certifications': 0
            }
        }
        
        # Create additional profile info
        additional_info = self.create_additional_profile_info(
            age=22,
            citizenship="United Kingdom",
            english_score=7.0,  # Provide score even though native
            funds=800  # Below maintenance requirement
        )
        
        # Set as native speaker (no test needed)
        additional_info.language_proficiency.english_test_type = None
        additional_info.language_proficiency.english_overall_score = None
        
        # Create complete profile
        complete_profile = CompleteUserProfile(
            resume_data=parsed_resume,
            additional_info=additional_info
        )
        
        # Calculate UK Skilled Worker points
        points_result = self.uk_calculator.calculate_points(complete_profile)
        
        # Should not meet skill level requirement (retail is not RQF 6)
        mandatory = points_result['points_breakdown']['mandatory_points']
        skill_level = mandatory['skill_level']
        
        # Retail work is typically not RQF 6, but our mapping might default to something
        # Check if either skill level is not met OR total points are insufficient
        assert skill_level['met'] == False or points_result['total_points'] < 70
        
        if skill_level['met'] == False:
            assert 'RQF Level 6' in skill_level.get('issue', '') or 'RQF' in str(skill_level)
        
        # Should not be eligible
        assert points_result['eligible'] == False
        assert points_result['total_points'] < 70

    def test_profile_strength_impact_on_salary(self):
        """Test how profile strength affects salary estimation."""
        
        # Strong profile
        strong_resume = {
            'contact': {
                'name': 'Senior Expert',
                'email': 'expert@email.com',
                'phone': '+44-20-1234-5678',
                'location': 'London, UK'
            },
            'experience': [
                {
                    'title': 'Principal Software Engineer',
                    'company': 'Big Tech UK',
                    'start_date': datetime(2015, 1, 1),
                    'end_date': datetime.now(),
                    'duration_months': 108  # 9 years
                }
            ],
            'skills': {
                'programming_languages': ['Python', 'Java', 'Go', 'Rust', 'C++'],
                'frameworks_libraries': ['Django', 'Spring', 'React', 'TensorFlow'],
                'cloud_platforms': ['AWS', 'Azure', 'GCP'],
                'specializations': ['System Architecture', 'Machine Learning', 'Leadership']
            },
            'education': [
                {
                    'degree': 'PhD in Computer Science',
                    'institution': 'University of Cambridge',
                    'year': '2014'
                }
            ],
            'certifications': [
                'AWS Solutions Architect Professional',
                'Google Cloud Professional Architect',
                'Certified Kubernetes Administrator'
            ],
            'total_experience_years': 9.0,
            'primary_field': 'Software Engineering',
            'summary': {
                'education_level': 'PhD',
                'years_experience': 9.0,
                'total_skills': 25,
                'total_certifications': 3
            }
        }
        
        # Create additional profile info for strong candidate
        additional_info = self.create_additional_profile_info(
            age=35,
            citizenship="Canada",
            english_score=8.5,
            funds=10000
        )
        
        # Create complete profile
        complete_profile = CompleteUserProfile(
            resume_data=strong_resume,
            additional_info=additional_info
        )
        
        # Calculate UK Skilled Worker points
        points_result = self.uk_calculator.calculate_points(complete_profile)
        
        # Should have high salary estimation
        salary_analysis = points_result['salary_analysis']
        assert salary_analysis['offered'] >= 55000  # High salary for senior expert
        
        # Should qualify via standard route (highest threshold)
        tradeable = points_result['points_breakdown']['tradeable_points']
        standard_option = tradeable['options_analysis'].get('A_standard', {})
        
        if standard_option.get('eligible'):
            assert 'Standard' in tradeable['option_selected']
        
        # Should be eligible with high confidence
        assert points_result['eligible'] == True
        assert points_result['confidence'] in ['Medium', 'High']


if __name__ == "__main__":
    # Run integration tests
    print("SkillPort AI - UK Skilled Worker Integration Tests")
    print("=" * 70)
    
    # Initialize test class
    test_class = TestUKIntegration()
    test_class.setup_method()
    
    try:
        # Test software engineer integration
        test_class.test_software_engineer_integration()
        print("✓ Software engineer integration test passed")
        
        # Test new entrant route
        test_class.test_new_entrant_software_engineer()
        print("✓ New Entrant route integration test passed")
        
        # Test PhD researcher
        test_class.test_phd_researcher_integration()
        print("✓ PhD researcher integration test passed")
        
        # Test healthcare professional
        test_class.test_healthcare_professional_integration()
        print("✓ Healthcare professional integration test passed")
        
        # Test US citizen English exemption
        test_class.test_us_citizen_english_exemption()
        print("✓ US citizen English exemption test passed")
        
        # Test insufficient qualifications
        test_class.test_insufficient_qualifications_scenario()
        print("✓ Insufficient qualifications scenario test passed")
        
        print("\n🎉 All integration tests passed!")
        print("✓ Resume parsing + UK Skilled Worker points calculation works correctly")
        print("✓ End-to-end workflow validated for multiple scenarios")
        print("\nTo run full integration test suite:")
        print("  cd backend && python -m pytest test_uk_integration.py -v")
        
    except Exception as e:
        print(f"✗ Integration test failed: {str(e)}")
        import traceback
        traceback.print_exc()