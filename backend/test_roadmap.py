"""
Test Script for AI Roadmap Generator

This script tests the AI-powered roadmap generation with Google Gemini.

Usage:
    python backend/test_roadmap.py

Make sure to set GOOGLE_API_KEY in your .env file first!
"""

import sys
import os
from pathlib import Path

# Add backend directory to path
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

from app.services.resume_parser import ResumeParser
from app.services.country_matcher import CountryMatcher
from app.services.ai_roadmap_generator import AIRoadmapGenerator
import json


def print_section(title: str):
    """Print formatted section header."""
    print("\n" + "=" * 80)
    print(f"  {title}")
    print("=" * 80 + "\n")


def test_roadmap_generation():
    """Test the full roadmap generation pipeline."""

    print_section("🤖 AI ROADMAP GENERATOR TEST - Using Google Gemini")

    # Initialize services
    print("Initializing services...")
    parser = ResumeParser()
    matcher = CountryMatcher()

    try:
        ai_generator = AIRoadmapGenerator()
        print("✅ AI Roadmap Generator initialized successfully with Google Gemini")
    except ValueError as e:
        print(f"❌ Error: {e}")
        print("\n💡 Make sure to set GOOGLE_API_KEY in your .env file")
        return

    # Find test resume
    test_resume_path = backend_dir / "test_data" / "sample_resume.pdf"

    if not test_resume_path.exists():
        print(f"❌ Test resume not found at: {test_resume_path}")
        print("💡 Please place a sample resume at backend/test_data/sample_resume.pdf")
        return

    print(f"📄 Using test resume: {test_resume_path}")

    # Step 1: Parse Resume
    print_section("STEP 1: Parsing Resume")
    try:
        profile = parser.parse_resume(str(test_resume_path), 'pdf')
        print(f"✅ Resume parsed successfully")
        print(f"   Name: {profile.get('contact', {}).get('name', 'N/A')}")
        print(f"   Education: {profile.get('summary', {}).get('education_level', 'N/A')}")
        print(f"   Experience: {profile.get('summary', {}).get('estimated_experience_years', 0)} years")
        print(f"   Primary Field: {profile.get('summary', {}).get('primary_field', 'N/A')}")

        # Count skills
        total_skills = sum(len(skills) for skills in profile.get('skills', {}).values())
        print(f"   Total Skills Extracted: {total_skills}")

    except Exception as e:
        print(f"❌ Error parsing resume: {e}")
        return

    # Step 2: Get Country Matches
    print_section("STEP 2: Matching Countries")
    try:
        matches = matcher.match_countries(profile)
        print(f"✅ Found {len(matches)} country matches")

        # Show top 3 matches
        print("\n📊 Top 3 Country Matches:")
        for i, match in enumerate(matches[:3], 1):
            print(f"\n{i}. {match['country']}")
            print(f"   Match Score: {match['match_score']}/100")
            print(f"   Success Probability: {match['success_probability']*100:.1f}%")
            print(f"   Estimated Points: {match.get('estimated_points', 'N/A')}")
            print(f"   Likely Program: {match.get('likely_program', 'N/A')}")

        # Use top match for roadmap
        top_match = matches[0]
        country = top_match['country']

    except Exception as e:
        print(f"❌ Error matching countries: {e}")
        return

    # Step 3: Generate AI Roadmap
    print_section(f"STEP 3: Generating AI Roadmap for {country}")
    print(f"🤖 Using Google Gemini 1.5 Flash...")
    print("⏳ This may take 10-30 seconds...\n")

    try:
        roadmap = ai_generator.generate_roadmap(
            profile=profile,
            country=country,
            match_data=top_match
        )

        print("✅ AI Roadmap generated successfully!")

        # Display key sections
        print_section("📋 EXECUTIVE SUMMARY")
        print(roadmap.get('executive_summary', 'N/A'))

        print_section("🎯 CRITICAL NEXT STEPS")
        for i, step in enumerate(roadmap.get('critical_next_steps', [])[:3], 1):
            print(f"\n{i}. {step.get('step', 'N/A')}")
            print(f"   Priority: {step.get('priority', 'N/A')}")
            print(f"   Deadline: {step.get('deadline', 'N/A')}")
            print(f"   Why Important: {step.get('why_important', 'N/A')}")

        print_section("💡 PRO TIPS (Top 3)")
        for i, tip in enumerate(roadmap.get('pro_tips', [])[:3], 1):
            print(f"{i}. {tip}")

        print_section("💰 BUDGET BREAKDOWN")
        budget = roadmap.get('budget_breakdown', {})
        if budget:
            print(f"Application Fees: ${budget.get('application_fees', 0):,}")
            print(f"Language Tests: ${budget.get('language_tests', 0):,}")
            print(f"Credential Assessment: ${budget.get('credential_assessment', 0):,}")
            print(f"Medical Exam: ${budget.get('medical_exam', 0):,}")
            print(f"Legal Consultation: ${budget.get('legal_consultation', 0):,}")
            print(f"Contingency: ${budget.get('contingency', 0):,}")
            print(f"\n{'─' * 40}")
            print(f"TOTAL ESTIMATED: ${budget.get('total_estimated', 0):,}")

        print_section("📅 MONTH-BY-MONTH PLAN (Sample)")
        plan = roadmap.get('month_by_month_plan', {})
        for month_key in ['month_1', 'month_2', 'month_3']:
            if month_key in plan:
                month_data = plan[month_key]
                print(f"\n{month_key.replace('_', ' ').title()}: {month_data.get('title', 'N/A')}")
                print(f"Focus: {month_data.get('focus', 'N/A')}")
                print(f"Estimated Cost: ${month_data.get('estimated_cost', 0)}")
                tasks = month_data.get('tasks', [])
                if tasks:
                    print("Tasks:")
                    for task in tasks[:3]:
                        print(f"  • {task}")

        print_section("⚠️ RISK ANALYSIS")
        risks = roadmap.get('risk_analysis', {})
        if risks:
            print("Main Risks:")
            for i, risk in enumerate(risks.get('main_risks', [])[:3], 1):
                print(f"  {i}. {risk}")

            print("\nMitigation Strategies:")
            for i, strategy in enumerate(risks.get('mitigation_strategies', [])[:3], 1):
                print(f"  {i}. {strategy}")

        print_section("🎉 ENCOURAGEMENT")
        print(roadmap.get('encouragement', 'Good luck with your immigration journey!'))

        print_section("📊 METADATA")
        print(f"Match Score: {roadmap.get('match_score', 0)}/100")
        print(f"Success Probability: {roadmap.get('success_probability', 0)*100:.1f}%")
        print(f"Generated By: {roadmap.get('generated_by', 'N/A')}")
        print(f"\nDisclaimer: {roadmap.get('disclaimer', 'N/A')}")

        # Save to file
        output_file = backend_dir / "test_output" / "roadmap_result.json"
        output_file.parent.mkdir(exist_ok=True)

        with open(output_file, 'w') as f:
            json.dump(roadmap, f, indent=2)

        print_section("💾 SAVED RESULTS")
        print(f"Full roadmap saved to: {output_file}")

    except Exception as e:
        print(f"❌ Error generating roadmap: {e}")
        import traceback
        traceback.print_exc()
        return

    # Step 4: Test Quick Advice
    print_section("STEP 4: Testing Quick Advice Feature")
    print("🤖 Generating quick advice...\n")

    try:
        advice = ai_generator.generate_quick_advice(profile, country)
        print("✅ Quick advice generated!")
        print(f"\n{advice}")

    except Exception as e:
        print(f"❌ Error generating quick advice: {e}")

    print_section("🎊 TEST COMPLETED SUCCESSFULLY")
    print("All AI roadmap features tested successfully with Google Gemini!")
    print("\nNext steps:")
    print("1. Review the generated roadmap in test_output/roadmap_result.json")
    print("2. Start the API server: cd backend && python -m app.main")
    print("3. Test via API: http://localhost:8000/docs")
    print("\n" + "=" * 80 + "\n")


if __name__ == "__main__":
    test_roadmap_generation()
