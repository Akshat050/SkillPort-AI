"""
Test script for SkillPort AI FastAPI endpoints

This script tests all API endpoints with sample data.
"""

import requests
import json
from pathlib import Path

# API base URL
BASE_URL = "http://localhost:8000"


def print_section(title):
    """Print a formatted section header."""
    print("\n" + "=" * 80)
    print(f"  {title}")
    print("=" * 80)


def test_root():
    """Test root endpoint."""
    print_section("TEST 1: Root Endpoint")

    response = requests.get(f"{BASE_URL}/")
    data = response.json()

    print(f"Status Code: {response.status_code}")
    print(f"Message: {data['message']}")
    print(f"Tagline: {data['tagline']}")
    print(f"Version: {data['version']}")
    print(f"Hackathon: {data['hackathon']}")
    print("\nAvailable Endpoints:")
    for key, value in data['endpoints'].items():
        print(f"  • {key}: {value}")


def test_stats():
    """Test stats endpoint."""
    print_section("TEST 2: Platform Statistics")

    response = requests.get(f"{BASE_URL}/api/stats")
    data = response.json()

    print(f"Status Code: {response.status_code}")
    print("\n📊 Platform Stats:")
    stats = data['stats']
    print(f"  • Countries: {stats['total_countries']}")
    print(f"  • Global Occupations: {stats['total_occupations_global']}")
    print(f"  • Skills Tracked: {stats['total_skills_tracked']}")
    print(f"  • Skill Categories: {stats['skill_categories']}")

    print("\n💼 Occupations by Country:")
    for country, count in stats['occupations_by_country'].items():
        print(f"  • {country}: {count} occupations")

    print("\n🎯 Capabilities:")
    for cap in data['capabilities']:
        print(f"  • {cap}")


def test_countries():
    """Test countries endpoint."""
    print_section("TEST 3: Countries List")

    response = requests.get(f"{BASE_URL}/api/countries")
    data = response.json()

    print(f"Status Code: {response.status_code}")
    print(f"Total Countries: {data['total_countries']}\n")

    for country in data['countries']:
        print(f"🌍 {country['name']}")
        print(f"   Processing Time: {country['processing_time_months']} months")
        print(f"   Success Rate: {country['success_rate'] * 100}%")
        print(f"   Cost: ${country['cost_usd']:,}")
        print(f"   Settlement Funds: ${country['settlement_funds_usd']:,}")
        print(f"   Programs: {', '.join(country['programs'])}")
        print()


def test_country_details():
    """Test specific country endpoint."""
    print_section("TEST 4: Country Details (Canada)")

    response = requests.get(f"{BASE_URL}/api/countries/Canada")
    data = response.json()

    print(f"Status Code: {response.status_code}")
    print(f"Country: {data['country']}\n")

    country_data = data['data']
    print(f"Processing Time: {country_data['avg_processing_time_months']} months")
    print(f"Success Rate: {country_data['success_rate'] * 100}%")
    print(f"Pathway to Citizenship: {country_data['pathway_to_citizenship']}")

    print("\n🏛️  Programs:")
    for program in country_data['programs'].keys():
        print(f"  • {program}")

    print("\n✅ Top 3 Advantages:")
    for adv in country_data['advantages'][:3]:
        print(f"  • {adv}")


def test_occupations():
    """Test occupations endpoint."""
    print_section("TEST 5: Occupations List")

    response = requests.get(f"{BASE_URL}/api/occupations")
    data = response.json()

    print(f"Status Code: {response.status_code}")
    print(f"Total Occupations: {data['total_occupations']}\n")

    print("First 5 Occupations:")
    for i, occ in enumerate(data['occupations'][:5], 1):
        print(f"\n{i}. {occ['title']}")
        print(f"   Salary: ${occ['global_avg_salary_usd']:,} USD (global avg)")
        print(f"   Growth Rate: {occ['growth_rate']}")
        print(f"   Shortage Level: {occ['shortage_level']}")
        print(f"   High Demand In: {', '.join(occ['countries_in_demand'][:3])}")


def test_occupation_search():
    """Test occupation search."""
    print_section("TEST 6: Occupation Search (Engineer)")

    response = requests.get(f"{BASE_URL}/api/occupations?search=engineer")
    data = response.json()

    print(f"Status Code: {response.status_code}")
    print(f"Results Found: {data['total_occupations']}\n")

    print("Engineering Occupations:")
    for occ in data['occupations']:
        print(f"  • {occ['title']}: {occ['shortage_level']} ({occ['growth_rate']} growth)")


def test_skills():
    """Test skills endpoint."""
    print_section("TEST 7: Skills Database")

    response = requests.get(f"{BASE_URL}/api/skills")
    data = response.json()

    print(f"Status Code: {response.status_code}")
    print(f"Total Categories: {data['total_categories']}")
    print(f"Total Skills: {data['total_skills']}\n")

    print("Skills by Category:")
    for category, info in data['categories'].items():
        print(f"\n📦 {category.replace('_', ' ').title()}: {info['count']} skills")
        print(f"   Sample: {', '.join(info['sample_skills'])}")


def test_analyze_profile():
    """Test profile analysis endpoint."""
    print_section("TEST 8: Profile Analysis")

    # Sample profile
    profile = {
        'contact': {
            'name': 'John Developer',
            'email': 'john@email.com'
        },
        'education': [
            {'degree': 'Master of Science in Computer Science', 'year': '2020'}
        ],
        'experience': [
            {'title': 'Senior Software Engineer', 'duration': '5 years'}
        ],
        'skills': {
            'programming_languages': ['Python', 'JavaScript', 'Java'],
            'frameworks_libraries': ['React', 'Django', 'FastAPI'],
            'databases': ['PostgreSQL', 'MongoDB'],
            'cloud_platforms': ['AWS', 'Azure'],
            'devops_tools': ['Docker', 'Kubernetes'],
            'soft_skills': ['Leadership', 'Agile'],
            'certifications_found': ['AWS Certified'],
            'specializations': []
        },
        'certifications': ['AWS Certified Solutions Architect'],
        'summary': {
            'total_skills': 13,
            'years_experience': 5,
            'education_level': 'Masters',
            'total_certifications': 1
        },
        'profile_strength': {
            'score': 75,
            'percentage': 75.0
        }
    }

    response = requests.post(
        f"{BASE_URL}/api/analyze-profile",
        json={"profile": profile}
    )
    data = response.json()

    print(f"Status Code: {response.status_code}")
    print(f"Success: {data['success']}")
    print(f"Countries Analyzed: {data['total_countries_analyzed']}\n")

    print("🏆 TOP 3 MATCHES:")
    for match in data['matches'][:3]:
        print(f"\nRank #{match['rank']}: {match['country']}")
        print(f"  Match Score: {match['match_score']}/100")
        print(f"  Success Probability: {match['success_probability'] * 100:.0f}%")
        print(f"  Occupation: {match['occupation_matches'][0]['title']}")
        print(f"  Points: {match['estimated_points']} ({match['points_status']})")
        print(f"  Timeline: {match['estimated_timeline']}")
        print(f"  Cost: ${match['estimated_cost']:,}")

        print(f"\n  ✅ Strengths:")
        for strength in match['strengths'][:2]:
            print(f"     • {strength}")

        print(f"\n  �� Next Steps:")
        for i, step in enumerate(match['next_steps'][:2], 1):
            print(f"     {i}. {step}")


def test_health():
    """Test health check endpoint."""
    print_section("TEST 9: Health Check")

    response = requests.get(f"{BASE_URL}/health")
    data = response.json()

    print(f"Status Code: {response.status_code}")
    print(f"Status: {data['status']}\n")

    print("Services:")
    for service, status in data['services'].items():
        print(f"  • {service}: {status}")


def run_all_tests():
    """Run all API tests."""
    print("\n" + "🚀" * 40)
    print("SKILLPORT AI - API TEST SUITE")
    print("🚀" * 40)

    try:
        test_root()
        test_stats()
        test_countries()
        test_country_details()
        test_occupations()
        test_occupation_search()
        test_skills()
        test_analyze_profile()
        test_health()

        print("\n" + "=" * 80)
        print("✅ ALL TESTS PASSED!")
        print("=" * 80 + "\n")

    except requests.exceptions.ConnectionError:
        print("\n❌ ERROR: Could not connect to API server")
        print("Make sure the server is running:")
        print("  cd backend")
        print("  uvicorn app.main:app --reload\n")

    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}\n")


if __name__ == "__main__":
    run_all_tests()
