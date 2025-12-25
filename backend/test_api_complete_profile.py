#!/usr/bin/env python3
"""
Test the complete profile API endpoint with sample data.
"""

import requests
import json
from datetime import datetime

def test_complete_profile_api():
    """Test the /api/complete-profile endpoint."""
    
    # Sample resume data (from our integration tests)
    resume_data = {
        'contact': {
            'name': 'John Doe',
            'email': 'john.doe@email.com',
            'phone': '+1-555-123-4567',
            'location': 'New York, USA'
        },
        'experience': [
            {
                'title': 'Senior Software Engineer',
                'company': 'TechCorp USA',
                'start_date': '2020-01-01',
                'end_date': 'Present',
                'duration_months': 48
            },
            {
                'title': 'Software Developer',
                'company': 'StartupXYZ',
                'start_date': '2018-06-01',
                'end_date': '2019-12-31',
                'duration_months': 19
            }
        ],
        'skills': {
            'programming_languages': ['Python', 'JavaScript', 'Java', 'TypeScript'],
            'frameworks_libraries': ['React', 'Django', 'Spring Boot', 'Node.js'],
            'databases': ['PostgreSQL', 'MongoDB', 'Redis'],
            'cloud_platforms': ['AWS', 'Azure', 'GCP'],
            'devops_tools': ['Docker', 'Kubernetes', 'Jenkins', 'Git']
        },
        'education': [
            {
                'degree': 'Master of Science in Computer Science',
                'institution': 'MIT',
                'year': '2018'
            }
        ],
        'certifications': [
            'AWS Certified Solutions Architect',
            'Certified Kubernetes Administrator'
        ],
        'total_experience_years': 5.6,
        'primary_field': 'Software Engineering',
        'summary': {
            'education_level': 'Masters',
            'years_experience': 5.6,
            'total_skills': 20,
            'total_certifications': 2,
            'primary_field': 'Software Engineering'
        }
    }
    
    # Sample additional info
    additional_info = {
        'personal_info': {
            'age': 28,
            'current_citizenship': 'India',
            'current_residence_country': 'United States',
            'marital_status': 'Single'
        },
        'language_proficiency': {
            'english_test_type': 'IELTS',
            'english_overall_score': 7.5,
            'english_reading': 8.0,
            'english_writing': 7.0,
            'english_speaking': 7.5,
            'english_listening': 8.0
        },
        'financial_info': {
            'available_funds_usd': 25000,
            'proof_of_funds_available': True,
            'current_annual_income_usd': 85000
        },
        'legal_info': {
            'criminal_record': False,
            'visa_refusal_history': False,
            'medical_inadmissibility': False
        },
        'preferences': {
            'preferred_countries': ['Canada', 'Australia', 'Germany'],
            'max_processing_time_months': 12,
            'willing_to_learn_language': True
        }
    }
    
    # Prepare request
    request_data = {
        'resume_data': resume_data,
        'additional_info': additional_info
    }
    
    print("🧪 Testing Complete Profile API Endpoint")
    print("=" * 60)
    print(f"📤 Sending request to: http://localhost:8000/api/complete-profile")
    print(f"👤 Profile: {resume_data['contact']['name']}")
    print(f"💼 Field: {resume_data['summary']['primary_field']}")
    print(f"🎓 Education: {resume_data['summary']['education_level']}")
    print(f"⏰ Experience: {resume_data['summary']['years_experience']} years")
    print(f"🌍 Age: {additional_info['personal_info']['age']}")
    
    try:
        # Send request
        response = requests.post(
            'http://localhost:8000/api/complete-profile',
            json=request_data,
            headers={'Content-Type': 'application/json'}
        )
        
        print(f"\n📊 Response Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            
            print("✅ SUCCESS!")
            print(f"📈 Countries Analyzed: {result['total_countries']}")
            
            # Show summary
            summary = result['summary']
            print(f"\n📊 ELIGIBILITY SUMMARY:")
            print(f"   ✅ Eligible: {summary['eligible']}")
            print(f"   🟡 Likely: {summary['likely']}")
            print(f"   🟠 Possible: {summary['possible']}")
            print(f"   ❌ Not Eligible: {summary['not_eligible']}")
            
            # Show top matches
            print(f"\n🏆 TOP COUNTRY MATCHES:")
            for i, match in enumerate(result['matches'][:3], 1):
                print(f"   {i}. {match['country']}")
                print(f"      📈 Score: {match['match_score']}/100")
                print(f"      ✅ Status: {match['eligibility_status']}")
                print(f"      🎯 Confidence: {match['confidence']}")
                
                # Show points if available
                points_calc = match['points_calculation']
                if 'total_points' in points_calc:
                    total_points = points_calc['total_points']
                    min_required = points_calc.get('minimum_required', 0)
                    print(f"      🎯 Points: {total_points}/{min_required}")
            
            # Show calculators used
            print(f"\n🔢 CALCULATORS USED:")
            for calc, desc in result['calculators_used'].items():
                print(f"   • {calc}: {desc}")
            
            print(f"\n🎉 Complete Profile API Test: SUCCESS!")
            
        else:
            print(f"❌ FAILED!")
            print(f"Error: {response.text}")
            
    except Exception as e:
        print(f"❌ ERROR: {e}")


if __name__ == "__main__":
    test_complete_profile_api()