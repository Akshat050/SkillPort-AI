"""
SkillPort AI - Country Matching Engine

This module provides the core intelligence for matching user profiles to
immigration destinations based on skills, experience, and country demand.

UPGRADED VERSION: Now uses real immigration calculators for accurate eligibility assessment.
"""

from typing import Dict, List, Tuple, Optional
import re
from .canada_crs_calculator import CanadaCRSCalculator
from .australia_skillselect_calculator import AustraliaSkillSelectCalculator
from .germany_bluecard_checker import GermanyBlueCardChecker
from .uk_skilled_worker_calculator import UKSkilledWorkerCalculator
from ..models.user_profile import CompleteUserProfile
from ..data.countries.immigration_data import (
    COUNTRY_IMMIGRATION_DATA,
    GLOBAL_OCCUPATION_DEMAND,
    get_country_data,
    get_occupation_data,
    get_all_countries
)


class CountryMatcher:
    """
    Intelligent country matching engine that analyzes user profiles and
    calculates compatibility scores with immigration destinations.

    The matching algorithm considers:
    - Occupation demand in target countries
    - Skills alignment with job requirements
    - Education level and credentials
    - Work experience
    - Immigration points eligibility
    - Processing time and costs
    """

    def __init__(self):
        """Initialize the Country Matcher with immigration data and real calculators."""
        # Initialize real calculators
        self.canada_calc = CanadaCRSCalculator()
        self.australia_calc = AustraliaSkillSelectCalculator()
        self.germany_calc = GermanyBlueCardChecker()
        self.uk_calc = UKSkilledWorkerCalculator()
        
        # Keep existing immigration data
        self.country_data = COUNTRY_IMMIGRATION_DATA
        self.occupation_data = GLOBAL_OCCUPATION_DEMAND
        self.assumed_user_age = 30  # Default assumption for points calculation

    def match_countries(
        self,
        profile: Dict,
        user_preferences: Optional[Dict] = None
    ) -> List[Dict]:
        """
        Match user profile to countries and return ranked results.
        
        BACKWARD COMPATIBILITY: This method now tries to use real calculators if possible,
        otherwise falls back to the original simple matching logic.

        Args:
            profile (Dict): Parsed resume profile containing:
                - contact: Contact information
                - education: Education history
                - experience: Work experience
                - skills: Categorized skills
                - certifications: Certifications list
                - summary: Profile summary with years_experience, education_level
            user_preferences (Dict, optional): User preferences for filtering

        Returns:
            List[Dict]: Ranked list of country matches with detailed analysis
        """
        try:
            # Try to use new method if profile is already CompleteUserProfile
            if isinstance(profile, CompleteUserProfile):
                return self.match_countries_with_calculators(profile)
            
            # Otherwise, fall back to original simple matching
            return self._simple_match(profile, user_preferences)
            
        except Exception as e:
            print(f"Error in match_countries: {e}")
            return []

    def _simple_match(
        self,
        profile: Dict,
        user_preferences: Optional[Dict] = None
    ) -> List[Dict]:
        """
        Original simple matching logic for backward compatibility.
        
        Args:
            profile (Dict): Parsed resume profile
            user_preferences (Dict, optional): User preferences for filtering

        Returns:
            List[Dict]: Ranked list of country matches
        """
        matches = []

        # Determine primary field from experience or skills
        primary_field = self._determine_primary_field(profile)
        if 'summary' not in profile:
            profile['summary'] = {}
        profile['summary']['primary_field'] = primary_field

        # Calculate match for each country
        for country_name in get_all_countries():
            country_info = get_country_data(country_name)

            # Calculate overall match score
            match_score = self._calculate_match_score(
                country_name,
                country_info,
                profile
            )

            # Find best occupation match
            occupation_name, occupation_match = self._find_best_occupation_match(
                profile,
                country_info
            )

            # Calculate immigration points
            points_data = self._calculate_immigration_points(
                country_name,
                country_info,
                profile
            )

            # Generate analysis
            strengths = self._generate_strengths(
                country_name,
                profile,
                occupation_match
            )
            weaknesses = self._generate_weaknesses(
                country_name,
                profile,
                points_data
            )
            next_steps = self._generate_next_steps(
                country_name,
                country_info,
                profile
            )
            improvement_suggestions = self._generate_improvement_suggestions(
                profile,
                occupation_match
            )

            # Compile match result
            match_result = {
                'country': country_name,
                'match_score': round(match_score, 1),
                'rank': 0,  # Will be set after sorting
                'strengths': strengths,
                'weaknesses': weaknesses,
                'occupation_matches': [{
                    'title': occupation_name,
                    'demand': occupation_match.get('demand', 'N/A'),
                    'salary': self._format_salary(country_name, occupation_match),
                    'outlook': occupation_match.get('job_outlook', 'N/A')
                }],
                'estimated_points': points_data['total_points'],
                'points_breakdown': points_data['breakdown'],
                'points_status': points_data['status'],
                'likely_program': self._get_primary_program(country_info),
                'estimated_timeline': f"{country_info['avg_processing_time_months']} months",
                'estimated_cost': country_info['cost_estimate_usd'],
                'success_probability': self._calculate_success_probability(
                    match_score,
                    points_data,
                    country_info
                ),
                'next_steps': next_steps,
                'improvement_suggestions': improvement_suggestions
            }

            matches.append(match_result)

        # Apply user preferences if provided
        if user_preferences:
            matches = self._apply_user_preferences(matches, user_preferences)

        # Sort by match score and assign ranks
        matches.sort(key=lambda x: x['match_score'], reverse=True)
        for idx, match in enumerate(matches, start=1):
            match['rank'] = idx

        return matches

    def match_countries_with_calculators(self, complete_profile: CompleteUserProfile) -> List[Dict]:
        """
        Match countries using REAL immigration calculators.
        
        This is the upgraded method that uses actual government-compliant calculators
        instead of simplified formulas.
        
        Args:
            complete_profile: CompleteUserProfile with resume_data + additional_info
            
        Returns:
            List of country matches with real eligibility calculations
        """
        results = []
        
        # Canada - CRS Calculator
        canada_result = self._match_canada(complete_profile)
        if canada_result:
            results.append(canada_result)
        
        # Australia - SkillSelect Calculator
        australia_result = self._match_australia(complete_profile)
        if australia_result:
            results.append(australia_result)
        
        # Germany - EU Blue Card Checker
        germany_result = self._match_germany(complete_profile)
        if germany_result:
            results.append(germany_result)
        
        # UK - Skilled Worker Calculator
        uk_result = self._match_uk(complete_profile)
        if uk_result:
            results.append(uk_result)
        
        # Sort by eligibility status first, then by match score
        results.sort(key=lambda x: (
            x['eligibility_status'] == 'Eligible',
            x['eligibility_status'] == 'Likely',
            x['match_score']
        ), reverse=True)
        
        # Assign ranks
        for idx, result in enumerate(results, start=1):
            result['rank'] = idx
        
        return results

    def _match_canada(self, profile: CompleteUserProfile) -> Dict:
        """Match Canada using real CRS calculator with Canadian experience detection."""
        try:
            # Extract Canadian experience from resume data
            canadian_exp = profile.resume_data.get('summary', {}).get('canadian_experience_years', 0)
            
            # Log for debugging
            print(f"🍁 Canadian Experience detected: {canadian_exp} years")
            
            # Run CRS calculator
            crs_result = self.canada_calc.calculate_crs(profile)
            
            # If user has Canadian experience, add extra points
            # (The calculator should handle this, but as backup:)
            if canadian_exp > 0 and 'breakdown' in crs_result:
                print(f"✅ User has {canadian_exp} years Canadian experience - this should boost CRS score")
                # Canadian experience gives bonus points in CRS
                # This is already handled in the CRS calculator, but we log it here
            
            # Determine eligibility status
            total_points = crs_result['total_points']
            minimum_required = crs_result['minimum_required']
            
            if total_points >= minimum_required + 20:
                eligibility_status = 'Eligible'
                confidence = 'High'
                success_probability = 0.85
            elif total_points >= minimum_required:
                eligibility_status = 'Likely'
                confidence = 'Medium'
                success_probability = 0.70
            elif total_points >= minimum_required - 20:
                eligibility_status = 'Possible'
                confidence = 'Medium'
                success_probability = 0.50
            else:
                eligibility_status = 'Not Eligible'
                confidence = 'Low'
                success_probability = 0.20
            
            # Calculate match score (0-100)
            match_score = min(100, int((total_points / 600) * 100))
            
            # Get occupation match
            occupation_match = self._find_occupation_match(profile, 'Canada')
            
            # Get program info
            canada_data = self.country_data.get('Canada', {})
            
            return {
                'country': 'Canada',
                'match_score': match_score,
                'eligibility_status': eligibility_status,
                'confidence': confidence,
                'points_calculation': crs_result,
                'occupation_match': occupation_match,
                'likely_program': 'Express Entry',
                'estimated_timeline': canada_data.get('estimated_timeline', '6-12 months'),
                'estimated_cost': canada_data.get('estimated_cost', 2500),
                'success_probability': success_probability,
                'strengths': [s['suggestion'] if isinstance(s, dict) else str(s) 
                            for s in crs_result.get('improvement_suggestions', [])][:3],
                'weaknesses': crs_result.get('gaps', [])[:3],
                'next_steps': self._generate_next_steps_real(profile, 'Canada', crs_result),
                'sources': crs_result.get('sources', [])
            }
            
        except Exception as e:
            print(f"Error matching Canada: {e}")
            return None

    def _match_australia(self, profile: CompleteUserProfile) -> Dict:
        """Match Australia using real SkillSelect calculator."""
        try:
            # Run SkillSelect calculator
            skillselect_result = self.australia_calc.calculate_skillselect(profile)
            
            # Determine eligibility status
            total_points = skillselect_result['total_points']
            minimum_required = skillselect_result['minimum_required']
            competitive_score = skillselect_result.get('competitive_score', 80)
            
            if total_points >= competitive_score:
                eligibility_status = 'Eligible'
                confidence = 'High'
                success_probability = 0.80
            elif total_points >= minimum_required + 10:
                eligibility_status = 'Likely'
                confidence = 'Medium'
                success_probability = 0.65
            elif total_points >= minimum_required:
                eligibility_status = 'Possible'
                confidence = 'Medium'
                success_probability = 0.45
            else:
                eligibility_status = 'Not Eligible'
                confidence = 'Low'
                success_probability = 0.15
            
            # Calculate match score (0-100)
            match_score = min(100, int((total_points / 145) * 100))
            
            # Get occupation match
            occupation_match = self._find_occupation_match(profile, 'Australia')
            
            # Get program info
            australia_data = self.country_data.get('Australia', {})
            
            return {
                'country': 'Australia',
                'match_score': match_score,
                'eligibility_status': eligibility_status,
                'confidence': confidence,
                'points_calculation': skillselect_result,
                'occupation_match': occupation_match,
                'likely_program': 'Skilled Independent (189) or State Nominated (190)',
                'estimated_timeline': australia_data.get('estimated_timeline', '8-12 months'),
                'estimated_cost': australia_data.get('estimated_cost', 4000),
                'success_probability': success_probability,
                'strengths': [s['suggestion'] if isinstance(s, dict) else str(s) 
                            for s in skillselect_result.get('improvement_suggestions', [])][:3],
                'weaknesses': skillselect_result.get('gaps', [])[:3],
                'next_steps': self._generate_next_steps_real(profile, 'Australia', skillselect_result),
                'sources': skillselect_result.get('sources', [])
            }
            
        except Exception as e:
            print(f"Error matching Australia: {e}")
            return None

    def _match_germany(self, profile: CompleteUserProfile) -> Dict:
        """Match Germany using EU Blue Card checker."""
        try:
            # Run EU Blue Card checker
            blue_card_result = self.germany_calc.check_eligibility(profile)
            
            # Determine eligibility status
            eligible = blue_card_result['eligible']
            missing_critical = blue_card_result.get('missing_critical_requirements', [])
            
            if eligible and len(missing_critical) == 0:
                eligibility_status = 'Eligible'
                confidence = 'High'
                success_probability = 0.90
                match_score = 85
            elif eligible and len(missing_critical) <= 1:
                eligibility_status = 'Likely'
                confidence = 'Medium'
                success_probability = 0.70
                match_score = 70
            elif len(missing_critical) <= 2:
                eligibility_status = 'Possible'
                confidence = 'Medium'
                success_probability = 0.50
                match_score = 55
            else:
                eligibility_status = 'Not Eligible'
                confidence = 'Low'
                success_probability = 0.20
                match_score = 30
            
            # Get occupation match
            occupation_match = self._find_occupation_match(profile, 'Germany')
            
            # Get program info
            germany_data = self.country_data.get('Germany', {})
            
            return {
                'country': 'Germany',
                'match_score': match_score,
                'eligibility_status': eligibility_status,
                'confidence': confidence,
                'points_calculation': blue_card_result,
                'occupation_match': occupation_match,
                'likely_program': 'EU Blue Card',
                'estimated_timeline': germany_data.get('estimated_timeline', '2-4 months'),
                'estimated_cost': germany_data.get('estimated_cost', 1500),
                'success_probability': success_probability,
                'strengths': [req.replace('_', ' ').title() for req, met in blue_card_result['requirements_met'].items() if met][:3],
                'weaknesses': blue_card_result.get('missing_critical_requirements', [])[:3],
                'next_steps': blue_card_result.get('next_steps', [])[:5],
                'sources': blue_card_result.get('sources', [])
            }
            
        except Exception as e:
            print(f"Error matching Germany: {e}")
            return None

    def _match_uk(self, profile: CompleteUserProfile) -> Dict:
        """Match UK using Skilled Worker calculator."""
        try:
            # Run UK Skilled Worker calculator
            uk_result = self.uk_calc.calculate_points(profile)
            
            # Determine eligibility status
            total_points = uk_result['total_points']
            eligible = uk_result['eligible']
            
            if eligible and total_points >= 70:
                eligibility_status = 'Eligible'
                confidence = 'High'
                success_probability = 0.85
                match_score = 85
            elif total_points >= 60:
                eligibility_status = 'Likely'
                confidence = 'Medium'
                success_probability = 0.65
                match_score = 70
            elif total_points >= 50:
                eligibility_status = 'Possible'
                confidence = 'Medium'
                success_probability = 0.45
                match_score = 55
            else:
                eligibility_status = 'Not Eligible'
                confidence = 'Low'
                success_probability = 0.20
                match_score = 30
            
            # Get occupation match
            occupation_match = self._find_occupation_match(profile, 'United Kingdom')
            
            # Get program info
            uk_data = self.country_data.get('United Kingdom', {})
            
            return {
                'country': 'United Kingdom',
                'match_score': match_score,
                'eligibility_status': eligibility_status,
                'confidence': confidence,
                'points_calculation': uk_result,
                'occupation_match': occupation_match,
                'likely_program': 'Skilled Worker Visa',
                'estimated_timeline': uk_data.get('estimated_timeline', '3-8 weeks'),
                'estimated_cost': uk_data.get('estimated_cost', 2500),
                'success_probability': success_probability,
                'strengths': [s['suggestion'] if isinstance(s, dict) else str(s) 
                            for s in uk_result.get('improvement_suggestions', [])][:3],
                'weaknesses': uk_result.get('missing_requirements', [])[:3],
                'next_steps': uk_result.get('next_steps', [])[:5],
                'sources': uk_result.get('sources', [])
            }
            
        except Exception as e:
            print(f"Error matching UK: {e}")
            return None

    def _find_occupation_match(self, profile: CompleteUserProfile, country: str) -> Dict:
        """Find best occupation match for this country."""
        try:
            primary_field = profile.resume_data.get('summary', {}).get('primary_field', 'Unknown')
            
            # Get country's in-demand occupations
            country_data = self.country_data.get(country, {})
            in_demand_occupations = country_data.get('in_demand_occupations', [])
            
            # Simple matching (can be improved with NLP)
            for occupation in in_demand_occupations:
                if (primary_field.lower() in occupation.lower() or 
                    occupation.lower() in primary_field.lower()):
                    return {
                        'occupation': occupation,
                        'demand': 'High',
                        'match': True
                    }
            
            return {
                'occupation': primary_field,
                'demand': 'Medium',
                'match': False
            }
            
        except Exception as e:
            return {
                'occupation': 'Unknown',
                'demand': 'Unknown',
                'match': False
            }

    def _generate_next_steps_real(self, profile: CompleteUserProfile, country: str, calc_result: Dict) -> List[str]:
        """Generate specific next steps based on calculation results."""
        next_steps = []
        
        # Add calculator-specific improvements
        improvements = calc_result.get('improvement_suggestions', [])
        next_steps.extend(improvements[:3])
        
        # Add generic steps
        if country == 'Canada':
            if not next_steps:
                next_steps.append("Create Express Entry profile")
                next_steps.append("Take IELTS or CELPIP test")
                next_steps.append("Get Educational Credential Assessment (ECA)")
        elif country == 'Australia':
            if not next_steps:
                next_steps.append("Get skills assessment for your occupation")
                next_steps.append("Take English proficiency test")
                next_steps.append("Submit Expression of Interest (EOI)")
        elif country == 'Germany':
            if not next_steps:
                next_steps.append("Secure job offer from German employer")
                next_steps.append("Have degree recognized in Germany")
                next_steps.append("Apply for EU Blue Card at German embassy")
        elif country == 'United Kingdom':
            if not next_steps:
                next_steps.append("Find UK employer with Sponsor Licence")
                next_steps.append("Obtain Certificate of Sponsorship")
                next_steps.append("Apply for Skilled Worker visa")
        
        return next_steps[:5]

    def _calculate_match_score(
        self,
        country: str,
        country_data: Dict,
        profile: Dict
    ) -> float:
        """
        Calculate overall match score (0-100) using weighted factors.

        Scoring breakdown:
        - Occupation Demand: 30 points
        - Skills Match: 25 points
        - Education Match: 20 points
        - Experience Match: 15 points
        - Profile Strength: 10 points

        Args:
            country (str): Country name
            country_data (Dict): Country immigration data
            profile (Dict): User profile

        Returns:
            float: Match score (0-100)
        """
        total_score = 0.0

        # 1. Occupation Demand Match (30 points)
        _, occupation_match = self._find_best_occupation_match(profile, country_data)

        demand = occupation_match.get('demand', 'medium').lower()
        if demand in ['critical', 'very_high']:
            total_score += 30
        elif demand == 'high':
            total_score += 20
        elif demand == 'medium':
            total_score += 10
        else:
            total_score += 5

        # 2. Skills Match (25 points)
        skills_score = self._calculate_skills_match(profile, occupation_match)
        total_score += skills_score * 25

        # 3. Education Match (20 points)
        education_level = profile.get('summary', {}).get('education_level', 'Other')

        if education_level == 'PhD':
            total_score += 20
        elif education_level == 'Masters':
            total_score += 15
        elif education_level == 'Bachelors':
            total_score += 10
        else:
            total_score += 5

        # 4. Experience Match (15 points)
        years_exp = profile.get('summary', {}).get('years_experience', 0)

        if years_exp >= 10:
            total_score += 15
        elif years_exp >= 5:
            total_score += 12
        elif years_exp >= 3:
            total_score += 10
        elif years_exp >= 1:
            total_score += 7
        else:
            total_score += 3

        # 5. Profile Strength (10 points)
        profile_strength = profile.get('profile_strength', {})
        strength_percentage = profile_strength.get('percentage', 50)
        total_score += (strength_percentage / 100) * 10

        return min(total_score, 100)  # Cap at 100

    def _find_best_occupation_match(
        self,
        profile: Dict,
        country_data: Dict
    ) -> Tuple[str, Dict]:
        """
        Find the best matching occupation for this profile in this country.

        Args:
            profile (Dict): User profile
            country_data (Dict): Country immigration data

        Returns:
            Tuple[str, Dict]: (occupation_name, occupation_data)
        """
        primary_field = profile.get('summary', {}).get('primary_field', '')
        user_skills = self._get_all_user_skills(profile)

        best_match = None
        best_score = 0
        best_occupation_name = "General Professional"
        best_occupation_data = {'demand': 'medium', 'job_outlook': 'Good'}

        # Search through all programs in the country
        for program_name, program_data in country_data['programs'].items():
            if 'occupation_demand' not in program_data:
                continue

            for occupation_name, occupation_info in program_data['occupation_demand'].items():
                score = 0

                # Check title match with primary field
                normalized_occupation = self._normalize_occupation_title(occupation_name)
                normalized_field = self._normalize_occupation_title(primary_field)

                if normalized_occupation == normalized_field:
                    score += 50
                elif normalized_field in normalized_occupation or normalized_occupation in normalized_field:
                    score += 30

                # Check skills overlap
                global_occ_data = get_occupation_data(occupation_name)
                if global_occ_data:
                    required_skills = [s.lower() for s in global_occ_data.get('required_skills', [])]
                    matched_skills = sum(1 for skill in user_skills if skill in required_skills)
                    if required_skills:
                        score += (matched_skills / len(required_skills)) * 50

                # Boost for high demand
                demand = occupation_info.get('demand', 'medium').lower()
                if demand in ['critical', 'very_high']:
                    score += 20
                elif demand == 'high':
                    score += 10

                if score > best_score:
                    best_score = score
                    best_occupation_name = occupation_name
                    best_occupation_data = occupation_info
                    best_match = (occupation_name, occupation_info)

        if best_match:
            return best_match
        else:
            return (best_occupation_name, best_occupation_data)

    def _calculate_immigration_points(
        self,
        country: str,
        country_data: Dict,
        profile: Dict
    ) -> Dict:
        """
        Calculate immigration points based on country's points system.

        Args:
            country (str): Country name
            country_data (Dict): Country immigration data
            profile (Dict): User profile

        Returns:
            Dict: Points breakdown and status
        """
        points_breakdown = {
            'age': 0,
            'education': 0,
            'experience': 0,
            'language': 0,
            'occupation': 0
        }

        total_points = 0
        minimum_required = 0

        education_level = profile.get('summary', {}).get('education_level', 'Bachelors')
        years_exp = profile.get('summary', {}).get('years_experience', 0)

        if country == "Canada":
            # CRS Calculator
            points_calc = country_data.get('points_calculator', {})

            # Age points (assume 30 years old)
            age_points = points_calc.get('age', {}).get('18-35', 110)
            points_breakdown['age'] = age_points

            # Education points
            edu_map = {
                'PhD': 150,
                'Masters': 135,
                'Bachelors': 120,
                'Other': 90
            }
            points_breakdown['education'] = edu_map.get(education_level, 90)

            # Experience points (foreign)
            if years_exp >= 5:
                points_breakdown['experience'] = 50
            elif years_exp >= 4:
                points_breakdown['experience'] = 44
            elif years_exp >= 3:
                points_breakdown['experience'] = 38
            elif years_exp >= 2:
                points_breakdown['experience'] = 31
            elif years_exp >= 1:
                points_breakdown['experience'] = 25
            else:
                points_breakdown['experience'] = 0

            # Language points (assume CLB 7 = minimum)
            points_breakdown['language'] = 84  # CLB 7

            total_points = sum(points_breakdown.values())
            minimum_required = 480

        elif country == "Australia":
            # SkillSelect points
            points_calc = country_data.get('points_calculator', {})

            # Age points
            points_breakdown['age'] = 30  # 25-32 years

            # Education points
            edu_map = {
                'PhD': 20,
                'Masters': 15,
                'Bachelors': 15,
                'Other': 10
            }
            points_breakdown['education'] = edu_map.get(education_level, 10)

            # Experience points (overseas)
            if years_exp >= 8:
                points_breakdown['experience'] = 15
            elif years_exp >= 5:
                points_breakdown['experience'] = 10
            elif years_exp >= 3:
                points_breakdown['experience'] = 5
            else:
                points_breakdown['experience'] = 0

            # Language points (assume Competent)
            points_breakdown['language'] = 0  # Competent = 0, Proficient = 10

            total_points = sum(points_breakdown.values())
            minimum_required = 65

        elif country == "United Kingdom":
            # 70-point system (simpler)
            points_breakdown['occupation'] = 20  # Job offer
            points_breakdown['education'] = 20  # Skill level
            points_breakdown['language'] = 10  # English
            points_breakdown['experience'] = 20  # Salary threshold

            total_points = 70
            minimum_required = 70

        elif country == "New Zealand":
            # Points system
            points_calc = country_data.get('points_calculator', {})

            # Age points
            points_breakdown['age'] = 30  # 20-39

            # Qualification points
            qual_map = {
                'PhD': 70,
                'Masters': 70,
                'Bachelors': 50,
                'Other': 40
            }
            points_breakdown['education'] = qual_map.get(education_level, 40)

            # Work experience points
            if years_exp >= 10:
                points_breakdown['experience'] = 50
            elif years_exp >= 8:
                points_breakdown['experience'] = 40
            elif years_exp >= 6:
                points_breakdown['experience'] = 30
            elif years_exp >= 4:
                points_breakdown['experience'] = 20
            elif years_exp >= 2:
                points_breakdown['experience'] = 10
            else:
                points_breakdown['experience'] = 0

            total_points = sum(points_breakdown.values())
            minimum_required = 160

        elif country == "Germany":
            # Salary threshold (not points-based)
            # Return a proxy score
            total_points = 100 if education_level in ['PhD', 'Masters', 'Bachelors'] else 50
            minimum_required = 50

        elif country == "Singapore":
            # Employment pass (salary-based)
            # Return a proxy score
            total_points = 100 if years_exp >= 3 else 75
            minimum_required = 75

        # Determine status
        if total_points >= minimum_required + 20:
            status = "Likely Eligible"
        elif total_points >= minimum_required:
            status = "Borderline"
        else:
            status = "Below Threshold"

        return {
            'total_points': total_points,
            'breakdown': points_breakdown,
            'minimum_required': minimum_required,
            'status': status
        }

    def _calculate_skills_match(self, profile: Dict, occupation_data: Dict) -> float:
        """
        Calculate how well user's skills match occupation requirements.

        Args:
            profile (Dict): User profile
            occupation_data (Dict): Occupation data

        Returns:
            float: Match ratio (0.0 to 1.0)
        """
        user_skills = self._get_all_user_skills(profile)

        # Try to get required skills from global occupation data
        occupation_name = None
        for occ_name, occ_info in self.occupation_data.items():
            if occupation_data == occ_info or occ_name in str(occupation_data):
                occupation_name = occ_name
                break

        if occupation_name:
            global_occ_data = get_occupation_data(occupation_name)
            if global_occ_data:
                required_skills = [s.lower() for s in global_occ_data.get('required_skills', [])]
                if required_skills:
                    matched = sum(1 for skill in user_skills if skill in required_skills)
                    return matched / len(required_skills)

        # Default: assume 50% match if can't determine
        return 0.5

    def _generate_strengths(
        self,
        country: str,
        profile: Dict,
        occupation_match: Dict
    ) -> List[str]:
        """
        Generate list of strengths for this country match.

        Args:
            country (str): Country name
            profile (Dict): User profile
            occupation_match (Dict): Matched occupation data

        Returns:
            List[str]: List of strength statements
        """
        strengths = []

        # Occupation demand strength
        demand = occupation_match.get('demand', 'medium').lower()
        primary_field = profile.get('summary', {}).get('primary_field', 'your field')

        if demand in ['critical', 'very_high']:
            strengths.append(f"Your {primary_field} experience is in critical demand in {country}")
        elif demand == 'high':
            strengths.append(f"{primary_field} professionals are highly sought after in {country}")

        # Education strength
        education_level = profile.get('summary', {}).get('education_level', 'Other')
        if education_level in ['PhD', 'Masters']:
            strengths.append(f"Your {education_level} degree significantly boosts your eligibility")

        # Experience strength
        years_exp = profile.get('summary', {}).get('years_experience', 0)
        if years_exp >= 5:
            strengths.append(f"Your {years_exp}+ years of experience scores maximum points")

        # Skills strength
        total_skills = profile.get('summary', {}).get('total_skills', 0)
        if total_skills >= 15:
            strengths.append(f"Your diverse skillset ({total_skills} skills) is competitive")

        # Country-specific strengths
        if country == "Canada" and years_exp >= 3:
            strengths.append("Good chance for Provincial Nominee Program")
        elif country == "Germany" and education_level in ['PhD', 'Masters']:
            strengths.append("Qualify for EU Blue Card with lower salary threshold")
        elif country == "United Kingdom":
            strengths.append("Fast processing time (3 weeks)")

        return strengths[:4]  # Return top 4

    def _generate_weaknesses(
        self,
        country: str,
        profile: Dict,
        points_data: Dict
    ) -> List[str]:
        """
        Generate list of weaknesses or gaps.

        Args:
            country (str): Country name
            profile (Dict): User profile
            points_data (Dict): Immigration points data

        Returns:
            List[str]: List of weakness statements
        """
        weaknesses = []

        # Points threshold weakness
        if points_data['status'] == "Below Threshold":
            gap = points_data['minimum_required'] - points_data['total_points']
            weaknesses.append(
                f"Your estimated points ({points_data['total_points']}) are "
                f"{gap} points below the minimum ({points_data['minimum_required']})"
            )
        elif points_data['status'] == "Borderline":
            weaknesses.append(
                f"Your points ({points_data['total_points']}) are just at the threshold "
                f"- competitive rounds may require higher scores"
            )

        # Language weakness (assumed CLB 7)
        if country in ["Canada", "Australia", "New Zealand"]:
            weaknesses.append(
                "Language test scores assumed at minimum - higher scores will improve chances"
            )

        # Experience weakness
        years_exp = profile.get('summary', {}).get('years_experience', 0)
        if years_exp < 3:
            weaknesses.append("Limited work experience may affect competitiveness")

        # Certification weakness
        cert_count = profile.get('summary', {}).get('total_certifications', 0)
        if cert_count == 0:
            weaknesses.append("No professional certifications listed")

        return weaknesses[:3]  # Return top 3

    def _generate_next_steps(
        self,
        country: str,
        country_data: Dict,
        profile: Dict
    ) -> List[str]:
        """
        Generate actionable next steps in priority order.

        Args:
            country (str): Country name
            country_data (Dict): Country immigration data
            profile (Dict): User profile

        Returns:
            List[str]: Ordered list of next steps
        """
        steps = []

        if country == "Canada":
            steps = [
                "Take IELTS exam and aim for CLB 9 (IELTS 8.0 overall)",
                "Get Educational Credential Assessment (ECA) for your degree",
                "Create Express Entry profile at canada.ca",
                f"Save settlement funds of CAD ${country_data['settlement_funds_required_usd']:,}",
                "Research Provincial Nominee Programs for additional points",
                "Improve CRS score through job offer or French language"
            ]

        elif country == "Australia":
            steps = [
                "Take English language test (IELTS/PTE) - aim for Proficient",
                "Get skills assessment from relevant Australian authority",
                "Submit Expression of Interest (EOI) through SkillSelect",
                f"Prepare settlement funds of AUD ${country_data['settlement_funds_required_usd']:,}",
                "Research state nomination programs",
                "Obtain police clearance certificates"
            ]

        elif country == "Germany":
            steps = [
                "Start learning German (aim for B2 level for better integration)",
                "Get degree recognition from Anabin database",
                "Search for jobs on StepStone, LinkedIn Germany",
                "Prepare for salary negotiation (min €58,400 or €45,552 for shortage)",
                "Apply for German work visa once job offer secured",
                "Register for health insurance"
            ]

        elif country == "United Kingdom":
            steps = [
                "Search for UK employers with Sponsor License",
                "Prepare English language test (IELTS) if required",
                "Obtain job offer with Certificate of Sponsorship",
                "Apply for Skilled Worker visa online",
                "Show maintenance funds of £1,270",
                "Book biometric appointment at VFS"
            ]

        elif country == "New Zealand":
            steps = [
                "Take IELTS (minimum 6.5 overall)",
                "Submit Expression of Interest through Immigration New Zealand",
                "Get qualifications assessed by NZQA",
                "Prepare proof of funds (NZD $12,000+)",
                "Consider job search or job offer for bonus points",
                "Obtain police certificates and medical exam"
            ]

        elif country == "Singapore":
            steps = [
                "Search for jobs in Singapore (LinkedIn, JobStreet)",
                "Ensure salary meets minimum SGD $5,000/month",
                "Request employer to apply for Employment Pass",
                "Prepare educational certificates and employment references",
                "Complete online application through MOM portal",
                "Plan for high cost of living in Singapore"
            ]

        return steps

    def _generate_improvement_suggestions(
        self,
        profile: Dict,
        occupation_data: Dict
    ) -> List[str]:
        """
        Suggest how to improve match score.

        Args:
            profile (Dict): User profile
            occupation_data (Dict): Matched occupation data

        Returns:
            List[str]: List of improvement suggestions
        """
        suggestions = []

        # Certification suggestions
        cert_count = profile.get('summary', {}).get('total_certifications', 0)
        if cert_count < 2:
            suggestions.append(
                "Obtain industry certifications (AWS, Azure, PMP, etc.) to strengthen profile"
            )

        # Education suggestions
        education_level = profile.get('summary', {}).get('education_level', 'Other')
        if education_level == 'Bachelors':
            suggestions.append(
                "Consider pursuing a Master's degree for significantly more immigration points"
            )

        # Experience suggestions
        years_exp = profile.get('summary', {}).get('years_experience', 0)
        if years_exp < 5:
            suggestions.append(
                "Gain more work experience - 5+ years maximizes points in most countries"
            )

        # Skills suggestions
        total_skills = profile.get('summary', {}).get('total_skills', 0)
        if total_skills < 15:
            suggestions.append(
                "Expand technical skillset - learn cloud platforms, modern frameworks"
            )

        # Language suggestions
        suggestions.append(
            "Achieve high language test scores (IELTS 8.0+) for maximum language points"
        )

        return suggestions[:4]  # Top 4 suggestions

    def _apply_user_preferences(
        self,
        matches: List[Dict],
        preferences: Dict
    ) -> List[Dict]:
        """
        Filter and adjust matches based on user preferences.

        Args:
            matches (List[Dict]): Country matches
            preferences (Dict): User preferences

        Returns:
            List[Dict]: Filtered and adjusted matches
        """
        filtered_matches = []

        for match in matches:
            # Filter by max processing time
            if 'max_processing_time' in preferences:
                processing_months = int(match['estimated_timeline'].split()[0])
                if processing_months > preferences['max_processing_time']:
                    continue

            # Filter by max cost
            if 'max_cost' in preferences:
                if match['estimated_cost'] > preferences['max_cost']:
                    continue

            # Boost preferred countries
            if 'preferred_countries' in preferences:
                if match['country'] in preferences['preferred_countries']:
                    match['match_score'] = min(match['match_score'] * 1.1, 100)

            filtered_matches.append(match)

        return filtered_matches

    def _calculate_success_probability(
        self,
        match_score: float,
        points_data: Dict,
        country_data: Dict
    ) -> float:
        """
        Calculate probability of successful application.

        Args:
            match_score (float): Match score
            points_data (Dict): Immigration points data
            country_data (Dict): Country data

        Returns:
            float: Success probability (0.0 to 1.0)
        """
        # Base probability from country success rate
        base_probability = country_data.get('success_rate', 0.5)

        # Adjust based on match score
        score_adjustment = (match_score / 100) * 0.3

        # Adjust based on points status
        if points_data['status'] == "Likely Eligible":
            points_adjustment = 0.2
        elif points_data['status'] == "Borderline":
            points_adjustment = 0.0
        else:
            points_adjustment = -0.3

        probability = base_probability + score_adjustment + points_adjustment
        return round(max(0.0, min(1.0, probability)), 2)

    def _get_primary_program(self, country_data: Dict) -> str:
        """Get the primary immigration program name."""
        programs = list(country_data['programs'].keys())
        return programs[0] if programs else "General Immigration"

    def _format_salary(self, country: str, occupation_data: Dict) -> str:
        """Format salary based on country currency."""
        if 'avg_salary_cad' in occupation_data:
            return f"CAD ${occupation_data['avg_salary_cad']:,}"
        elif 'avg_salary_aud' in occupation_data:
            return f"AUD ${occupation_data['avg_salary_aud']:,}"
        elif 'avg_salary_gbp' in occupation_data:
            return f"GBP £{occupation_data['avg_salary_gbp']:,}"
        elif 'avg_salary_eur' in occupation_data:
            return f"EUR €{occupation_data['avg_salary_eur']:,}"
        elif 'avg_salary_sgd' in occupation_data:
            return f"SGD ${occupation_data['avg_salary_sgd']:,}"
        elif 'avg_salary_nzd' in occupation_data:
            return f"NZD ${occupation_data['avg_salary_nzd']:,}"
        return "N/A"

    def _determine_primary_field(self, profile: Dict) -> str:
        """
        Determine user's primary field from experience and skills.

        Args:
            profile (Dict): User profile

        Returns:
            str: Primary field/occupation
        """
        # Check experience titles
        experience = profile.get('experience', [])
        if experience:
            first_title = experience[0].get('title', '')
            if first_title:
                return self._normalize_occupation_title(first_title)

        # Check skills for hints
        skills = profile.get('skills', {})
        prog_langs = skills.get('programming_languages', [])
        frameworks = skills.get('frameworks_libraries', [])

        if prog_langs or frameworks:
            return "Software Engineer"

        # Default
        return "Professional"

    def _get_all_user_skills(self, profile: Dict) -> List[str]:
        """Get all user skills as lowercase list."""
        skills = profile.get('skills', {})
        all_skills = []

        for category in ['programming_languages', 'frameworks_libraries', 'databases',
                        'cloud_platforms', 'devops_tools']:
            all_skills.extend([s.lower() for s in skills.get(category, [])])

        return all_skills

    def _normalize_occupation_title(self, title: str) -> str:
        """
        Normalize occupation title for better matching.

        Args:
            title (str): Original title

        Returns:
            str: Normalized title
        """
        title_lower = title.lower().strip()

        # Common mappings
        mappings = {
            'full stack developer': 'software engineer',
            'backend developer': 'software engineer',
            'frontend developer': 'software engineer',
            'software developer': 'software engineer',
            'data analyst': 'data scientist',
            'ml engineer': 'data scientist',
            'machine learning engineer': 'data scientist',
            'sre': 'devops engineer',
            'site reliability engineer': 'devops engineer',
            'registered nurse': 'nurse',
            'rn': 'nurse',
            'general practitioner': 'doctor',
            'physician': 'doctor',
            'chartered accountant': 'accountant',
            'cpa': 'accountant'
        }

        for key, value in mappings.items():
            if key in title_lower:
                return value

        # Remove common prefixes/suffixes
        title_lower = re.sub(r'\b(senior|junior|lead|principal|staff)\b', '', title_lower)
        title_lower = title_lower.strip()

        return title_lower if title_lower else title


# Convenience function
def match_profile_to_countries(profile: Dict, preferences: Optional[Dict] = None) -> List[Dict]:
    """
    Convenience function to match a profile to countries.

    Args:
        profile (Dict): Parsed resume profile
        preferences (Dict, optional): User preferences

    Returns:
        List[Dict]: Ranked country matches
    """
    matcher = CountryMatcher()
    return matcher.match_countries(profile, preferences)


if __name__ == "__main__":
    print("SkillPort AI - Country Matching Engine")
    print("=" * 60)
    print("Country Matcher initialized successfully")
    print("\nUsage:")
    print("  matcher = CountryMatcher()")
    print("  matches = matcher.match_countries(profile, preferences)")
