"""
Example: End-to-End Usage of SkillPort AI with Google Gemini

This example demonstrates the complete workflow:
1. Parse a resume
2. Match countries
3. Generate AI roadmap
4. Display results

Usage:
    python backend/example_usage.py path/to/resume.pdf
"""

import sys
import os
from pathlib import Path

# Add backend to path
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

from app.services.resume_parser import ResumeParser
from app.services.country_matcher import CountryMatcher
from app.services.ai_roadmap_generator import AIRoadmapGenerator
import json


def format_section(title: str):
    """Print formatted section."""
    print("\n" + "=" * 70)
    print(f" {title}")
    print("=" * 70)


def main(resume_path: str):
    """Run the complete workflow."""

    print("\n🚀 SkillPort AI - Complete Workflow Demo")
    print("Using Google Gemini for AI-powered roadmap generation\n")

    # Check file exists
    if not os.path.exists(resume_path):
        print(f"❌ Error: File not found: {resume_path}")
        sys.exit(1)

    # Detect file type
    file_ext = os.path.splitext(resume_path)[1].lower()
    if file_ext not in ['.pdf', '.docx', '.doc']:
        print(f"❌ Error: Unsupported file type: {file_ext}")
        print("Supported: .pdf, .docx, .doc")
        sys.exit(1)

    file_type = 'pdf' if file_ext == '.pdf' else 'docx'

    # Initialize services
    print("📦 Initializing services...")
    parser = ResumeParser()
    matcher = CountryMatcher()

    try:
        ai_generator = AIRoadmapGenerator()
        print("✅ AI Generator ready (Google Gemini)")
    except ValueError as e:
        print(f"⚠️  Warning: {e}")
        print("Continuing without AI roadmap generation...\n")
        ai_generator = None

    # ========================================================================
    # STEP 1: Parse Resume
    # ========================================================================
    format_section("STEP 1: PARSING RESUME")

    print(f"📄 File: {resume_path}")
    print(f"📋 Type: {file_type.upper()}\n")

    try:
        profile = parser.parse_resume(resume_path, file_type)
        print("✅ Resume parsed successfully!\n")

        # Display profile summary
        contact = profile.get('contact', {})
        summary = profile.get('summary', {})

        print("👤 Contact Information:")
        print(f"   Name: {contact.get('name', 'N/A')}")
        print(f"   Email: {contact.get('email', 'N/A')}")
        print(f"   Phone: {contact.get('phone', 'N/A')}")
        print(f"   Location: {contact.get('location', 'N/A')}")

        print("\n📊 Profile Summary:")
        print(f"   Education: {summary.get('education_level', 'N/A')}")
        print(f"   Experience: {summary.get('estimated_experience_years', 0)} years")
        print(f"   Field: {summary.get('primary_field', 'N/A')}")

        # Count skills
        skills = profile.get('skills', {})
        total_skills = sum(len(s) for s in skills.values())
        print(f"   Skills Found: {total_skills}")

        if skills:
            print("\n🎯 Top Skills by Category:")
            for category, skill_list in list(skills.items())[:3]:
                print(f"   • {category}: {', '.join(skill_list[:5])}")

    except Exception as e:
        print(f"❌ Error parsing resume: {e}")
        sys.exit(1)

    # ========================================================================
    # STEP 2: Match Countries
    # ========================================================================
    format_section("STEP 2: MATCHING COUNTRIES")

    print("🌍 Analyzing immigration opportunities...\n")

    try:
        matches = matcher.match_countries(profile)
        print(f"✅ Found {len(matches)} country matches!\n")

        # Display top 3
        print("🏆 Top 3 Country Matches:\n")
        for i, match in enumerate(matches[:3], 1):
            print(f"{i}. {match['country']}")
            print(f"   Match Score: {match['match_score']}/100")
            print(f"   Success Rate: {match['success_probability']*100:.0f}%")
            print(f"   Points: {match.get('estimated_points', 'N/A')}")
            print(f"   Program: {match.get('likely_program', 'N/A')}")
            print(f"   Timeline: {match.get('estimated_timeline', 'N/A')}")
            print(f"   Cost: ${match.get('estimated_cost', 0):,} USD")

            # Show strengths
            strengths = match.get('strengths', [])
            if strengths:
                print(f"   Strengths:")
                for strength in strengths[:2]:
                    print(f"      ✓ {strength}")
            print()

        # Select top match for roadmap
        top_match = matches[0]
        country = top_match['country']

    except Exception as e:
        print(f"❌ Error matching countries: {e}")
        sys.exit(1)

    # ========================================================================
    # STEP 3: Generate AI Roadmap
    # ========================================================================
    if ai_generator:
        format_section(f"STEP 3: GENERATING AI ROADMAP FOR {country}")

        print("🤖 Using Google Gemini 1.5 Flash...")
        print("⏳ Please wait 10-30 seconds...\n")

        try:
            roadmap = ai_generator.generate_roadmap(
                profile=profile,
                country=country,
                match_data=top_match
            )

            print("✅ AI Roadmap generated successfully!\n")

            # Display roadmap sections
            print("📋 EXECUTIVE SUMMARY:")
            print(f"   {roadmap.get('executive_summary', 'N/A')}\n")

            print("🎯 CRITICAL NEXT STEPS:")
            for i, step in enumerate(roadmap.get('critical_next_steps', [])[:3], 1):
                print(f"\n   {i}. {step.get('step', 'N/A')}")
                print(f"      Priority: {step.get('priority', 'N/A')}")
                print(f"      Deadline: {step.get('deadline', 'N/A')}")

            print("\n\n💡 TOP 3 PRO TIPS:")
            for i, tip in enumerate(roadmap.get('pro_tips', [])[:3], 1):
                print(f"   {i}. {tip}")

            print("\n\n💰 BUDGET BREAKDOWN:")
            budget = roadmap.get('budget_breakdown', {})
            if budget:
                items = [
                    ('Application Fees', budget.get('application_fees', 0)),
                    ('Language Tests', budget.get('language_tests', 0)),
                    ('Credential Assessment', budget.get('credential_assessment', 0)),
                    ('Medical Exam', budget.get('medical_exam', 0)),
                    ('Legal Consultation', budget.get('legal_consultation', 0)),
                ]
                for item, cost in items:
                    print(f"   • {item}: ${cost:,}")

                print(f"\n   {'─' * 50}")
                print(f"   TOTAL: ${budget.get('total_estimated', 0):,} USD")

            print("\n\n📅 FIRST 3 MONTHS PLAN:")
            plan = roadmap.get('month_by_month_plan', {})
            for month_key in ['month_1', 'month_2', 'month_3']:
                if month_key in plan:
                    month = plan[month_key]
                    print(f"\n   {month_key.replace('_', ' ').title()}: {month.get('title', 'N/A')}")
                    print(f"   Focus: {month.get('focus', 'N/A')}")
                    tasks = month.get('tasks', [])
                    if tasks:
                        print("   Tasks:")
                        for task in tasks[:3]:
                            print(f"      • {task}")

            # Save roadmap
            output_dir = backend_dir / "output"
            output_dir.mkdir(exist_ok=True)
            output_file = output_dir / f"roadmap_{country.lower().replace(' ', '_')}.json"

            with open(output_file, 'w') as f:
                json.dump(roadmap, f, indent=2)

            print(f"\n\n💾 Full roadmap saved to: {output_file}")

        except Exception as e:
            print(f"❌ Error generating roadmap: {e}")
            import traceback
            traceback.print_exc()

    # ========================================================================
    # Summary
    # ========================================================================
    format_section("SUMMARY")

    print(f"✅ Resume: Parsed successfully")
    print(f"✅ Countries: {len(matches)} matches found")
    print(f"✅ Top Match: {country} ({top_match['match_score']}/100)")

    if ai_generator:
        print(f"✅ AI Roadmap: Generated successfully")
        print(f"\n📂 Results saved in: {backend_dir / 'output'}")
    else:
        print(f"⚠️  AI Roadmap: Skipped (API key not configured)")
        print(f"\n💡 To enable AI features:")
        print(f"   1. Get free API key: https://ai.google.dev/")
        print(f"   2. Add to .env: GOOGLE_API_KEY=your_key")

    print("\n🎉 Workflow completed successfully!")
    print("\nNext steps:")
    print("1. Review the country matches above")
    print("2. Check the AI roadmap for detailed guidance")
    print("3. Start your immigration journey!")
    print("\n" + "=" * 70 + "\n")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("\n📋 Usage: python backend/example_usage.py <path_to_resume.pdf>")
        print("\nExample:")
        print("  python backend/example_usage.py resume.pdf")
        print("  python backend/example_usage.py ~/Documents/my_resume.pdf")
        print("\nSupported formats: PDF, DOCX, DOC\n")
        sys.exit(1)

    resume_path = sys.argv[1]
    main(resume_path)
