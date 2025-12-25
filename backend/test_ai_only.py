"""
Quick Test for AI Roadmap Generator Only
Tests just the AI generation without resume parsing
"""

import sys
import os
from pathlib import Path

# Add backend to path
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

from app.services.ai_roadmap_generator import AIRoadmapGenerator
import json


def main():
    print("\n" + "=" * 70)
    print(" 🤖 AI ROADMAP GENERATOR TEST (Google Gemini)")
    print("=" * 70 + "\n")

    # Initialize AI Generator
    print("📦 Initializing AI Generator...")
    try:
        ai_generator = AIRoadmapGenerator()
        print("✅ AI Generator initialized successfully with Google Gemini!\n")
    except ValueError as e:
        print(f"❌ Error: {e}")
        print("\n💡 Make sure to set GOOGLE_API_KEY in your .env file")
        return

    # Create a sample profile
    sample_profile = {
        "contact": {
            "name": "John Doe",
            "email": "john@example.com",
            "phone": "+1-234-567-8900",
            "location": "San Francisco, CA"
        },
        "summary": {
            "education_level": "Master's Degree",
            "estimated_experience_years": 5,
            "primary_field": "Software Engineering"
        },
        "skills": {
            "programming_languages": ["Python", "JavaScript", "Java"],
            "frameworks": ["React", "FastAPI", "Django"],
            "databases": ["PostgreSQL", "MongoDB"],
            "cloud": ["AWS", "Docker", "Kubernetes"]
        },
        "certifications": ["AWS Certified Solutions Architect", "Scrum Master"]
    }

    # Create sample match data
    sample_match = {
        "country": "Canada",
        "match_score": 85,
        "success_probability": 0.82,
        "estimated_points": 475,
        "points_breakdown": {
            "minimum_required": 67,
            "status": "Excellent"
        },
        "occupation_matches": [
            {
                "occupation": "Software Engineer",
                "demand": "High"
            }
        ],
        "strengths": [
            "High education level (Master's degree)",
            "Strong technical skills in high-demand areas",
            "Relevant certifications",
            "5+ years of experience"
        ],
        "weaknesses": [
            "No Canadian work experience",
            "May need French language skills for additional points"
        ],
        "likely_program": "Express Entry - Federal Skilled Worker",
        "estimated_timeline": "6-12 months",
        "estimated_cost": 2500
    }

    print("=" * 70)
    print(" GENERATING AI ROADMAP")
    print("=" * 70 + "\n")
    print(f"👤 Profile: {sample_profile['contact']['name']}")
    print(f"🎓 Education: {sample_profile['summary']['education_level']}")
    print(f"💼 Experience: {sample_profile['summary']['estimated_experience_years']} years")
    print(f"🌍 Target Country: {sample_match['country']}")
    print(f"📊 Match Score: {sample_match['match_score']}/100")
    print(f"\n⏳ Please wait 10-30 seconds...\n")

    try:
        roadmap = ai_generator.generate_roadmap(
            profile=sample_profile,
            country="Canada",
            match_data=sample_match
        )

        print("=" * 70)
        print(" ✅ AI ROADMAP GENERATED SUCCESSFULLY!")
        print("=" * 70 + "\n")

        # Display Executive Summary
        print("📋 EXECUTIVE SUMMARY:")
        print("─" * 70)
        print(roadmap.get('executive_summary', 'N/A'))
        print()

        # Display Critical Next Steps
        print("\n🎯 CRITICAL NEXT STEPS:")
        print("─" * 70)
        for i, step in enumerate(roadmap.get('critical_next_steps', [])[:3], 1):
            print(f"\n{i}. {step.get('step', 'N/A')}")
            print(f"   ⏰ Deadline: {step.get('deadline', 'N/A')}")
            print(f"   📌 Priority: {step.get('priority', 'N/A')}")
            print(f"   💡 Why: {step.get('why_important', 'N/A')}")

        # Display Pro Tips
        print("\n\n💡 PRO TIPS:")
        print("─" * 70)
        for i, tip in enumerate(roadmap.get('pro_tips', [])[:3], 1):
            print(f"{i}. {tip}")

        # Display Budget Breakdown
        print("\n\n💰 BUDGET BREAKDOWN:")
        print("─" * 70)
        budget = roadmap.get('budget_breakdown', {})
        if budget:
            print(f"Application Fees:        ${budget.get('application_fees', 0):,}")
            print(f"Language Tests:          ${budget.get('language_tests', 0):,}")
            print(f"Credential Assessment:   ${budget.get('credential_assessment', 0):,}")
            print(f"Medical Exam:            ${budget.get('medical_exam', 0):,}")
            print(f"Legal Consultation:      ${budget.get('legal_consultation', 0):,}")
            print(f"Contingency:             ${budget.get('contingency', 0):,}")
            print(f"\n{'─' * 70}")
            print(f"TOTAL ESTIMATED:         ${budget.get('total_estimated', 0):,} USD")

        # Display Month Plan Sample
        print("\n\n📅 MONTH-BY-MONTH PLAN (First 3 Months):")
        print("─" * 70)
        plan = roadmap.get('month_by_month_plan', {})
        for month_key in ['month_1', 'month_2', 'month_3']:
            if month_key in plan:
                month = plan[month_key]
                print(f"\n{month_key.replace('_', ' ').title()}: {month.get('title', 'N/A')}")
                print(f"Focus: {month.get('focus', 'N/A')}")
                print(f"Cost: ${month.get('estimated_cost', 0)}")
                tasks = month.get('tasks', [])
                if tasks:
                    print("Tasks:")
                    for task in tasks[:3]:
                        print(f"  • {task}")

        # Display Encouragement
        print("\n\n🎉 ENCOURAGEMENT:")
        print("─" * 70)
        print(roadmap.get('encouragement', 'Good luck!'))

        # Save to file
        output_dir = backend_dir / "test_output"
        output_dir.mkdir(exist_ok=True)
        output_file = output_dir / "ai_roadmap_test.json"

        with open(output_file, 'w') as f:
            json.dump(roadmap, f, indent=2)

        print("\n\n💾 RESULTS SAVED:")
        print("─" * 70)
        print(f"Full roadmap saved to: {output_file}")

        # Test quick advice
        print("\n\n" + "=" * 70)
        print(" TESTING QUICK ADVICE FEATURE")
        print("=" * 70 + "\n")

        advice = ai_generator.generate_quick_advice(sample_profile, "Canada")
        print("✅ Quick Advice Generated!\n")
        print(advice)

        print("\n\n" + "=" * 70)
        print(" 🎊 TEST COMPLETED SUCCESSFULLY!")
        print("=" * 70)
        print("\n✅ AI Roadmap Generator is working perfectly!")
        print("✅ Google Gemini API connection successful!")
        print("\n📂 Check the output file for full details:")
        print(f"   {output_file}\n")

    except Exception as e:
        print(f"\n❌ Error generating roadmap: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
