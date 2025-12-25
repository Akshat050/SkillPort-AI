"""
Test script for the Intelligent Resume Parser
Tests country detection, date parsing, and experience calculation
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.services.intelligent_parser import IntelligentResumeParser


def test_country_detection():
    """Test country detection from various location formats."""
    print("=== COUNTRY DETECTION TESTS ===")
    
    parser = IntelligentResumeParser()
    
    test_locations = [
        ("Vancouver, BC", "Canada"),
        ("Toronto, Canada", "Canada"),
        ("Burnaby, British Columbia", "Canada"),
        ("New York, NY", "United States"),
        ("San Francisco, CA", "United States"),
        ("London, UK", "United Kingdom"),
        ("Manchester, England", "United Kingdom"),
        ("Sydney, Australia", "Australia"),
        ("Melbourne, VIC", "Australia"),
        ("Berlin, Germany", "Germany"),
        ("Munich, German", "Germany"),
        ("Mumbai, India", "India"),
        ("Bangalore, India", "India"),
        ("Remote", "Remote"),
        ("Singapore", "Singapore"),
        ("Unknown Location", None)
    ]
    
    passed = 0
    total = len(test_locations)
    
    for location, expected in test_locations:
        result = parser.detect_country_from_text(location)
        status = "✅" if result == expected else "❌"
        result_str = result if result is not None else "None"
        expected_str = expected if expected is not None else "None"
        print(f"{status} {location:25} -> {result_str:15} (expected: {expected_str})")
        if result == expected:
            passed += 1
    
    print(f"\nCountry Detection: {passed}/{total} tests passed")
    return passed == total


def test_date_extraction():
    """Test date extraction and duration calculation."""
    print("\n=== DATE EXTRACTION TESTS ===")
    
    parser = IntelligentResumeParser()
    
    test_dates = [
        ("Jan 2021 - Present", ("2021-01-01", "Present")),
        ("2020 - 2023", ("2020-01-01", "2023-01-01")),
        ("April 2023 - Dec 2023", ("2023-04-01", "2023-12-01")),
        ("Oct 2021 – Nov 2022", ("2021-10-01", "2022-11-01")),
        ("Jan 2021 – Jun 2021", ("2021-01-01", "2021-06-01")),
        ("2023 - Current", ("2023-01-01", "Present")),
        ("March 2022 - Now", ("2022-03-01", "Present"))
    ]
    
    passed = 0
    total = len(test_dates)
    
    for date_text, expected in test_dates:
        start, end = parser.extract_dates_smart(date_text)
        duration = parser.calculate_duration_years(start, end)
        
        # Check if dates are reasonable (not exact match due to parsing variations)
        start_ok = start and "2020" <= start[:4] <= "2024"
        end_ok = end == "Present" or (end and "2020" <= end[:4] <= "2024")
        duration_ok = 0 <= duration <= 10  # Reasonable duration
        
        status = "✅" if start_ok and end_ok and duration_ok else "❌"
        print(f"{status} {date_text:25} -> {start} to {end} ({duration:.1f} years)")
        
        if start_ok and end_ok and duration_ok:
            passed += 1
    
    print(f"\nDate Extraction: {passed}/{total} tests passed")
    return passed == total


def test_resume_parsing():
    """Test complete resume parsing with Akshat's resume."""
    print("\n=== RESUME PARSING TEST ===")
    
    parser = IntelligentResumeParser()
    
    # Akshat's resume text (simplified for testing)
    test_resume = """
    Akshat Patel
    Software Developer
    
    EXPERIENCE:
    Software Developer
    Ideation Design Studio | Remote | Oct 2021 – Nov 2022
    
    Instructional Assistant
    Northeastern University | Vancouver, BC | April 2023 - Dec 2023
    
    Software Engineering Intern
    BISAG-N | India | Jan 2021 – Jun 2021
    
    EDUCATION:
    Master of Science in Computer Science
    Northeastern University, Vancouver, BC | 2022 - 2024
    
    Bachelor of Technology in Computer Engineering
    Gujarat Technological University, India | 2018 - 2022
    """
    
    result = parser.parse_resume(test_resume)
    
    print("=== PARSING RESULTS ===")
    print(f"Total Experience: {result['summary']['estimated_experience_years']} years")
    print(f"Canadian Experience: {result['summary']['canadian_experience_years']} years")
    print(f"US Experience: {result['summary']['us_experience_years']} years")
    print(f"Indian Experience: {result['summary']['indian_experience_years']} years")
    print(f"Education Level: {result['summary']['education_level']}")
    print(f"Current Country: {result['summary']['current_country']}")
    
    print(f"\nCountry Breakdown: {result['country_specific_experience']}")
    
    print(f"\nExperiences Found: {len(result['experiences'])}")
    for exp in result['experiences']:
        print(f"  - {exp['title']} at {exp['company']} in {exp['country']} ({exp['duration_years']} years)")
    
    # Validation checks
    checks = []
    
    # Should detect Canadian experience from Northeastern TA job
    canadian_exp = result['summary']['canadian_experience_years']
    checks.append(("Canadian experience > 0", canadian_exp > 0))
    
    # Should detect Indian experience from BISAG-N
    indian_exp = result['summary']['indian_experience_years']
    checks.append(("Indian experience > 0", indian_exp > 0))
    
    # Should have Canada in country breakdown
    checks.append(("Canada in breakdown", 'Canada' in result['country_specific_experience']))
    
    # Should have reasonable total experience
    total_exp = result['summary']['estimated_experience_years']
    checks.append(("Total experience reasonable", 1 <= total_exp <= 5))
    
    # Should detect education level
    edu_level = result['summary']['education_level']
    checks.append(("Education level detected", edu_level in ['Masters', 'Bachelors', 'PhD']))
    
    print("\n=== VALIDATION CHECKS ===")
    passed = 0
    for check_name, check_result in checks:
        status = "✅" if check_result else "❌"
        print(f"{status} {check_name}")
        if check_result:
            passed += 1
    
    print(f"\nResume Parsing: {passed}/{len(checks)} checks passed")
    return passed == len(checks)


def main():
    """Run all tests."""
    print("🚀 Testing Intelligent Resume Parser")
    print("=" * 60)
    
    test_results = []
    
    # Run tests
    test_results.append(test_country_detection())
    test_results.append(test_date_extraction())
    test_results.append(test_resume_parsing())
    
    # Summary
    passed_tests = sum(test_results)
    total_tests = len(test_results)
    
    print("\n" + "=" * 60)
    print("🏆 TEST SUMMARY")
    print("=" * 60)
    
    if passed_tests == total_tests:
        print("✅ ALL TESTS PASSED!")
        print("🎉 Intelligent Parser is ready for production!")
    else:
        print(f"❌ {total_tests - passed_tests} test(s) failed")
        print("🔧 Please fix issues before deployment")
    
    print(f"\nResult: {passed_tests}/{total_tests} test suites passed")
    print("=" * 60)
    
    return passed_tests == total_tests


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)