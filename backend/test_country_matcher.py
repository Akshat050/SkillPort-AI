"""
Test script for Country Matching Engine

This script demonstrates the AI-powered country matching functionality.
"""

from app.services.country_matcher import CountryMatcher
from app.services.resume_parser import ResumeParser
import json


def create_sample_profile():
    """Create a sample user profile for testing."""
    return {
        'contact': {
            'name': 'Jane Developer',
            'email': 'jane.dev@email.com',
            'phone': '+1-555-0123',
            'linkedin': 'linkedin.com/in/janedev'
        },
        'education': [
            {
                'degree': 'Master of Science in Computer Science',
                'institution': 'Stanford University',
                'year': '2018'
            },
            {
                'degree': 'Bachelor of Science in Software Engineering',
                'institution': 'MIT',
                'year': '2016'
            }
        ],
        'experience': [
            {
                'title': 'Senior Software Engineer',
                'company': 'Tech Corp',
                'duration': '2020 - Present'
            },
            {
                'title': 'Software Developer',
                'company': 'StartupXYZ',
                'duration': '2018 - 2020'
            }
        ],
        'skills': {
            'programming_languages': ['Python', 'JavaScript', 'TypeScript', 'Java', 'Go'],
            'frameworks_libraries': ['React', 'Node.js', 'Django', 'FastAPI', 'TensorFlow'],
            'databases': ['PostgreSQL', 'MongoDB', 'Redis'],
            'cloud_platforms': ['AWS', 'Google Cloud', 'Azure'],
            'devops_tools': ['Docker', 'Kubernetes', 'Jenkins', 'Terraform', 'Git'],
            'soft_skills': ['Leadership', 'Agile', 'Scrum', 'Communication'],
            'certifications_found': ['AWS Certified Solutions Architect'],
            'specializations': ['Machine Learning', 'Microservices']
        },
        'certifications': [
            'AWS Certified Solutions Architect - Associate (2022)',
            'Certified Scrum Master (2021)'
        ],
        'summary': {
            'total_skills': 26,
            'years_experience': 7,
            'education_level': 'Masters',
            'total_certifications': 2,
            'has_contact_info': True
        },
        'profile_strength': {
            'score': 85,
            'percentage': 85.0,
            'breakdown': {
                'education': 15,
                'experience': 20,
                'skills': 30,
                'certifications': 10,
                'contact': 10
            }
        }
    }


def test_country_matching():
    """Test the country matching functionality."""
    print("=" * 80)
    print("SKILLPORT AI - COUNTRY MATCHING ENGINE TEST")
    print("=" * 80)

    # Create sample profile
    print("\n1. Creating sample profile...")
    profile = create_sample_profile()
    print(f"   ✓ Profile created: {profile['contact']['name']}")
    print(f"   ✓ Education: {profile['summary']['education_level']}")
    print(f"   ✓ Experience: {profile['summary']['years_experience']} years")
    print(f"   ✓ Skills: {profile['summary']['total_skills']}")
    print(f"   ✓ Profile Strength: {profile['profile_strength']['score']}/100")

    # Initialize matcher
    print("\n2. Initializing Country Matcher...")
    matcher = CountryMatcher()
    print("   ✓ Country Matcher initialized")

    # Match without preferences
    print("\n3. Matching to countries (no preferences)...")
    matches = matcher.match_countries(profile)
    print(f"   ✓ Found {len(matches)} country matches")

    # Display top 3 matches
    print("\n" + "=" * 80)
    print("TOP 3 COUNTRY MATCHES")
    print("=" * 80)

    for match in matches[:3]:
        print(f"\n{'─' * 80}")
        print(f"RANK #{match['rank']}: {match['country'].upper()}")
        print(f"{'─' * 80}")
        print(f"Match Score: {match['match_score']}/100")
        print(f"Success Probability: {match['success_probability'] * 100:.0f}%")

        print(f"\n📋 PRIMARY PROGRAM:")
        print(f"   {match['likely_program']}")

        print(f"\n💼 BEST OCCUPATION MATCH:")
        for occ in match['occupation_matches']:
            print(f"   Title: {occ['title']}")
            print(f"   Demand: {occ['demand'].upper()}")
            print(f"   Salary: {occ['salary']}")
            print(f"   Outlook: {occ['outlook']}")

        print(f"\n🎯 IMMIGRATION POINTS:")
        print(f"   Estimated Points: {match['estimated_points']}")
        print(f"   Status: {match['points_status']}")
        print(f"   Breakdown:")
        for category, points in match['points_breakdown'].items():
            if points > 0:
                print(f"     • {category.title()}: {points} points")

        print(f"\n⏱️  TIMELINE & COST:")
        print(f"   Processing Time: {match['estimated_timeline']}")
        print(f"   Estimated Cost: ${match['estimated_cost']:,} USD")

        print(f"\n✅ STRENGTHS:")
        for strength in match['strengths']:
            print(f"   • {strength}")

        print(f"\n⚠️  WEAKNESSES:")
        for weakness in match['weaknesses'][:2]:
            print(f"   • {weakness}")

        print(f"\n📝 NEXT STEPS:")
        for i, step in enumerate(match['next_steps'][:3], 1):
            print(f"   {i}. {step}")


def test_with_preferences():
    """Test matching with user preferences."""
    print("\n\n" + "=" * 80)
    print("TESTING WITH USER PREFERENCES")
    print("=" * 80)

    profile = create_sample_profile()

    # Define preferences
    preferences = {
        'preferred_countries': ['Canada', 'Germany'],
        'max_processing_time': 6,
        'max_cost': 3000
    }

    print(f"\nUser Preferences:")
    print(f"  Preferred Countries: {', '.join(preferences['preferred_countries'])}")
    print(f"  Max Processing Time: {preferences['max_processing_time']} months")
    print(f"  Max Cost: ${preferences['max_cost']:,}")

    matcher = CountryMatcher()
    matches = matcher.match_countries(profile, preferences)

    print(f"\n✓ Filtered to {len(matches)} countries based on preferences")
    print(f"\nFiltered Results:")
    for i, match in enumerate(matches, 1):
        print(f"  {i}. {match['country']}: {match['match_score']}/100 "
              f"(${match['estimated_cost']:,}, {match['estimated_timeline']})")


def test_different_profiles():
    """Test with different profile types."""
    print("\n\n" + "=" * 80)
    print("TESTING WITH DIFFERENT PROFILE TYPES")
    print("=" * 80)

    # Profile 1: Junior Developer
    print("\n1. JUNIOR DEVELOPER PROFILE")
    print("   " + "─" * 76)
    junior_profile = {
        'contact': {'name': 'Alex Junior', 'email': 'alex@email.com'},
        'education': [{'degree': 'Bachelor of Science in CS', 'year': '2023'}],
        'experience': [{'title': 'Junior Developer', 'company': 'Startup', 'duration': '1 year'}],
        'skills': {
            'programming_languages': ['Python', 'JavaScript'],
            'frameworks_libraries': ['React', 'Node.js'],
            'databases': ['MySQL'],
            'cloud_platforms': [],
            'devops_tools': ['Git'],
            'soft_skills': [],
            'certifications_found': [],
            'specializations': []
        },
        'certifications': [],
        'summary': {
            'total_skills': 5,
            'years_experience': 1,
            'education_level': 'Bachelors',
            'total_certifications': 0
        },
        'profile_strength': {'score': 45, 'percentage': 45.0}
    }

    matcher = CountryMatcher()
    matches = matcher.match_countries(junior_profile)
    print(f"   Top Match: {matches[0]['country']} ({matches[0]['match_score']}/100)")
    print(f"   Points Status: {matches[0]['points_status']}")
    print(f"   Key Suggestion: {matches[0]['improvement_suggestions'][0]}")

    # Profile 2: Senior Engineer with PhD
    print("\n2. SENIOR ENGINEER PROFILE (PhD)")
    print("   " + "─" * 76)
    senior_profile = {
        'contact': {'name': 'Dr. Sarah Senior', 'email': 'sarah@email.com'},
        'education': [{'degree': 'PhD in Computer Science', 'year': '2015'}],
        'experience': [{'title': 'Principal Engineer', 'duration': '12 years'}],
        'skills': {
            'programming_languages': ['Python', 'Java', 'C++', 'Go', 'Rust'],
            'frameworks_libraries': ['TensorFlow', 'PyTorch', 'React', 'Django'],
            'databases': ['PostgreSQL', 'MongoDB', 'Redis'],
            'cloud_platforms': ['AWS', 'Azure', 'GCP'],
            'devops_tools': ['Kubernetes', 'Docker', 'Terraform'],
            'soft_skills': ['Leadership', 'Architecture'],
            'certifications_found': ['AWS Solutions Architect', 'Google Cloud Architect'],
            'specializations': ['AI', 'Machine Learning']
        },
        'certifications': ['AWS Certified', 'GCP Certified', 'PMP'],
        'summary': {
            'total_skills': 22,
            'years_experience': 12,
            'education_level': 'PhD',
            'total_certifications': 3
        },
        'profile_strength': {'score': 95, 'percentage': 95.0}
    }

    matches = matcher.match_countries(senior_profile)
    print(f"   Top Match: {matches[0]['country']} ({matches[0]['match_score']}/100)")
    print(f"   Points: {matches[0]['estimated_points']} ({matches[0]['points_status']})")
    print(f"   Success Probability: {matches[0]['success_probability'] * 100:.0f}%")


if __name__ == "__main__":
    # Run tests
    test_country_matching()
    test_with_preferences()
    test_different_profiles()

    print("\n" + "=" * 80)
    print("All tests completed successfully!")
    print("=" * 80)
