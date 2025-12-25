"""
Test script for AI Roadmap Generator API endpoints

This script tests the Gemini-powered roadmap generation functionality.
"""

import requests
import json
from test_country_matcher import create_sample_profile

BASE_URL = "http://localhost:8000"


def test_roadmap_generation():
    """Test the roadmap generation endpoint."""
    print("=" * 80)
    print("TESTING AI ROADMAP GENERATOR (GEMINI)")
    print("=" * 80)

    # Create sample profile
    print("\n1. Creating sample profile...")
    profile = create_sample_profile()
    print(f"   ✓ Profile: {profile['contact']['name']}")
    print(f"   ✓ Education: {profile['summary']['education_level']}")
    print(f"   ✓ Experience: {profile['summary']['years_experience']} years")

    # Get country match first
    print("\n2. Getting country matches...")
    analyze_response = requests.post(
        f"{BASE_URL}/api/analyze-profile",
        json={"profile": profile}
    )

    if analyze_response.status_code != 200:
        print(f"   ✗ Failed to get country matches: {analyze_response.text}")
        return

    matches = analyze_response.json()["matches"]
    top_match = matches[0]
    print(f"   ✓ Top match: {top_match['country']} ({top_match['match_score']}/100)")

    # Generate roadmap
    print("\n3. Generating AI roadmap...")
    roadmap_response = requests.post(
        f"{BASE_URL}/api/generate-roadmap",
        json={
            "profile": profile,
            "country_match": top_match,
            "detailed": True
        }
    )

    if roadmap_response.status_code == 503:
        print("   ⚠️  AI Roadmap Generator is disabled")
        print("   ⚠️  Set GEMINI_API_KEY environment variable to enable")
        return

    if roadmap_response.status_code != 200:
        print(f"   ✗ Failed to generate roadmap: {roadmap_response.text}")
        return

    roadmap_data = roadmap_response.json()

    if not roadmap_data.get("success"):
        print(f"   ✗ Roadmap generation failed: {roadmap_data.get('error')}")
        return

    print("   ✓ Roadmap generated successfully!")

    # Display roadmap
    print("\n" + "=" * 80)
    print(f"IMMIGRATION ROADMAP: {roadmap_data['country']}")
    print("=" * 80)

    roadmap = roadmap_data['roadmap']
    print(f"\nMatch Score: {roadmap['match_score']}/100")
    print(f"Success Probability: {roadmap['success_probability'] * 100:.0f}%")
    print(f"Timeline: {roadmap['estimated_timeline']}")
    print(f"Cost: ${roadmap['estimated_cost']:,} USD")

    print("\n" + "-" * 80)
    print("AI-GENERATED ROADMAP:")
    print("-" * 80)
    print(roadmap['full_text'])

    # Display sections if parsed
    if roadmap.get('sections'):
        print("\n" + "-" * 80)
        print("EXTRACTED SECTIONS:")
        print("-" * 80)
        for section_name, section_content in roadmap['sections'].items():
            print(f"\n{section_name.upper()}:")
            print(section_content[:200] + "..." if len(section_content) > 200 else section_content)


def test_roadmap_comparison():
    """Test the roadmap comparison endpoint."""
    print("\n\n" + "=" * 80)
    print("TESTING ROADMAP COMPARISON")
    print("=" * 80)

    # Create sample profile
    print("\n1. Creating sample profile...")
    profile = create_sample_profile()

    # Get all country matches
    print("\n2. Getting all country matches...")
    analyze_response = requests.post(
        f"{BASE_URL}/api/analyze-profile",
        json={"profile": profile}
    )

    if analyze_response.status_code != 200:
        print(f"   ✗ Failed to get country matches: {analyze_response.text}")
        return

    matches = analyze_response.json()["matches"]
    print(f"   ✓ Got {len(matches)} country matches")

    # Compare top 3
    print("\n3. Comparing top 3 countries...")
    comparison_response = requests.post(
        f"{BASE_URL}/api/compare-roadmaps",
        json={
            "profile": profile,
            "country_matches": matches[:3],
            "top_n": 3
        }
    )

    if comparison_response.status_code == 503:
        print("   ⚠️  AI Roadmap Generator is disabled")
        print("   ⚠️  Set GEMINI_API_KEY environment variable to enable")
        return

    if comparison_response.status_code != 200:
        print(f"   ✗ Failed to generate comparison: {comparison_response.text}")
        return

    comparison_data = comparison_response.json()

    if not comparison_data.get("success"):
        print(f"   ✗ Comparison generation failed: {comparison_data.get('error')}")
        return

    print("   ✓ Comparison generated successfully!")

    # Display comparison
    print("\n" + "=" * 80)
    print(f"COMPARING: {', '.join(comparison_data['countries_compared'])}")
    print("=" * 80)
    print(comparison_data['comparison'])


def test_quick_roadmap():
    """Test quick (non-detailed) roadmap generation."""
    print("\n\n" + "=" * 80)
    print("TESTING QUICK ROADMAP (SUMMARY)")
    print("=" * 80)

    # Create sample profile
    profile = create_sample_profile()

    # Get top match
    analyze_response = requests.post(
        f"{BASE_URL}/api/analyze-profile",
        json={"profile": profile}
    )

    if analyze_response.status_code != 200:
        print(f"   ✗ Failed to get country matches")
        return

    top_match = analyze_response.json()["matches"][0]

    # Generate quick roadmap
    print("\n1. Generating quick roadmap...")
    roadmap_response = requests.post(
        f"{BASE_URL}/api/generate-roadmap",
        json={
            "profile": profile,
            "country_match": top_match,
            "detailed": False  # Quick summary
        }
    )

    if roadmap_response.status_code == 503:
        print("   ⚠️  AI Roadmap Generator is disabled")
        return

    if roadmap_response.status_code != 200:
        print(f"   ✗ Failed to generate quick roadmap")
        return

    roadmap_data = roadmap_response.json()

    if roadmap_data.get("success"):
        print("   ✓ Quick roadmap generated!")
        print("\n" + "-" * 80)
        print(roadmap_data['roadmap']['full_text'])
    else:
        print(f"   ✗ Failed: {roadmap_data.get('error')}")


def check_roadmap_status():
    """Check if AI roadmap generator is enabled."""
    print("=" * 80)
    print("CHECKING AI ROADMAP GENERATOR STATUS")
    print("=" * 80)

    try:
        response = requests.get(f"{BASE_URL}/")
        if response.status_code == 200:
            data = response.json()
            print(f"\n✓ API is running")
            print(f"  Version: {data.get('version', 'Unknown')}")

            # Try to generate a simple roadmap to check if enabled
            sample_profile = create_sample_profile()
            sample_match = {
                "country": "Canada",
                "match_score": 75,
                "success_probability": 0.8,
                "estimated_timeline": "12-18 months",
                "estimated_cost": 2500,
                "likely_program": "Express Entry"
            }

            test_response = requests.post(
                f"{BASE_URL}/api/generate-roadmap",
                json={
                    "profile": sample_profile,
                    "country_match": sample_match,
                    "detailed": False
                }
            )

            if test_response.status_code == 503:
                print("\n⚠️  AI Roadmap Generator: DISABLED")
                print("    Reason: GEMINI_API_KEY not set")
                print("\nTo enable:")
                print("  1. Get API key from: https://makersuite.google.com/app/apikey")
                print("  2. Set environment variable: export GEMINI_API_KEY='your-key-here'")
                print("  3. Restart the server")
            elif test_response.status_code == 200:
                print("\n✓ AI Roadmap Generator: ENABLED")
                print("  Model: Gemini 1.5 Flash")
            else:
                print(f"\n⚠️  Unexpected response: {test_response.status_code}")
        else:
            print(f"✗ API not responding (status {response.status_code})")
    except requests.exceptions.ConnectionError:
        print("\n✗ Cannot connect to API")
        print("  Make sure the server is running on http://localhost:8000")


if __name__ == "__main__":
    # Check status first
    check_roadmap_status()

    print("\n" + "=" * 80)
    print("STARTING API TESTS")
    print("=" * 80)

    # Run tests
    try:
        test_roadmap_generation()
        test_roadmap_comparison()
        test_quick_roadmap()

        print("\n" + "=" * 80)
        print("ALL TESTS COMPLETED")
        print("=" * 80)
    except Exception as e:
        print(f"\n✗ Error during testing: {str(e)}")
        import traceback
        traceback.print_exc()
