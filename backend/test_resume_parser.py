"""
Test script for Resume Parser

This script demonstrates the functionality of the ResumeParser class.
"""

from app.services.resume_parser import ResumeParser
import json


def test_text_parsing():
    """Test the resume parser with sample text."""

    # Sample resume text
    sample_resume = """
    JOHN SMITH
    Email: john.smith@email.com
    Phone: +1-555-123-4567
    LinkedIn: linkedin.com/in/johnsmith

    PROFESSIONAL SUMMARY
    Senior Software Engineer with 8+ years of experience in full-stack development,
    specializing in Python, React, and cloud technologies. Proven track record of
    leading teams and delivering scalable solutions.

    WORK EXPERIENCE

    Senior Software Engineer
    Tech Corp Inc.
    Jan 2020 - Present
    - Led development of microservices architecture using Python, FastAPI, and Docker
    - Managed team of 5 developers using Agile methodologies
    - Implemented CI/CD pipelines with Jenkins and GitHub Actions
    - Deployed applications on AWS (EC2, S3, Lambda, RDS)

    Software Engineer
    StartupXYZ
    Jun 2016 - Dec 2019
    - Developed React-based web applications with Node.js backend
    - Worked with MongoDB, PostgreSQL, and Redis databases
    - Implemented automated testing using Jest and Pytest
    - Collaborated with cross-functional teams using Scrum

    EDUCATION

    Master of Science in Computer Science
    Stanford University
    2016

    Bachelor of Technology in Computer Engineering
    MIT
    2014

    TECHNICAL SKILLS

    Programming Languages: Python, JavaScript, TypeScript, Java, Go
    Frameworks: React, Django, FastAPI, Node.js, Express, Spring Boot
    Databases: PostgreSQL, MongoDB, MySQL, Redis, Elasticsearch
    Cloud: AWS, Google Cloud, Azure
    DevOps: Docker, Kubernetes, Jenkins, Terraform, Ansible
    Tools: Git, GitHub, GitLab, Jira, Confluence

    CERTIFICATIONS
    - AWS Certified Solutions Architect - Associate (2022)
    - Certified Kubernetes Administrator (CKA) (2021)
    - PMP Certification (2020)

    SOFT SKILLS
    Leadership, Project Management, Agile, Scrum, Communication, Problem Solving
    """

    print("=" * 70)
    print("SkillPort AI - Resume Parser Test")
    print("=" * 70)

    # Initialize parser
    print("\n1. Initializing Resume Parser...")
    parser = ResumeParser()
    print("   ✓ Parser initialized successfully")

    # Parse the sample resume text
    print("\n2. Parsing sample resume...")

    # For testing, we'll use the internal methods directly
    contact = parser._extract_contact(sample_resume)
    print(f"\n   Contact Information:")
    print(f"   - Name: {contact['name']}")
    print(f"   - Email: {contact['email']}")
    print(f"   - Phone: {contact['phone']}")
    print(f"   - LinkedIn: {contact['linkedin']}")

    education = parser._extract_education(sample_resume)
    print(f"\n   Education ({len(education)} entries):")
    for edu in education:
        print(f"   - {edu['degree']}")
        if edu['institution']:
            print(f"     Institution: {edu['institution']}")
        if edu['year']:
            print(f"     Year: {edu['year']}")

    experience = parser._extract_experience(sample_resume)
    print(f"\n   Work Experience ({len(experience)} entries):")
    for exp in experience:
        print(f"   - {exp['title']}")
        if exp['company']:
            print(f"     Company: {exp['company']}")
        if exp['duration']:
            print(f"     Duration: {exp['duration']}")

    skills = parser._extract_skills(sample_resume)
    print(f"\n   Skills:")
    for category, skill_list in skills.items():
        if skill_list:
            print(f"   - {category.replace('_', ' ').title()}: {len(skill_list)} skills")
            print(f"     {', '.join(skill_list[:5])}{'...' if len(skill_list) > 5 else ''}")

    certifications = parser._extract_certifications(sample_resume)
    print(f"\n   Certifications ({len(certifications)}):")
    for cert in certifications:
        print(f"   - {cert}")

    # Calculate years of experience
    years_exp = parser._estimate_years_experience(sample_resume)
    print(f"\n   Estimated Years of Experience: {years_exp} years")

    # Determine education level
    edu_level = parser._determine_education_level(sample_resume)
    print(f"   Education Level: {edu_level}")

    # Create a mock parsed data structure for profile strength
    total_skills = sum(len(v) for v in skills.values())
    parsed_data = {
        'summary': {
            'total_skills': total_skills,
            'years_experience': years_exp,
            'education_level': edu_level,
            'total_certifications': len(certifications)
        },
        'contact': contact
    }

    profile_strength = parser._calculate_profile_strength(parsed_data)
    print(f"\n3. Profile Strength Analysis:")
    print(f"   Overall Score: {profile_strength['score']}/100 ({profile_strength['percentage']}%)")
    print(f"\n   Breakdown:")
    for category, score in profile_strength['breakdown'].items():
        print(f"   - {category.title()}: {score} points")

    print(f"\n   Feedback:")
    for feedback_item in profile_strength['feedback']:
        print(f"   • {feedback_item}")

    print("\n" + "=" * 70)
    print("Test completed successfully!")
    print("=" * 70)


if __name__ == "__main__":
    test_text_parsing()
