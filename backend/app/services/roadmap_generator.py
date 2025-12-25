"""
SkillPort AI - AI Roadmap Generator

This module uses Google Gemini AI to generate personalized immigration roadmaps
based on user profiles and country matches.
"""

import os
from typing import Dict, List, Optional
import google.generativeai as genai


class RoadmapGenerator:
    """
    AI-powered roadmap generator using Google Gemini.

    Generates personalized, step-by-step immigration roadmaps
    based on user profile and target country.
    """

    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize the Roadmap Generator.

        Args:
            api_key (str, optional): Google Gemini API key.
                                    If not provided, reads from GEMINI_API_KEY env variable.
        """
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")

        if not self.api_key:
            raise ValueError(
                "Gemini API key not found. Set GEMINI_API_KEY environment variable "
                "or pass api_key parameter."
            )

        # Configure Gemini
        genai.configure(api_key=self.api_key)

        # Use Gemini 1.5 Flash (fast and free)
        self.model = genai.GenerativeModel('gemini-1.5-flash')

    def generate_roadmap(
        self,
        profile: Dict,
        country_match: Dict,
        detailed: bool = True
    ) -> Dict:
        """
        Generate personalized immigration roadmap.

        Args:
            profile (Dict): User's parsed resume profile
            country_match (Dict): Country match data from CountryMatcher
            detailed (bool): If True, generates detailed roadmap. If False, summary only.

        Returns:
            Dict: Comprehensive immigration roadmap with:
                - Executive summary
                - Step-by-step action plan
                - Timeline estimation
                - Budget breakdown
                - Document checklist
                - Tips and recommendations
        """
        # Build comprehensive prompt
        prompt = self._build_roadmap_prompt(profile, country_match, detailed)

        # Generate with Gemini
        try:
            response = self.model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=0.7,
                    max_output_tokens=2048 if detailed else 1024,
                )
            )

            roadmap_text = response.text

            # Parse and structure the response
            structured_roadmap = self._parse_roadmap_response(
                roadmap_text,
                profile,
                country_match
            )

            return {
                "success": True,
                "country": country_match['country'],
                "match_score": country_match['match_score'],
                "roadmap": structured_roadmap,
                "raw_text": roadmap_text
            }

        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": "Failed to generate roadmap"
            }

    def _build_roadmap_prompt(
        self,
        profile: Dict,
        country_match: Dict,
        detailed: bool
    ) -> str:
        """
        Build comprehensive prompt for roadmap generation.

        Args:
            profile (Dict): User profile
            country_match (Dict): Country match data
            detailed (bool): Level of detail

        Returns:
            str: Formatted prompt for Gemini
        """
        summary = profile.get('summary', {})
        contact = profile.get('contact', {})
        skills = profile.get('skills', {})

        # Extract key information
        name = contact.get('name', 'User')
        education_level = summary.get('education_level', 'Bachelors')
        years_exp = summary.get('years_experience', 0)
        total_skills = summary.get('total_skills', 0)

        country = country_match['country']
        match_score = country_match['match_score']
        occupation = country_match['occupation_matches'][0]['title']
        points = country_match['estimated_points']
        points_status = country_match['points_status']
        timeline = country_match['estimated_timeline']
        cost = country_match['estimated_cost']

        # Get skills list
        all_skills = []
        for category in ['programming_languages', 'frameworks_libraries',
                        'databases', 'cloud_platforms', 'devops_tools']:
            all_skills.extend(skills.get(category, []))

        skills_str = ', '.join(all_skills[:10]) if all_skills else 'Not specified'

        prompt = f"""You are an expert immigration consultant helping {name} immigrate to {country}.

CANDIDATE PROFILE:
- Education: {education_level}
- Work Experience: {years_exp} years
- Primary Field: {occupation}
- Key Skills: {skills_str}
- Total Skills: {total_skills}

IMMIGRATION ASSESSMENT:
- Target Country: {country}
- Match Score: {match_score}/100
- Immigration Program: {country_match['likely_program']}
- Estimated Points: {points} ({points_status})
- Processing Time: {timeline}
- Estimated Cost: ${cost:,} USD
- Success Probability: {country_match['success_probability'] * 100:.0f}%

STRENGTHS:
{chr(10).join(f"- {s}" for s in country_match['strengths'][:3])}

CHALLENGES TO ADDRESS:
{chr(10).join(f"- {w}" for w in country_match['weaknesses'][:2])}

TASK:
Create a comprehensive, actionable immigration roadmap for {name} to move to {country}.
"""

        if detailed:
            prompt += """
Structure your response with these sections:

1. EXECUTIVE SUMMARY (2-3 sentences)
   - Overview of candidacy and recommended pathway

2. ACTION PLAN (8-12 steps)
   - Prioritized, numbered steps with clear actions
   - Each step should be specific and actionable
   - Include approximate timeframes

3. TIMELINE
   - Month-by-month breakdown of major milestones
   - Total estimated timeline to arrival

4. BUDGET BREAKDOWN
   - Application fees
   - Language tests
   - Document costs
   - Travel
   - Settlement funds
   - Total estimated cost

5. DOCUMENT CHECKLIST
   - All required documents categorized
   - Notes on obtaining each

6. CRITICAL SUCCESS FACTORS
   - 3-5 key things that will determine success

7. TIPS & RECOMMENDATIONS
   - Insider tips for this specific pathway
   - Common mistakes to avoid

8. NEXT IMMEDIATE STEPS (This Week)
   - 3-5 actions to take in the next 7 days

Be specific to {country}'s immigration system. Use actual program names, requirements, and processes.
Make it professional yet encouraging. Focus on actionable steps, not just information.
"""
        else:
            prompt += """
Provide a concise summary including:
1. Overview (2-3 sentences)
2. Top 5 Priority Actions
3. Timeline Summary
4. Estimated Total Cost
5. Next 3 Immediate Steps

Be concise but specific. Focus on the most critical actions.
"""

        return prompt

    def _parse_roadmap_response(
        self,
        roadmap_text: str,
        profile: Dict,
        country_match: Dict
    ) -> Dict:
        """
        Parse and structure the AI-generated roadmap.

        Args:
            roadmap_text (str): Raw text from Gemini
            profile (Dict): User profile
            country_match (Dict): Country match data

        Returns:
            Dict: Structured roadmap
        """
        # Simple parsing - split by sections
        sections = roadmap_text.split('\n\n')

        return {
            "country": country_match['country'],
            "match_score": country_match['match_score'],
            "success_probability": country_match['success_probability'],
            "estimated_timeline": country_match['estimated_timeline'],
            "estimated_cost": country_match['estimated_cost'],
            "full_text": roadmap_text,
            "sections": self._extract_sections(roadmap_text),
            "generated_at": self._get_timestamp()
        }

    def _extract_sections(self, text: str) -> Dict:
        """
        Extract named sections from the roadmap text.

        Args:
            text (str): Full roadmap text

        Returns:
            Dict: Extracted sections
        """
        sections = {}
        current_section = None
        current_content = []

        for line in text.split('\n'):
            # Check if this is a section header (all caps or numbered)
            line_stripped = line.strip()
            if not line_stripped:
                continue

            # Section headers are typically all caps or start with numbers
            if (line_stripped.isupper() and len(line_stripped) > 3) or \
               (line_stripped[0].isdigit() and '.' in line_stripped[:3]):
                # Save previous section
                if current_section:
                    sections[current_section] = '\n'.join(current_content)

                # Start new section
                current_section = line_stripped.replace(':', '').strip('0123456789. ')
                current_content = []
            elif current_section:
                current_content.append(line)

        # Save last section
        if current_section:
            sections[current_section] = '\n'.join(current_content)

        return sections

    def _get_timestamp(self) -> str:
        """Get current timestamp."""
        from datetime import datetime
        return datetime.now().isoformat()

    def generate_comparison_roadmap(
        self,
        profile: Dict,
        country_matches: List[Dict],
        top_n: int = 3
    ) -> Dict:
        """
        Generate comparison of immigration pathways for top matches.

        Args:
            profile (Dict): User profile
            country_matches (List[Dict]): List of country matches
            top_n (int): Number of top countries to compare

        Returns:
            Dict: Comparison roadmap for top countries
        """
        top_matches = country_matches[:top_n]

        # Build comparison prompt
        prompt = f"""Compare immigration pathways for these {len(top_matches)} countries:

"""
        for i, match in enumerate(top_matches, 1):
            prompt += f"""
{i}. {match['country']}
   - Match Score: {match['match_score']}/100
   - Program: {match['likely_program']}
   - Timeline: {match['estimated_timeline']}
   - Cost: ${match['estimated_cost']:,}
   - Success Rate: {match['success_probability'] * 100:.0f}%
"""

        prompt += """
Create a comparison table and recommendation showing:
1. QUICK COMPARISON
   - Processing time
   - Total cost
   - Difficulty level
   - Success probability
   - Language requirements

2. PROS & CONS for each country

3. RECOMMENDATION
   - Which country to prioritize and why
   - Backup options
   - Key decision factors

Keep it concise and actionable. Use tables where appropriate.
"""

        try:
            response = self.model.generate_content(prompt)

            return {
                "success": True,
                "countries_compared": [m['country'] for m in top_matches],
                "comparison": response.text,
                "top_matches": top_matches
            }

        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }


# Convenience function
def generate_immigration_roadmap(
    profile: Dict,
    country_match: Dict,
    api_key: Optional[str] = None,
    detailed: bool = True
) -> Dict:
    """
    Convenience function to generate roadmap.

    Args:
        profile (Dict): User profile
        country_match (Dict): Country match data
        api_key (str, optional): Gemini API key
        detailed (bool): Generate detailed roadmap

    Returns:
        Dict: Immigration roadmap
    """
    generator = RoadmapGenerator(api_key)
    return generator.generate_roadmap(profile, country_match, detailed)


if __name__ == "__main__":
    print("SkillPort AI - Roadmap Generator")
    print("=" * 60)
    print("Roadmap Generator initialized successfully")
    print("\nFeatures:")
    print("  • Powered by Google Gemini 1.5 Flash")
    print("  • Personalized step-by-step roadmaps")
    print("  • Timeline and budget breakdowns")
    print("  • Document checklists")
    print("  • Success tips and recommendations")
    print("\nUsage:")
    print("  generator = RoadmapGenerator(api_key='your_key')")
    print("  roadmap = generator.generate_roadmap(profile, country_match)")
