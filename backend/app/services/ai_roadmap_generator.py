"""
AI-Powered Immigration Roadmap Generator using Google Gemini
"""

from typing import Dict, List
import google.generativeai as genai
import os
from dotenv import load_dotenv
import json
import time

load_dotenv()


class AIRoadmapGenerator:
    """
    Generates personalized immigration roadmaps using Google Gemini AI.
    """

    def __init__(self):
        """Initialize Gemini API."""

        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in .env file")

        # Configure Gemini
        genai.configure(api_key=api_key)

        # Use Gemini 2.0 Flash for speed (free tier)
        # Updated to use latest available model
        self.model = genai.GenerativeModel('gemini-2.0-flash')

        # Generation config
        self.generation_config = {
            'temperature': 0.7,
            'top_p': 0.95,
            'top_k': 40,
            'max_output_tokens': 3000,
        }

    def generate_roadmap(
        self,
        profile: Dict,
        country: str,
        match_data: Dict
    ) -> Dict:
        """
        Generate a comprehensive, personalized immigration roadmap.

        Args:
            profile: Parsed resume profile
            country: Target country name
            match_data: Match analysis from CountryMatcher

        Returns:
            Dict with roadmap, timeline, tips, and analysis
        """

        # Build context for Gemini
        context = self._build_context(profile, country, match_data)

        # Create the prompt
        prompt = self._create_roadmap_prompt(context)

        try:
            # Generate response with retry logic
            max_retries = 3
            for attempt in range(max_retries):
                try:
                    response = self.model.generate_content(
                        prompt,
                        generation_config=self.generation_config
                    )

                    # Parse and structure the response
                    roadmap = self._parse_ai_response(response.text, match_data)
                    return roadmap

                except Exception as e:
                    if attempt < max_retries - 1:
                        time.sleep(1)  # Wait before retry
                        continue
                    raise e

        except Exception as e:
            # Fallback response if AI fails
            return self._create_fallback_roadmap(profile, country, match_data, str(e))

    def _build_context(self, profile: Dict, country: str, match_data: Dict) -> str:
        """Build context string from profile and match data."""

        # Extract key profile info
        education_level = profile.get('summary', {}).get('education_level', 'Unknown')
        experience_years = profile.get('summary', {}).get('estimated_experience_years', 0)
        primary_field = profile.get('summary', {}).get('primary_field', 'Unknown')

        # Count skills
        all_skills = []
        for category, skills in profile.get('skills', {}).items():
            all_skills.extend(skills)

        # Get occupation match
        best_occupation = "Unknown"
        occupation_demand = "Unknown"
        if match_data.get('occupation_matches'):
            best_occupation = match_data['occupation_matches'][0].get('occupation', 'Unknown')
            occupation_demand = match_data['occupation_matches'][0].get('demand', 'Unknown')

        # Build context
        context = f"""
APPLICANT PROFILE:
- Name: {profile.get('contact', {}).get('name', 'Applicant')}
- Education Level: {education_level}
- Years of Experience: {experience_years}
- Primary Field: {primary_field}
- Total Skills: {len(all_skills)}
- Key Skills: {', '.join(all_skills[:15])}
- Certifications: {', '.join(profile.get('certifications', [])[:5]) if profile.get('certifications') else 'None'}

TARGET COUNTRY: {country}

MATCH ANALYSIS:
- Overall Match Score: {match_data.get('match_score', 0)}/100
- Success Probability: {match_data.get('success_probability', 0)*100:.0f}%
- Estimated Immigration Points: {match_data.get('estimated_points', 0)}
- Points Required: {match_data.get('points_breakdown', {}).get('minimum_required', 'N/A')}
- Points Status: {match_data.get('points_breakdown', {}).get('status', 'Unknown')}
- Best Occupation Match: {best_occupation}
- Occupation Demand Level: {occupation_demand}

KEY STRENGTHS:
{self._format_list(match_data.get('strengths', [])[:5])}

AREAS TO IMPROVE:
{self._format_list(match_data.get('weaknesses', [])[:5])}

RECOMMENDED PROGRAM: {match_data.get('likely_program', 'Unknown')}
ESTIMATED TIMELINE: {match_data.get('estimated_timeline', 'Unknown')}
ESTIMATED TOTAL COST: ${match_data.get('estimated_cost', 0):,} USD
"""
        return context

    def _format_list(self, items: List[str]) -> str:
        """Format list items for context."""
        if not items:
            return "- None identified"
        return "\n".join(f"- {item}" for item in items)

    def _create_roadmap_prompt(self, context: str) -> str:
        """Create the prompt for roadmap generation."""

        return f"""You are an expert immigration consultant with 20+ years of experience helping skilled professionals immigrate worldwide.

Based on the applicant information below, create a comprehensive, personalized immigration roadmap.

{context}

Create a detailed roadmap in VALID JSON format with these exact sections:

{{
    "executive_summary": "2-3 sentence overview of immigration prospects and recommended strategy",

    "month_by_month_plan": {{
        "month_1": {{
            "title": "Getting Started",
            "tasks": ["Specific task 1", "Specific task 2", "Specific task 3"],
            "focus": "Main focus area for this month",
            "estimated_cost": 100
        }},
        "month_2": {{
            "title": "Month 2 title",
            "tasks": ["Task 1", "Task 2"],
            "focus": "Focus area",
            "estimated_cost": 200
        }},
        "month_3": {{ }},
        "month_4": {{ }},
        "month_5": {{ }},
        "month_6": {{ }}
    }},

    "critical_next_steps": [
        {{
            "step": "First critical action to take",
            "priority": "High",
            "deadline": "Within 2 weeks",
            "why_important": "Specific reason why this matters"
        }},
        {{
            "step": "Second action",
            "priority": "High",
            "deadline": "Within 1 month",
            "why_important": "Reason"
        }},
        {{
            "step": "Third action",
            "priority": "Medium",
            "deadline": "Within 2 months",
            "why_important": "Reason"
        }}
    ],

    "pro_tips": [
        "Expert tip 1 specific to their profile and target country",
        "Expert tip 2 about improving their chances",
        "Expert tip 3 about common mistakes to avoid",
        "Expert tip 4 about timeline optimization",
        "Expert tip 5 about cost savings"
    ],

    "risk_analysis": {{
        "main_risks": ["Specific risk 1", "Specific risk 2", "Specific risk 3"],
        "mitigation_strategies": ["Strategy to address risk 1", "Strategy 2", "Strategy 3"],
        "fallback_options": ["Alternative pathway 1", "Alternative 2"]
    }},

    "budget_breakdown": {{
        "application_fees": 1500,
        "language_tests": 300,
        "credential_assessment": 200,
        "medical_exam": 300,
        "police_certificates": 100,
        "translation_services": 200,
        "legal_consultation": 500,
        "contingency": 400,
        "total_estimated": 3500
    }},

    "success_boosters": [
        "Action 1 that would significantly improve chances",
        "Action 2 to boost immigration points",
        "Action 3 to strengthen application",
        "Action 4 for faster processing"
    ],

    "common_mistakes_to_avoid": [
        "Mistake 1 specific to this country",
        "Mistake 2 applicants often make",
        "Mistake 3 that delays applications"
    ],

    "encouragement": "Personal, encouraging 2-3 sentence message based on their specific profile and prospects"
}}

IMPORTANT INSTRUCTIONS:
1. Make it SPECIFIC to their profile (education level, experience, skills, target country)
2. Use REALISTIC timelines and costs based on the country
3. Reference their actual strengths and weaknesses in the advice
4. Provide ACTIONABLE steps, not generic advice
5. Return ONLY valid JSON, no markdown, no code blocks, no extra text
6. Ensure all JSON is properly formatted with correct quotes and commas
7. Make the advice encouraging but realistic about challenges

Generate the roadmap now:"""

    def _parse_ai_response(self, response: str, match_data: Dict) -> Dict:
        """Parse and structure the AI response."""

        try:
            # Clean up response
            cleaned = response.strip()

            # Remove markdown code blocks if present
            if cleaned.startswith("```json"):
                cleaned = cleaned[7:]
            elif cleaned.startswith("```"):
                cleaned = cleaned[3:]

            if cleaned.endswith("```"):
                cleaned = cleaned[:-3]

            cleaned = cleaned.strip()

            # Parse JSON
            roadmap = json.loads(cleaned)

            # Add metadata
            roadmap["match_score"] = match_data.get("match_score", 0)
            roadmap["success_probability"] = match_data.get("success_probability", 0)
            roadmap["generated_by"] = "AI (Google Gemini)"
            roadmap["disclaimer"] = "This roadmap is AI-generated guidance based on your profile. Always verify information with official immigration sources and consider consulting a licensed immigration professional for personalized advice."

            return roadmap

        except json.JSONDecodeError as e:
            print(f"JSON Parse Error: {e}")
            print(f"Response preview: {response[:500]}...")

            # Try to extract JSON from response
            import re
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                try:
                    roadmap = json.loads(json_match.group())
                    roadmap["match_score"] = match_data.get("match_score", 0)
                    roadmap["success_probability"] = match_data.get("success_probability", 0)
                    roadmap["generated_by"] = "AI (Google Gemini)"
                    return roadmap
                except:
                    pass

            # Fallback
            return self._create_fallback_roadmap(None, None, match_data, str(e))

    def _create_fallback_roadmap(self, profile, country, match_data: Dict, error: str) -> Dict:
        """Create fallback roadmap if AI fails."""

        return {
            "executive_summary": f"Based on your profile with a match score of {match_data.get('match_score', 0)}/100, you have a {match_data.get('success_probability', 0)*100:.0f}% estimated success rate. We recommend following the structured timeline below.",
            "month_by_month_plan": {
                "month_1": {
                    "title": "Initial Preparation",
                    "tasks": [
                        "Research immigration requirements thoroughly",
                        "Gather all personal documents",
                        "Start language test preparation"
                    ],
                    "focus": "Documentation and preparation",
                    "estimated_cost": 300
                },
                "month_2": {
                    "title": "Language & Assessment",
                    "tasks": [
                        "Take language proficiency test",
                        "Begin credential assessment process",
                        "Organize financial documents"
                    ],
                    "focus": "Testing and verification",
                    "estimated_cost": 500
                },
                "month_3": {
                    "title": "Application Preparation",
                    "tasks": [
                        "Complete all application forms",
                        "Get medical examination",
                        "Obtain police certificates"
                    ],
                    "focus": "Application assembly",
                    "estimated_cost": 600
                }
            },
            "critical_next_steps": match_data.get('next_steps', [])[:3],
            "pro_tips": [
                "Start preparation early to avoid rushing",
                "Keep all documents organized and backed up",
                "Join online communities for support and advice"
            ],
            "success_boosters": match_data.get('improvement_suggestions', [])[:3],
            "match_score": match_data.get("match_score", 0),
            "success_probability": match_data.get("success_probability", 0),
            "generated_by": "Fallback (AI unavailable)",
            "error_note": f"AI generation encountered an issue: {error[:100]}",
            "disclaimer": "This is a basic roadmap. For personalized advice, please enable AI features."
        }

    def generate_quick_advice(self, profile: Dict, country: str) -> str:
        """
        Generate quick advice without full roadmap.
        Faster for simple queries.
        """

        primary_field = profile.get('summary', {}).get('primary_field', 'your field')
        education = profile.get('summary', {}).get('education_level', 'your education level')
        experience = profile.get('summary', {}).get('estimated_experience_years', 0)

        prompt = f"""As an immigration expert, provide quick advice (3-4 sentences) for someone with:
- Field: {primary_field}
- Education: {education}
- Experience: {experience} years
- Target: {country}

What are the 3 most important things they should know and do first?"""

        try:
            response = self.model.generate_content(
                prompt,
                generation_config={
                    'temperature': 0.7,
                    'max_output_tokens': 500
                }
            )
            return response.text

        except Exception as e:
            return f"Quick advice: Start by researching {country}'s immigration programs, prepare language tests, and gather all relevant documents. Success rate varies based on your complete profile."
