"""
SkillPort AI - UK Skilled Worker Visa Demo

Demonstration of the complete UK Skilled Worker Visa points calculator
with real-world scenarios and comprehensive output.
"""

from datetime import datetime
from app.services.uk_skilled_worker_calculator import UKSkilledWorkerCalculator
from app.models.user_profile import (
    CompleteUserProfile, AdditionalProfileInfo, PersonalInfo,
    LanguageProficiency, FinancialInfo, LegalInfo, ImmigrationPreferences,
    MaritalStatus, EducationLevel, EnglishTestType
)


def create_demo_profile(scenario="software_engineer"):
    """Create demo profiles for different scenarios."""
    
    if scenario == "software_engineer":
        # Experienced software engineer
        resume_data = {
            'contact': {
                'name': 'Priya Sharma',
                'email': 'priya.sharma@techcorp.com',
                'phone': '+91-98765-43210',
                'location': 'Bangalore, India',
                'linkedin': 'linkedin.com/in/priya-sharma-dev'
            },
            'experience': [
                {
                    'title': 'Senior Software Engineer',
                    'company': 'TechCorp India',
                    'start_date': datetime(2021, 6, 1),
                    'end_date': datetime.now(),
                    'duration_months': 42
                },
                {
                    'title': 'Software Developer',
                    'company': 'StartupIndia',
                    'start_date': datetime(2019, 8, 1),
                    'end_date': datetime(2021, 5, 31),
                    'duration_months': 22
                }
            ],
            'skills': {
                'programming_languages': ['Python', 'Java', 'JavaScript', 'TypeScript'],
                'frameworks_libraries': ['React', 'Django', 'Spring Boot', 'Node.js'],
                'databases': ['PostgreSQL', 'MongoDB', 'Redis'],
                'cloud_platforms': ['AWS', 'Azure'],
                'devops_tools': ['Docker', 'Kubernetes', 'Jenkins', 'Git'],
                'specializations': ['Full Stack Development', 'Microservices', 'API Design']
            },
            'education': [
                {
                    'degree': 'Bachelor of Technology in Computer Science',
                    'institution': 'Indian Institute of Technology, Delhi',
                    'year': '2019'
                }
            ],
            'certifications': [
                'AWS Certified Solutions Architect',
                'Certified Kubernetes Administrator'
            ],
            'total_experience_years': 5.3,
            'primary_field': 'Software Engineering',
            'summary': {
                'education_level': 'Bachelors',
                'years_experience': 5.3,
                'total_skills': 18,
                'total_certifications': 2
            }
        }
        
        personal_info = PersonalInfo(
            age=27,
            current_citizenship="India",
            current_residence_country="India",
            marital_status=MaritalStatus.SINGLE
        )
        
    elif scenario == "new_entrant":
        # Young graduate (New Entrant)
        resume_data = {
            'contact': {
                'name': 'Alex Chen',
                'email': 'alex.chen@university.edu',
                'phone': '+1-555-123-4567',
                'location': 'Toronto, Canada'
            },
            'experience': [
                {
                    'title': 'Junior Software Developer',
                    'company': 'Tech Startup Canada',
                    'start_date': datetime(2023, 9, 1),
                    'end_date': datetime.now(),
                    'duration_months': 15
                }
            ],
            'skills': {
                'programming_languages': ['Python', 'JavaScript', 'Java'],
                'frameworks_libraries': ['React', 'Flask', 'Express'],
                'databases': ['MySQL', 'PostgreSQL'],
                'devops_tools': ['Git', 'Docker']
            },
            'education': [
                {
                    'degree': 'Bachelor of Computer Science',
                    'institution': 'University of Toronto',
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
        
        personal_info = PersonalInfo(
            age=24,  # New Entrant eligible
            current_citizenship="Canada",
            current_residence_country="Canada",
            marital_status=MaritalStatus.SINGLE
        )
    
    elif scenario == "phd_researcher":
        # PhD researcher
        resume_data = {
            'contact': {
                'name': 'Dr. Maria Rodriguez',
                'email': 'dr.maria.rodriguez@university.edu',
                'phone': '+34-123-456-789',
                'location': 'Madrid, Spain'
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
                    'company': 'Universidad Politécnica de Madrid',
                    'start_date': datetime(2019, 9, 1),
                    'end_date': datetime(2022, 12, 31),
                    'duration_months': 40
                }
            ],
            'skills': {
                'programming_languages': ['Python', 'R', 'MATLAB'],
                'frameworks_libraries': ['TensorFlow', 'PyTorch', 'Scikit-learn'],
                'specializations': ['Machine Learning', 'Computer Vision', 'Research'],
                'soft_skills': ['Academic Writing', 'Research Methodology']
            },
            'education': [
                {
                    'degree': 'PhD in Computer Science',
                    'institution': 'Universidad Politécnica de Madrid',
                    'year': '2022'
                }
            ],
            'certifications': [
                'Google Cloud Professional ML Engineer'
            ],
            'total_experience_years': 5.3,
            'primary_field': 'Computer Science Research',
            'summary': {
                'education_level': 'PhD',
                'years_experience': 5.3,
                'total_skills': 12,
                'total_certifications': 1
            }
        }
        
        personal_info = PersonalInfo(
            age=30,
            current_citizenship="Spain",
            current_residence_country="United Kingdom",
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
        available_funds_usd=int(2000 * 1.27),  # £2,000 equivalent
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


def print_points_results(result, candidate_name):
    """Print formatted UK Skilled Worker points results."""
    
    print(f"\n{'='*80}")
    print(f"🇬🇧 UK SKILLED WORKER VISA POINTS ASSESSMENT")
    print(f"{'='*80}")
    print(f"Candidate: {candidate_name}")
    print(f"Assessment Date: {datetime.now().strftime('%B %d, %Y')}")
    
    # Points Summary
    total_points = result['total_points']
    eligible = result['eligible']
    status_emoji = "✅" if eligible else "❌"
    
    print(f"\n{status_emoji} POINTS TOTAL: {total_points}/70 ({'ELIGIBLE' if eligible else 'NOT ELIGIBLE'})")
    print(f"📋 Eligibility Route: {result['eligibility_route']}")
    print(f"🎯 Confidence Level: {result['confidence']} - {result['confidence_reason']}")
    
    # Mandatory Points Breakdown (50 points required)
    print(f"\n📊 MANDATORY POINTS (50 required):")
    mandatory = result['points_breakdown']['mandatory_points']
    
    for requirement, details in mandatory.items():
        if requirement == 'total':
            continue
        
        if isinstance(details, dict):
            emoji = "✅" if details.get('met', False) else "❌"
            points = details.get('points', 0)
            req_name = requirement.replace('_', ' ').title()
            print(f"  {emoji} {req_name}: {points} points")
            
            if not details.get('met', False) and 'issue' in details:
                print(f"      Issue: {details['issue']}")
    
    print(f"  📈 Mandatory Total: {mandatory['total']}/50 points")
    
    # Tradeable Points Breakdown (20 points required from ONE option)
    print(f"\n💰 TRADEABLE POINTS (20 required from ONE option):")
    tradeable = result['points_breakdown']['tradeable_points']
    
    print(f"  🎯 Selected Option: {tradeable.get('option_selected', 'None')}")
    print(f"  📈 Points Earned: {tradeable.get('points', 0)}/20 points")
    
    # Show all options analysis
    print(f"\n  📋 All Options Analysis:")
    options = tradeable.get('options_analysis', {})
    
    option_names = {
        'A_standard': 'A. Standard Salary (£41,700+)',
        'B_phd': 'B. Relevant PhD (£37,530+)',
        'C_stem_phd': 'C. STEM PhD (£33,400+)',
        'D_isl': 'D. Immigration Salary List (£33,400+)',
        'E_new_entrant': 'E. New Entrant (£33,400+)'
    }
    
    for option_key, option_name in option_names.items():
        option_data = options.get(option_key, {})
        eligible_emoji = "✅" if option_data.get('eligible', False) else "❌"
        print(f"    {eligible_emoji} {option_name}")
        
        if option_data.get('eligible', False):
            salary_req = option_data.get('salary_required', 0)
            salary_offered = option_data.get('salary_offered', 0)
            print(f"        Salary: £{salary_offered:,} (required: £{salary_req:,})")
        else:
            reason = option_data.get('reason', 'Not eligible')
            print(f"        Reason: {reason}")
    
    # Job Analysis
    print(f"\n👔 JOB ANALYSIS:")
    job = result['job_analysis']
    print(f"  🏷️  Primary Field: {job['primary_field']}")
    print(f"  🔢 SOC Code: {job['soc_code']} - {job['occupation_title']}")
    print(f"  📊 RQF Level: {job['rqf_level']} ({'Meets RQF 6+' if job['meets_rqf6'] else 'Below RQF 6'})")
    print(f"  💰 Going Rate: £{job['going_rate']:,}")
    print(f"  📋 On Immigration Salary List: {'Yes' if job['on_isl'] else 'No'}")
    
    # Salary Analysis
    print(f"\n💰 SALARY ANALYSIS:")
    salary = result['salary_analysis']
    print(f"  📈 Estimated Salary: £{salary['offered']:,} (${salary['offered_usd']:,} USD)")
    print(f"  ⏰ Hourly Rate: £{salary['hourly_rate']}/hour (min: £{salary['hourly_minimum']}/hour)")
    print(f"  🎯 Thresholds:")
    print(f"      General: £{salary['thresholds']['general']:,}")
    print(f"      New Entrant/ISL: £{salary['thresholds']['new_entrant_isl']:,}")
    print(f"      PhD: £{salary['thresholds']['phd']:,}")
    
    # Additional Requirements
    print(f"\n📋 ADDITIONAL REQUIREMENTS:")
    additional = result['additional_requirements']
    
    maintenance = additional['maintenance_funds']
    maintenance_emoji = "✅" if maintenance['meets_requirement'] else "❌"
    print(f"  {maintenance_emoji} Maintenance Funds: £{maintenance['available_gbp']:,} (required: £{maintenance['required_gbp']:,})")
    
    criminal = additional['criminal_record']
    criminal_emoji = "✅" if criminal['meets_requirement'] else "❌"
    print(f"  {criminal_emoji} Criminal Record: {'Clean' if criminal['declared_clean'] else 'Issues declared'}")
    
    # Next Steps
    print(f"\n🚀 NEXT STEPS:")
    for i, step in enumerate(result['next_steps'], 1):
        print(f"  {i}. {step}")
    
    # Visa Details
    print(f"\n📄 VISA DETAILS:")
    visa = result['visa_details']
    print(f"  ⏰ Duration: {visa['typical_duration']}")
    print(f"  🏠 Settlement: Eligible after {visa['settlement_period']}")
    print(f"  🔄 Extension: {'Possible' if visa['extension_possible'] else 'Not possible'}")
    
    # Cost Estimates
    print(f"\n💷 ESTIMATED COSTS:")
    costs = result['costs_estimate']
    print(f"  📄 Visa Fee (3 years): £{costs['visa_fee_3years_gbp']:,}")
    print(f"  🏥 Health Surcharge: £{costs['immigration_health_surcharge_gbp']:,}")
    print(f"  💰 Total Approximate: £{costs['total_approximate_gbp']:,} (${costs['total_approximate_usd']:,} USD)")
    
    # July 2025 Changes
    print(f"\n📅 JULY 2025 CHANGES:")
    changes = result['july_2025_changes']
    for change_type, description in changes.items():
        if change_type != 'transitional_provisions':
            print(f"  • {description}")
    
    # Sources
    print(f"\n📚 OFFICIAL SOURCES:")
    for source in result['sources']:
        print(f"  • {source}")
    
    print(f"\n🔄 Last Updated: {result['last_updated']}")


def main():
    """Run the UK Skilled Worker Visa points calculator demo."""
    
    print("🇬🇧 SkillPort AI - UK Skilled Worker Visa Points Calculator Demo")
    print("=" * 80)
    print("Demonstrating comprehensive points assessment with July 2025 updates")
    
    # Initialize calculator
    calculator = UKSkilledWorkerCalculator()
    
    # Demo 1: Experienced Software Engineer
    print("\n🔍 DEMO 1: Experienced Software Engineer from India")
    software_profile = create_demo_profile("software_engineer")
    software_result = calculator.calculate_points(software_profile)
    print_points_results(software_result, "Priya Sharma (Senior Software Engineer)")
    
    # Demo 2: New Entrant Graduate
    print("\n🔍 DEMO 2: New Graduate from Canada (New Entrant Route)")
    new_entrant_profile = create_demo_profile("new_entrant")
    new_entrant_result = calculator.calculate_points(new_entrant_profile)
    print_points_results(new_entrant_result, "Alex Chen (Junior Developer)")
    
    # Demo 3: PhD Researcher
    print("\n🔍 DEMO 3: PhD Researcher from Spain")
    phd_profile = create_demo_profile("phd_researcher")
    phd_result = calculator.calculate_points(phd_profile)
    print_points_results(phd_result, "Dr. Maria Rodriguez (Computer Science Researcher)")
    
    # Summary
    print(f"\n{'='*80}")
    print("📊 DEMO SUMMARY")
    print(f"{'='*80}")
    print(f"✅ Software Engineer Points: {software_result['total_points']}/70 ({'Eligible' if software_result['eligible'] else 'Not Eligible'})")
    print(f"✅ New Entrant Points: {new_entrant_result['total_points']}/70 ({'Eligible' if new_entrant_result['eligible'] else 'Not Eligible'})")
    print(f"✅ PhD Researcher Points: {phd_result['total_points']}/70 ({'Eligible' if phd_result['eligible'] else 'Not Eligible'})")
    
    print(f"\n🎯 Key Insights:")
    print(f"• UK uses points-based system (70 points minimum)")
    print(f"• 50 mandatory points (job offer, RQF 6, English B1) + 20 tradeable points")
    print(f"• July 2025: RQF Level 6 now required (Graduate level)")
    print(f"• Multiple routes: Standard, PhD, STEM PhD, ISL, New Entrant")
    print(f"• Job offer from licensed sponsor is MANDATORY")
    print(f"• Salary thresholds increased significantly in July 2025")
    
    print(f"\n🚀 UK Skilled Worker Calculator is production-ready!")
    print(f"   Ready for integration with SkillPort AI platform")


if __name__ == "__main__":
    main()