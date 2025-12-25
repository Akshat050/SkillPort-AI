"""
SkillPort AI - Germany Blue Card Demo

Demonstration of the complete Germany EU Blue Card eligibility checker
with real-world scenarios and comprehensive output.
"""

from datetime import datetime
from app.services.germany_bluecard_checker import GermanyBlueCardChecker
from app.models.user_profile import (
    CompleteUserProfile, AdditionalProfileInfo, PersonalInfo,
    LanguageProficiency, FinancialInfo, LegalInfo, ImmigrationPreferences,
    MaritalStatus, EducationLevel, EnglishTestType
)


def create_demo_profile(scenario="software_engineer"):
    """Create demo profiles for different scenarios."""
    
    if scenario == "software_engineer":
        # Strong software engineer candidate
        resume_data = {
            'contact': {
                'name': 'Akshat Bhatt',
                'email': 'akshat.bhatt@email.com',
                'phone': '+1-555-123-4567',
                'location': 'San Francisco, CA',
                'linkedin': 'linkedin.com/in/akshat-bhatt'
            },
            'experience': [
                {
                    'title': 'Senior Machine Learning Engineer',
                    'company': 'TechCorp Inc.',
                    'start_date': datetime(2023, 5, 1),
                    'end_date': datetime.now(),
                    'duration_months': 20
                },
                {
                    'title': 'Software Developer',
                    'company': 'StartupXYZ',
                    'start_date': datetime(2021, 10, 1),
                    'end_date': datetime(2022, 11, 30),
                    'duration_months': 14
                }
            ],
            'skills': {
                'programming_languages': ['Python', 'JavaScript', 'Java', 'TypeScript', 'Go'],
                'frameworks_libraries': ['React', 'FastAPI', 'Django', 'TensorFlow', 'PyTorch'],
                'databases': ['PostgreSQL', 'MongoDB', 'Redis'],
                'cloud_platforms': ['AWS', 'Google Cloud Platform', 'Azure'],
                'devops_tools': ['Docker', 'Kubernetes', 'Jenkins', 'Git'],
                'specializations': ['Machine Learning', 'LangChain', 'LLMs', 'System Design']
            },
            'education': [
                {
                    'degree': 'Masters in Computer Science',
                    'institution': 'Stanford University',
                    'year': '2021'
                }
            ],
            'certifications': [
                'AWS Certified Solutions Architect',
                'Google Cloud Professional Data Engineer',
                'Certified Kubernetes Administrator (CKA)'
            ],
            'total_experience_years': 3.7,
            'primary_field': 'Machine Learning Engineer',
            'summary': {
                'education_level': 'Masters',
                'years_experience': 3.7,
                'total_skills': 25,
                'total_certifications': 3
            }
        }
        
        personal_info = PersonalInfo(
            age=28,
            current_citizenship="India",
            current_residence_country="United States",
            marital_status=MaritalStatus.SINGLE
        )
        
    elif scenario == "doctor":
        # Medical doctor candidate
        resume_data = {
            'contact': {
                'name': 'Dr. Sarah Johnson',
                'email': 'dr.sarah.johnson@hospital.com',
                'phone': '+1-555-987-6543',
                'location': 'Boston, MA'
            },
            'experience': [
                {
                    'title': 'Attending Physician - Internal Medicine',
                    'company': 'Massachusetts General Hospital',
                    'start_date': datetime(2022, 1, 1),
                    'end_date': datetime.now(),
                    'duration_months': 36
                },
                {
                    'title': 'Resident Physician',
                    'company': 'Johns Hopkins Hospital',
                    'start_date': datetime(2018, 7, 1),
                    'end_date': datetime(2021, 12, 31),
                    'duration_months': 42
                }
            ],
            'skills': {
                'specializations': ['Internal Medicine', 'Clinical Research', 'Medical Education'],
                'certifications_found': ['Board Certified in Internal Medicine', 'ACLS', 'BLS']
            },
            'education': [
                {
                    'degree': 'Doctor of Medicine (MD)',
                    'institution': 'Harvard Medical School',
                    'year': '2018'
                }
            ],
            'certifications': [
                'Board Certified in Internal Medicine',
                'ACLS Certification',
                'BLS Certification'
            ],
            'total_experience_years': 6.5,
            'primary_field': 'Medical Doctor',
            'summary': {
                'education_level': 'PhD',
                'years_experience': 6.5,
                'total_skills': 8,
                'total_certifications': 3
            }
        }
        
        personal_info = PersonalInfo(
            age=32,
            current_citizenship="Canada",
            current_residence_country="United States",
            marital_status=MaritalStatus.SINGLE
        )
    
    # Common additional info
    language_proficiency = LanguageProficiency(
        english_test_type=EnglishTestType.IELTS,
        english_overall_score=7.5,
        english_reading=8.0,
        english_writing=7.0,
        english_speaking=7.5,
        english_listening=8.0
    )
    
    financial_info = FinancialInfo(
        available_funds_usd=30000,
        proof_of_funds_available=True,
        current_annual_income_usd=85000
    )
    
    legal_info = LegalInfo(
        criminal_record=False,
        visa_refusal_history=False,
        medical_inadmissibility=False
    )
    
    preferences = ImmigrationPreferences(
        preferred_countries=["Germany"],
        max_processing_time_months=12,
        willing_to_learn_language=True
    )
    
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


def print_eligibility_results(result, candidate_name):
    """Print formatted eligibility results."""
    
    print(f"\n{'='*80}")
    print(f"🇩🇪 GERMANY EU BLUE CARD ELIGIBILITY ASSESSMENT")
    print(f"{'='*80}")
    print(f"Candidate: {candidate_name}")
    print(f"Assessment Date: {datetime.now().strftime('%B %d, %Y')}")
    
    # Eligibility Status
    status_emoji = "✅" if result['eligible'] else "❌"
    print(f"\n{status_emoji} ELIGIBILITY STATUS: {'ELIGIBLE' if result['eligible'] else 'NOT ELIGIBLE'}")
    print(f"📋 Eligibility Type: {result['eligibility_type']}")
    print(f"🎯 Confidence Level: {result['confidence']} - {result['confidence_reason']}")
    
    # Requirements Analysis
    print(f"\n📊 REQUIREMENTS ANALYSIS:")
    requirements = result['requirements_met']
    for req, status in requirements.items():
        emoji = "✅" if status else "❌"
        req_name = req.replace('_', ' ').title()
        print(f"  {emoji} {req_name}: {'Met' if status else 'Not Met'}")
    
    # Occupation Analysis
    print(f"\n👔 OCCUPATION ANALYSIS:")
    occ = result['occupation_analysis']
    print(f"  🏷️  Primary Field: {occ['occupation']}")
    print(f"  🔢 ISCO Code: {occ['isco_code']}")
    print(f"  ⚡ IT Role: {'Yes' if occ['is_it_role'] else 'No'}")
    print(f"  🎯 Shortage Occupation: {'Yes' if occ['is_shortage_occupation'] else 'No'}")
    print(f"  💰 Reduced Threshold Eligible: {'Yes' if occ['eligible_for_reduced_threshold'] else 'No'}")
    
    # Salary Analysis
    print(f"\n💰 SALARY ANALYSIS:")
    salary = result['salary_analysis']
    print(f"  📈 Estimated Salary: €{salary['estimated_salary_eur']:,} (${salary['estimated_salary_usd']:,} USD)")
    print(f"  🎯 General Threshold: €{salary['general_threshold_eur']:,} (${salary['general_threshold_usd']:,} USD)")
    print(f"  🎯 Shortage Threshold: €{salary['shortage_threshold_eur']:,} (${salary['shortage_threshold_usd']:,} USD)")
    print(f"  ✅ Meets General: {'Yes' if salary['meets_general'] else 'No'}")
    print(f"  ✅ Meets Shortage: {'Yes' if salary['meets_shortage'] else 'No'}")
    print(f"  📋 Applicable Track: {salary['applicable_track']}")
    
    # Missing Requirements
    if result['missing_critical_requirements']:
        print(f"\n❌ MISSING CRITICAL REQUIREMENTS:")
        for req in result['missing_critical_requirements']:
            print(f"  • {req}")
    
    if result['missing_optional_requirements']:
        print(f"\n⚠️  MISSING OPTIONAL REQUIREMENTS:")
        for req in result['missing_optional_requirements']:
            print(f"  • {req}")
    
    # Next Steps
    print(f"\n🚀 NEXT STEPS:")
    for i, step in enumerate(result['next_steps'], 1):
        print(f"  {i}. {step}")
    
    # Benefits
    print(f"\n🎁 EU BLUE CARD BENEFITS:")
    for benefit in result['benefits']:
        print(f"  • {benefit}")
    
    # Timeline
    print(f"\n⏰ TIMELINE:")
    timeline = result['timeline']
    print(f"  📅 Blue Card Validity: {timeline['blue_card_validity']}")
    print(f"  🏠 Permanent Residence: {timeline['permanent_residence_eligibility']}")
    
    # Important Notes
    print(f"\n📝 IMPORTANT NOTES:")
    for note in result['notes']:
        print(f"  • {note}")
    
    print(f"\n📚 OFFICIAL SOURCES:")
    for source in result['sources']:
        print(f"  • {source}")
    
    print(f"\n🔄 Last Updated: {result['last_updated']}")
    print(f"💰 Salary Thresholds Valid Until: {result['salary_thresholds_valid_until']}")


def main():
    """Run the Germany Blue Card eligibility demo."""
    
    print("🇩🇪 SkillPort AI - Germany EU Blue Card Eligibility Checker Demo")
    print("=" * 80)
    print("Demonstrating comprehensive eligibility assessment with real-world scenarios")
    
    # Initialize checker
    checker = GermanyBlueCardChecker()
    
    # Demo 1: Software Engineer
    print("\n🔍 DEMO 1: Machine Learning Engineer from India")
    software_profile = create_demo_profile("software_engineer")
    software_result = checker.check_eligibility(software_profile)
    print_eligibility_results(software_result, "Akshat Bhatt (ML Engineer)")
    
    # Demo 2: Medical Doctor
    print("\n🔍 DEMO 2: Medical Doctor from Canada")
    doctor_profile = create_demo_profile("doctor")
    doctor_result = checker.check_eligibility(doctor_profile)
    print_eligibility_results(doctor_result, "Dr. Sarah Johnson (Internal Medicine)")
    
    # Summary
    print(f"\n{'='*80}")
    print("📊 DEMO SUMMARY")
    print(f"{'='*80}")
    print(f"✅ Software Engineer Eligible: {'Yes' if software_result['eligible'] else 'No'}")
    print(f"✅ Medical Doctor Eligible: {'Yes' if doctor_result['eligible'] else 'No'}")
    print(f"\n🎯 Key Insights:")
    print(f"• Both candidates benefit from shortage occupation status")
    print(f"• IT roles have special provisions (degree not always required)")
    print(f"• Medical professionals have high salary potential")
    print(f"• Job offer remains the critical requirement for all candidates")
    print(f"\n🚀 Germany EU Blue Card Checker is production-ready!")
    print(f"   Ready for integration with SkillPort AI platform")


if __name__ == "__main__":
    main()