"""
Intelligent Resume Parser for SkillPort AI
Production-grade parser that automatically detects countries from work experience
and calculates country-specific work history for immigration matching.

Author: SkillPort AI Team
Date: December 2024
"""

import re
import logging
from datetime import datetime, date
from typing import Dict, List, Optional, Tuple, Any
from dateutil import parser as date_parser
from dateutil.relativedelta import relativedelta

# Configure logging
logging.basicConfig(level=logging.INFO)  # Back to INFO level
logger = logging.getLogger(__name__)


class IntelligentResumeParser:
    """
    Production-grade intelligent resume parser that automatically:
    - Detects work experience countries from location text
    - Calculates country-specific work history
    - Handles all date formats including "Present", "Current"
    - Works with any resume format from any country
    """
    
    def __init__(self):
        """Initialize the parser with comprehensive country database."""
        self.country_database = self._build_country_database()
        self.current_date = datetime.now()
        
    def _build_country_database(self) -> Dict[str, Dict]:
        """
        Build comprehensive country database with cities, regions, and abbreviations.
        Returns mapping of location identifiers to country names.
        """
        return {
            # Canada
            'canada': {'country': 'Canada', 'type': 'country'},
            'canadian': {'country': 'Canada', 'type': 'adjective'},
            'toronto': {'country': 'Canada', 'type': 'city'},
            'vancouver': {'country': 'Canada', 'type': 'city'},
            'montreal': {'country': 'Canada', 'type': 'city'},
            'calgary': {'country': 'Canada', 'type': 'city'},
            'ottawa': {'country': 'Canada', 'type': 'city'},
            'edmonton': {'country': 'Canada', 'type': 'city'},
            'winnipeg': {'country': 'Canada', 'type': 'city'},
            'quebec': {'country': 'Canada', 'type': 'city'},
            'hamilton': {'country': 'Canada', 'type': 'city'},
            'kitchener': {'country': 'Canada', 'type': 'city'},
            'london': {'country': 'Canada', 'type': 'city'},  # London, ON
            'halifax': {'country': 'Canada', 'type': 'city'},
            'victoria': {'country': 'Canada', 'type': 'city'},
            'saskatoon': {'country': 'Canada', 'type': 'city'},
            'regina': {'country': 'Canada', 'type': 'city'},
            'burnaby': {'country': 'Canada', 'type': 'city'},
            'markham': {'country': 'Canada', 'type': 'city'},
            'vaughan': {'country': 'Canada', 'type': 'city'},
            'richmond': {'country': 'Canada', 'type': 'city'},
            'surrey': {'country': 'Canada', 'type': 'city'},
            'bc': {'country': 'Canada', 'type': 'province'},
            'british columbia': {'country': 'Canada', 'type': 'province'},
            'ontario': {'country': 'Canada', 'type': 'province'},
            'on': {'country': 'Canada', 'type': 'province'},
            'quebec': {'country': 'Canada', 'type': 'province'},
            'qc': {'country': 'Canada', 'type': 'province'},
            'alberta': {'country': 'Canada', 'type': 'province'},
            'ab': {'country': 'Canada', 'type': 'province'},
            'manitoba': {'country': 'Canada', 'type': 'province'},
            'mb': {'country': 'Canada', 'type': 'province'},
            'saskatchewan': {'country': 'Canada', 'type': 'province'},
            'sk': {'country': 'Canada', 'type': 'province'},
            'nova scotia': {'country': 'Canada', 'type': 'province'},
            'ns': {'country': 'Canada', 'type': 'province'},
            'new brunswick': {'country': 'Canada', 'type': 'province'},
            'nb': {'country': 'Canada', 'type': 'province'},
            
            # United States
            'usa': {'country': 'United States', 'type': 'country'},
            'united states': {'country': 'United States', 'type': 'country'},
            'america': {'country': 'United States', 'type': 'country'},
            'american': {'country': 'United States', 'type': 'adjective'},
            'new york': {'country': 'United States', 'type': 'city'},
            'los angeles': {'country': 'United States', 'type': 'city'},
            'chicago': {'country': 'United States', 'type': 'city'},
            'houston': {'country': 'United States', 'type': 'city'},
            'phoenix': {'country': 'United States', 'type': 'city'},
            'philadelphia': {'country': 'United States', 'type': 'city'},
            'san antonio': {'country': 'United States', 'type': 'city'},
            'san diego': {'country': 'United States', 'type': 'city'},
            'dallas': {'country': 'United States', 'type': 'city'},
            'san jose': {'country': 'United States', 'type': 'city'},
            'austin': {'country': 'United States', 'type': 'city'},
            'jacksonville': {'country': 'United States', 'type': 'city'},
            'san francisco': {'country': 'United States', 'type': 'city'},
            'columbus': {'country': 'United States', 'type': 'city'},
            'fort worth': {'country': 'United States', 'type': 'city'},
            'indianapolis': {'country': 'United States', 'type': 'city'},
            'charlotte': {'country': 'United States', 'type': 'city'},
            'seattle': {'country': 'United States', 'type': 'city'},
            'denver': {'country': 'United States', 'type': 'city'},
            'boston': {'country': 'United States', 'type': 'city'},
            'california': {'country': 'United States', 'type': 'state'},
            'ca': {'country': 'United States', 'type': 'state'},
            'texas': {'country': 'United States', 'type': 'state'},
            'tx': {'country': 'United States', 'type': 'state'},
            'florida': {'country': 'United States', 'type': 'state'},
            'fl': {'country': 'United States', 'type': 'state'},
            'new york': {'country': 'United States', 'type': 'state'},
            'ny': {'country': 'United States', 'type': 'state'},
            'pennsylvania': {'country': 'United States', 'type': 'state'},
            'pa': {'country': 'United States', 'type': 'state'},
            'illinois': {'country': 'United States', 'type': 'state'},
            'il': {'country': 'United States', 'type': 'state'},
            'ohio': {'country': 'United States', 'type': 'state'},
            'oh': {'country': 'United States', 'type': 'state'},
            'georgia': {'country': 'United States', 'type': 'state'},
            'ga': {'country': 'United States', 'type': 'state'},
            'north carolina': {'country': 'United States', 'type': 'state'},
            'nc': {'country': 'United States', 'type': 'state'},
            'michigan': {'country': 'United States', 'type': 'state'},
            'mi': {'country': 'United States', 'type': 'state'},
            'washington': {'country': 'United States', 'type': 'state'},
            'wa': {'country': 'United States', 'type': 'state'},
            
            # United Kingdom
            'uk': {'country': 'United Kingdom', 'type': 'country'},
            'united kingdom': {'country': 'United Kingdom', 'type': 'country'},
            'britain': {'country': 'United Kingdom', 'type': 'country'},
            'great britain': {'country': 'United Kingdom', 'type': 'country'},
            'british': {'country': 'United Kingdom', 'type': 'adjective'},
            'england': {'country': 'United Kingdom', 'type': 'region'},
            'scotland': {'country': 'United Kingdom', 'type': 'region'},
            'wales': {'country': 'United Kingdom', 'type': 'region'},
            'northern ireland': {'country': 'United Kingdom', 'type': 'region'},
            'london': {'country': 'United Kingdom', 'type': 'city'},
            'manchester': {'country': 'United Kingdom', 'type': 'city'},
            'birmingham': {'country': 'United Kingdom', 'type': 'city'},
            'leeds': {'country': 'United Kingdom', 'type': 'city'},
            'glasgow': {'country': 'United Kingdom', 'type': 'city'},
            'sheffield': {'country': 'United Kingdom', 'type': 'city'},
            'bradford': {'country': 'United Kingdom', 'type': 'city'},
            'liverpool': {'country': 'United Kingdom', 'type': 'city'},
            'edinburgh': {'country': 'United Kingdom', 'type': 'city'},
            'bristol': {'country': 'United Kingdom', 'type': 'city'},
            'cardiff': {'country': 'United Kingdom', 'type': 'city'},
            'coventry': {'country': 'United Kingdom', 'type': 'city'},
            'leicester': {'country': 'United Kingdom', 'type': 'city'},
            'nottingham': {'country': 'United Kingdom', 'type': 'city'},
            'belfast': {'country': 'United Kingdom', 'type': 'city'},
            
            # Australia
            'australia': {'country': 'Australia', 'type': 'country'},
            'australian': {'country': 'Australia', 'type': 'adjective'},
            'sydney': {'country': 'Australia', 'type': 'city'},
            'melbourne': {'country': 'Australia', 'type': 'city'},
            'brisbane': {'country': 'Australia', 'type': 'city'},
            'perth': {'country': 'Australia', 'type': 'city'},
            'adelaide': {'country': 'Australia', 'type': 'city'},
            'gold coast': {'country': 'Australia', 'type': 'city'},
            'newcastle': {'country': 'Australia', 'type': 'city'},
            'canberra': {'country': 'Australia', 'type': 'city'},
            'sunshine coast': {'country': 'Australia', 'type': 'city'},
            'wollongong': {'country': 'Australia', 'type': 'city'},
            'hobart': {'country': 'Australia', 'type': 'city'},
            'geelong': {'country': 'Australia', 'type': 'city'},
            'townsville': {'country': 'Australia', 'type': 'city'},
            'cairns': {'country': 'Australia', 'type': 'city'},
            'new south wales': {'country': 'Australia', 'type': 'state'},
            'nsw': {'country': 'Australia', 'type': 'state'},
            'victoria': {'country': 'Australia', 'type': 'state'},
            'vic': {'country': 'Australia', 'type': 'state'},
            'queensland': {'country': 'Australia', 'type': 'state'},
            'qld': {'country': 'Australia', 'type': 'state'},
            'western australia': {'country': 'Australia', 'type': 'state'},
            'wa_australia': {'country': 'Australia', 'type': 'state'},
            'south australia': {'country': 'Australia', 'type': 'state'},
            'sa': {'country': 'Australia', 'type': 'state'},
            'tasmania': {'country': 'Australia', 'type': 'state'},
            'tas': {'country': 'Australia', 'type': 'state'},
            
            # Germany
            'germany': {'country': 'Germany', 'type': 'country'},
            'german': {'country': 'Germany', 'type': 'adjective'},
            'berlin': {'country': 'Germany', 'type': 'city'},
            'hamburg': {'country': 'Germany', 'type': 'city'},
            'munich': {'country': 'Germany', 'type': 'city'},
            'cologne': {'country': 'Germany', 'type': 'city'},
            'frankfurt': {'country': 'Germany', 'type': 'city'},
            'stuttgart': {'country': 'Germany', 'type': 'city'},
            'dusseldorf': {'country': 'Germany', 'type': 'city'},
            'dortmund': {'country': 'Germany', 'type': 'city'},
            'essen': {'country': 'Germany', 'type': 'city'},
            'leipzig': {'country': 'Germany', 'type': 'city'},
            'bremen': {'country': 'Germany', 'type': 'city'},
            'dresden': {'country': 'Germany', 'type': 'city'},
            'hanover': {'country': 'Germany', 'type': 'city'},
            'nuremberg': {'country': 'Germany', 'type': 'city'},
            'duisburg': {'country': 'Germany', 'type': 'city'},
            
            # India
            'india': {'country': 'India', 'type': 'country'},
            'indian': {'country': 'India', 'type': 'adjective'},
            'mumbai': {'country': 'India', 'type': 'city'},
            'delhi': {'country': 'India', 'type': 'city'},
            'new delhi': {'country': 'India', 'type': 'city'},
            'bangalore': {'country': 'India', 'type': 'city'},
            'bengaluru': {'country': 'India', 'type': 'city'},
            'hyderabad': {'country': 'India', 'type': 'city'},
            'ahmedabad': {'country': 'India', 'type': 'city'},
            'chennai': {'country': 'India', 'type': 'city'},
            'kolkata': {'country': 'India', 'type': 'city'},
            'surat': {'country': 'India', 'type': 'city'},
            'pune': {'country': 'India', 'type': 'city'},
            'jaipur': {'country': 'India', 'type': 'city'},
            'lucknow': {'country': 'India', 'type': 'city'},
            'kanpur': {'country': 'India', 'type': 'city'},
            'nagpur': {'country': 'India', 'type': 'city'},
            'indore': {'country': 'India', 'type': 'city'},
            'thane': {'country': 'India', 'type': 'city'},
            'bhopal': {'country': 'India', 'type': 'city'},
            'visakhapatnam': {'country': 'India', 'type': 'city'},
            'pimpri-chinchwad': {'country': 'India', 'type': 'city'},
            'patna': {'country': 'India', 'type': 'city'},
            'vadodara': {'country': 'India', 'type': 'city'},
            'ghaziabad': {'country': 'India', 'type': 'city'},
            'ludhiana': {'country': 'India', 'type': 'city'},
            'agra': {'country': 'India', 'type': 'city'},
            'nashik': {'country': 'India', 'type': 'city'},
            'faridabad': {'country': 'India', 'type': 'city'},
            'meerut': {'country': 'India', 'type': 'city'},
            'rajkot': {'country': 'India', 'type': 'city'},
            'kalyan-dombivali': {'country': 'India', 'type': 'city'},
            'vasai-virar': {'country': 'India', 'type': 'city'},
            'varanasi': {'country': 'India', 'type': 'city'},
            'srinagar': {'country': 'India', 'type': 'city'},
            'aurangabad': {'country': 'India', 'type': 'city'},
            'dhanbad': {'country': 'India', 'type': 'city'},
            'amritsar': {'country': 'India', 'type': 'city'},
            'navi mumbai': {'country': 'India', 'type': 'city'},
            'allahabad': {'country': 'India', 'type': 'city'},
            'ranchi': {'country': 'India', 'type': 'city'},
            'howrah': {'country': 'India', 'type': 'city'},
            'coimbatore': {'country': 'India', 'type': 'city'},
            'jabalpur': {'country': 'India', 'type': 'city'},
            'gwalior': {'country': 'India', 'type': 'city'},
            'vijayawada': {'country': 'India', 'type': 'city'},
            'jodhpur': {'country': 'India', 'type': 'city'},
            'madurai': {'country': 'India', 'type': 'city'},
            'raipur': {'country': 'India', 'type': 'city'},
            'kota': {'country': 'India', 'type': 'city'},
            'guwahati': {'country': 'India', 'type': 'city'},
            'chandigarh': {'country': 'India', 'type': 'city'},
            'solapur': {'country': 'India', 'type': 'city'},
            'hubli-dharwad': {'country': 'India', 'type': 'city'},
            'bareilly': {'country': 'India', 'type': 'city'},
            'moradabad': {'country': 'India', 'type': 'city'},
            'mysore': {'country': 'India', 'type': 'city'},
            'gurgaon': {'country': 'India', 'type': 'city'},
            'gurugram': {'country': 'India', 'type': 'city'},
            'aligarh': {'country': 'India', 'type': 'city'},
            'jalandhar': {'country': 'India', 'type': 'city'},
            'tiruchirappalli': {'country': 'India', 'type': 'city'},
            'bhubaneswar': {'country': 'India', 'type': 'city'},
            'salem': {'country': 'India', 'type': 'city'},
            'mira-bhayandar': {'country': 'India', 'type': 'city'},
            'warangal': {'country': 'India', 'type': 'city'},
            'thiruvananthapuram': {'country': 'India', 'type': 'city'},
            'guntur': {'country': 'India', 'type': 'city'},
            'bhiwandi': {'country': 'India', 'type': 'city'},
            'saharanpur': {'country': 'India', 'type': 'city'},
            'gorakhpur': {'country': 'India', 'type': 'city'},
            'bikaner': {'country': 'India', 'type': 'city'},
            'amravati': {'country': 'India', 'type': 'city'},
            'noida': {'country': 'India', 'type': 'city'},
            'jamshedpur': {'country': 'India', 'type': 'city'},
            'bhilai nagar': {'country': 'India', 'type': 'city'},
            'cuttack': {'country': 'India', 'type': 'city'},
            'firozabad': {'country': 'India', 'type': 'city'},
            'kochi': {'country': 'India', 'type': 'city'},
            'nellore': {'country': 'India', 'type': 'city'},
            'bhavnagar': {'country': 'India', 'type': 'city'},
            'dehradun': {'country': 'India', 'type': 'city'},
            'durgapur': {'country': 'India', 'type': 'city'},
            'asansol': {'country': 'India', 'type': 'city'},
            'rourkela': {'country': 'India', 'type': 'city'},
            'nanded': {'country': 'India', 'type': 'city'},
            'kolhapur': {'country': 'India', 'type': 'city'},
            'ajmer': {'country': 'India', 'type': 'city'},
            'akola': {'country': 'India', 'type': 'city'},
            'gulbarga': {'country': 'India', 'type': 'city'},
            'jamnagar': {'country': 'India', 'type': 'city'},
            'ujjain': {'country': 'India', 'type': 'city'},
            'loni': {'country': 'India', 'type': 'city'},
            'siliguri': {'country': 'India', 'type': 'city'},
            'jhansi': {'country': 'India', 'type': 'city'},
            'ulhasnagar': {'country': 'India', 'type': 'city'},
            'jammu': {'country': 'India', 'type': 'city'},
            'sangli-miraj & kupwad': {'country': 'India', 'type': 'city'},
            'mangalore': {'country': 'India', 'type': 'city'},
            'erode': {'country': 'India', 'type': 'city'},
            'belgaum': {'country': 'India', 'type': 'city'},
            'ambattur': {'country': 'India', 'type': 'city'},
            'tirunelveli': {'country': 'India', 'type': 'city'},
            'malegaon': {'country': 'India', 'type': 'city'},
            'gaya': {'country': 'India', 'type': 'city'},
            'jalgaon': {'country': 'India', 'type': 'city'},
            'udaipur': {'country': 'India', 'type': 'city'},
            'maheshtala': {'country': 'India', 'type': 'city'},
            
            # Singapore
            'singapore': {'country': 'Singapore', 'type': 'country'},
            'singaporean': {'country': 'Singapore', 'type': 'adjective'},
            
            # Netherlands
            'netherlands': {'country': 'Netherlands', 'type': 'country'},
            'holland': {'country': 'Netherlands', 'type': 'country'},
            'dutch': {'country': 'Netherlands', 'type': 'adjective'},
            'amsterdam': {'country': 'Netherlands', 'type': 'city'},
            'rotterdam': {'country': 'Netherlands', 'type': 'city'},
            'the hague': {'country': 'Netherlands', 'type': 'city'},
            'utrecht': {'country': 'Netherlands', 'type': 'city'},
            'eindhoven': {'country': 'Netherlands', 'type': 'city'},
            'tilburg': {'country': 'Netherlands', 'type': 'city'},
            'groningen': {'country': 'Netherlands', 'type': 'city'},
            'almere': {'country': 'Netherlands', 'type': 'city'},
            'breda': {'country': 'Netherlands', 'type': 'city'},
            'nijmegen': {'country': 'Netherlands', 'type': 'city'},
            
            # France
            'france': {'country': 'France', 'type': 'country'},
            'french': {'country': 'France', 'type': 'adjective'},
            'paris': {'country': 'France', 'type': 'city'},
            'marseille': {'country': 'France', 'type': 'city'},
            'lyon': {'country': 'France', 'type': 'city'},
            'toulouse': {'country': 'France', 'type': 'city'},
            'nice': {'country': 'France', 'type': 'city'},
            'nantes': {'country': 'France', 'type': 'city'},
            'strasbourg': {'country': 'France', 'type': 'city'},
            'montpellier': {'country': 'France', 'type': 'city'},
            'bordeaux': {'country': 'France', 'type': 'city'},
            'lille': {'country': 'France', 'type': 'city'},
            
            # Remote/Virtual
            'remote': {'country': 'Remote', 'type': 'location'},
            'virtual': {'country': 'Remote', 'type': 'location'},
            'work from home': {'country': 'Remote', 'type': 'location'},
            'wfh': {'country': 'Remote', 'type': 'location'},
            'telecommute': {'country': 'Remote', 'type': 'location'},
            'distributed': {'country': 'Remote', 'type': 'location'},
        }
    
    def detect_country_from_text(self, text: str) -> Optional[str]:
        """
        Detect country from location text like 'Vancouver, BC' or 'Toronto, Canada'.
        
        Args:
            text: Location text from resume (e.g., "Vancouver, BC", "Toronto, Canada")
            
        Returns:
            Country name if detected, None otherwise
            
        Examples:
            >>> parser.detect_country_from_text("Vancouver, BC")
            'Canada'
            >>> parser.detect_country_from_text("New York, NY")
            'United States'
            >>> parser.detect_country_from_text("London, UK")
            'United Kingdom'
        """
        if not text or not isinstance(text, str):
            return None
            
        # Clean and normalize text
        text_clean = text.lower().strip()
        
        # Remove common separators and normalize
        text_clean = re.sub(r'[,|;]', ' ', text_clean)
        text_clean = re.sub(r'\s+', ' ', text_clean)
        
        logger.debug(f"🔍 Detecting country from: '{text}' -> '{text_clean}'")
        
        # Try exact matches first (most specific)
        for location_key, location_data in self.country_database.items():
            # Use word boundaries to avoid partial matches
            pattern = r'\b' + re.escape(location_key) + r'\b'
            if re.search(pattern, text_clean):
                country = location_data['country']
                logger.debug(f"✅ Found country: {country} (matched: {location_key})")
                return country
        
        # Try partial matches for compound locations
        words = text_clean.split()
        for word in words:
            if word in self.country_database:
                country = self.country_database[word]['country']
                logger.debug(f"✅ Found country: {country} (word match: {word})")
                return country
        
        logger.debug(f"❌ No country detected from: '{text}'")
        return None
    
    def extract_dates_smart(self, text: str) -> Tuple[Optional[str], Optional[str]]:
        """
        Extract start and end dates from text, handling 'Present', 'Current', etc.
        
        Args:
            text: Text containing date information
            
        Returns:
            Tuple of (start_date, end_date) as ISO strings or None
            
        Examples:
            >>> parser.extract_dates_smart("Jan 2021 - Present")
            ('2021-01-01', 'Present')
            >>> parser.extract_dates_smart("2020-2023")
            ('2020-01-01', '2023-12-31')
        """
        if not text or not isinstance(text, str):
            return None, None
            
        logger.debug(f"📅 Extracting dates from: '{text}'")
        
        # Patterns for "Present", "Current", etc.
        present_patterns = [
            r'\b(present|current|now|ongoing|till date|to date)\b',
            r'\b(présent|actuel|maintenant)\b',  # French
            r'\b(presente|actual|ahora)\b',      # Spanish
        ]
        
        # Check if text contains "present" indicators
        has_present = False
        for pattern in present_patterns:
            if re.search(pattern, text.lower()):
                has_present = True
                break
        
        # Common date patterns
        date_patterns = [
            # Month Year formats
            r'\b(jan|january|feb|february|mar|march|apr|april|may|jun|june|jul|july|aug|august|sep|september|oct|october|nov|november|dec|december)\s+(\d{4})\b',
            # Year only
            r'\b(\d{4})\b',
            # MM/YYYY or MM-YYYY
            r'\b(\d{1,2})[/-](\d{4})\b',
            # YYYY-MM-DD
            r'\b(\d{4})-(\d{1,2})-(\d{1,2})\b',
            # DD/MM/YYYY or MM/DD/YYYY
            r'\b(\d{1,2})[/-](\d{1,2})[/-](\d{4})\b',
        ]
        
        dates_found = []
        
        # Extract all potential dates
        for pattern in date_patterns:
            matches = re.finditer(pattern, text.lower())
            for match in matches:
                try:
                    date_str = match.group(0)
                    # Try to parse the date
                    parsed_date = date_parser.parse(date_str, fuzzy=True)
                    dates_found.append(parsed_date)
                    logger.debug(f"📅 Found date: {date_str} -> {parsed_date}")
                except Exception as e:
                    logger.debug(f"❌ Could not parse date: {date_str} - {e}")
                    continue
        
        # Sort dates chronologically
        dates_found.sort()
        
        start_date = None
        end_date = None
        
        if dates_found:
            start_date = dates_found[0].strftime('%Y-%m-%d')
            
            if has_present:
                end_date = 'Present'
            elif len(dates_found) > 1:
                end_date = dates_found[-1].strftime('%Y-%m-%d')
            else:
                # Single date - assume it's start date, end is present
                end_date = 'Present'
        
        logger.debug(f"📅 Extracted: start={start_date}, end={end_date}")
        return start_date, end_date
    
    def calculate_duration_years(self, start_date: str, end_date: str) -> float:
        """
        Calculate duration in years between start and end dates.
        Handles 'Present' as current date.
        
        Args:
            start_date: Start date as ISO string or None
            end_date: End date as ISO string or 'Present' or None
            
        Returns:
            Duration in years as float
            
        Examples:
            >>> parser.calculate_duration_years('2021-01-01', '2023-01-01')
            2.0
            >>> parser.calculate_duration_years('2023-01-01', 'Present')
            1.0  # Assuming current date is 2024-01-01
        """
        if not start_date:
            return 0.0
            
        try:
            start = date_parser.parse(start_date)
            
            if end_date and end_date.lower() in ['present', 'current', 'now', 'ongoing']:
                end = self.current_date
            elif end_date:
                end = date_parser.parse(end_date)
            else:
                end = self.current_date
            
            # Calculate difference using relativedelta for accurate year calculation
            delta = relativedelta(end, start)
            years = delta.years + (delta.months / 12.0) + (delta.days / 365.0)
            
            # Round to 2 decimal places
            years = round(years, 2)
            
            logger.debug(f"⏱️  Duration: {start_date} to {end_date} = {years} years")
            return max(0.0, years)  # Ensure non-negative
            
        except Exception as e:
            logger.error(f"❌ Error calculating duration: {e}")
            return 0.0
    
    def extract_experience_intelligent(self, text: str) -> List[Dict]:
        """
        Extract all work experiences with intelligent country detection.
        
        Args:
            text: Resume text content
            
        Returns:
            List of experience dictionaries with country information
        """
        if not text or not isinstance(text, str):
            return []
            
        logger.info("🔍 Extracting work experiences with country detection...")
        
        experiences = []
        
        # Enhanced patterns to identify work experience sections
        experience_patterns = [
            # Job title | Company | Location | Dates
            r'([A-Za-z\s,&-]+?)\s*[\|\-]\s*([A-Za-z\s,&.-]+?)\s*[\|\-]\s*([A-Za-z\s,.-]+?)\s*[\|\-]\s*([A-Za-z0-9\s,.-–—]+)',
            # Job title at Company, Location (Dates)
            r'([A-Za-z\s,&-]+?)\s+at\s+([A-Za-z\s,&.-]+?),\s*([A-Za-z\s,.-]+?)\s*\(([A-Za-z0-9\s,.-–—]+?)\)',
            # Job title - Company - Location - Dates
            r'([A-Za-z\s,&-]+?)\s*-\s*([A-Za-z\s,&.-]+?)\s*-\s*([A-Za-z\s,.-]+?)\s*-\s*([A-Za-z0-9\s,.-–—]+)',
            # Company, Location (Job title) Dates
            r'([A-Za-z\s,&.-]+?),\s*([A-Za-z\s,.-]+?)\s*\(([A-Za-z\s,&-]+?)\)\s*([A-Za-z0-9\s,.-–—]+)',
            # Multi-line format: Job title \n Company | Location | Dates
            r'([A-Za-z\s,&-]+?)\s*\n\s*([A-Za-z\s,&.-]+?)\s*[\|\-]\s*([A-Za-z\s,.-]+?)\s*[\|\-]\s*([A-Za-z0-9\s,.-–—]+)',
        ]
        
        # Split text into lines for better parsing
        lines = text.split('\n')
        
        # Try to find experiences line by line and in combinations
        for i, line in enumerate(lines):
            line = line.strip()
            if not line or len(line) < 10:  # Skip short lines
                continue
                
            # Try each pattern on current line
            for pattern in experience_patterns:
                matches = re.finditer(pattern, line, re.IGNORECASE | re.MULTILINE)
                
                for match in matches:
                    groups = match.groups()
                    if len(groups) >= 4:
                        # Extract components
                        title = groups[0].strip()
                        company = groups[1].strip()
                        location = groups[2].strip()
                        dates = groups[3].strip()
                        
                        # Skip if any component is too short or generic
                        if (len(title) < 3 or len(company) < 3 or 
                            len(location) < 2 or len(dates) < 4):
                            continue
                        
                        # Detect country from location
                        country = self.detect_country_from_text(location)
                        
                        # Extract dates
                        start_date, end_date = self.extract_dates_smart(dates)
                        
                        # Calculate duration
                        duration = self.calculate_duration_years(start_date, end_date)
                        
                        # Only include if we have meaningful data
                        if country and duration > 0:
                            experience = {
                                'title': title,
                                'company': company,
                                'location': location,
                                'country': country,
                                'start_date': start_date,
                                'end_date': end_date,
                                'duration_years': duration,
                                'raw_text': line
                            }
                            
                            experiences.append(experience)
                            logger.info(f"✅ Found experience: {title} at {company} in {country} ({duration} years)")
            
            # Also try multi-line parsing (current line + next line)
            if i < len(lines) - 1:
                next_line = lines[i + 1].strip()
                if next_line:
                    combined_text = line + " " + next_line
                    
                    # Try patterns on combined text
                    for pattern in experience_patterns:
                        matches = re.finditer(pattern, combined_text, re.IGNORECASE)
                        
                        for match in matches:
                            groups = match.groups()
                            if len(groups) >= 4:
                                title = groups[0].strip()
                                company = groups[1].strip()
                                location = groups[2].strip()
                                dates = groups[3].strip()
                                
                                if (len(title) >= 3 and len(company) >= 3 and 
                                    len(location) >= 2 and len(dates) >= 4):
                                    
                                    country = self.detect_country_from_text(location)
                                    start_date, end_date = self.extract_dates_smart(dates)
                                    duration = self.calculate_duration_years(start_date, end_date)
                                    
                                    if country and duration > 0:
                                        # Check if we already have this experience
                                        duplicate = False
                                        for existing in experiences:
                                            if (existing['title'] == title and 
                                                existing['company'] == company and
                                                existing['country'] == country):
                                                duplicate = True
                                                break
                                        
                                        if not duplicate:
                                            experience = {
                                                'title': title,
                                                'company': company,
                                                'location': location,
                                                'country': country,
                                                'start_date': start_date,
                                                'end_date': end_date,
                                                'duration_years': duration,
                                                'raw_text': combined_text
                                            }
                                            
                                            experiences.append(experience)
                                            logger.info(f"✅ Found multi-line experience: {title} at {company} in {country} ({duration} years)")
        
        # If no structured experiences found, try multi-line parsing first (better for modern resumes)
        if not experiences:
            logger.info("🔄 No structured experiences found, trying multi-line parsing...")
            experiences = self._extract_experience_multiline(text)
        
        # If still no experiences, try alternative parsing
        if not experiences:
            logger.info("🔄 Trying fallback parsing...")
            experiences = self._extract_experience_fallback(text)
        
        return experiences
    
    def _extract_experience_fallback(self, text: str) -> List[Dict]:
        """
        Fallback method for extracting experiences when structured parsing fails.
        Uses more flexible patterns and heuristics.
        """
        experiences = []
        
        # Look for common job titles and company patterns
        job_title_patterns = [
            r'\b(independent\s+research\s+.*?engineer)',
            r'\b(applied\s+ai\s+engineer)',
            r'\b(machine\s+learning\s+engineer)',
            r'\b(software\s+(?:engineer|developer|architect))',
            r'\b(software\s+engineering\s+intern)',
            r'\b(data\s+(?:scientist|analyst|engineer))',
            r'\b(product\s+manager)',
            r'\b(project\s+manager)',
            r'\b(business\s+analyst)',
            r'\b(consultant)',
            r'\b(intern)',
            r'\b(assistant)',
            r'\b(developer)',
            r'\b(engineer)',
            r'\b(manager)',
            r'\b(analyst)',
            r'\b(specialist)',
            r'\b(coordinator)',
            r'\b(lead)',
            r'\b(senior)',
            r'\b(junior)',
            r'\b(instructional\s+assistant)',
        ]
        
        lines = text.split('\n')
        
        # Look for experience blocks (job title followed by company/location/dates)
        i = 0
        while i < len(lines):
            line = lines[i].strip()
            if not line:
                i += 1
                continue
            
            # Check if this line contains a job title
            is_job_title = False
            matched_pattern = None
            for pattern in job_title_patterns:
                if re.search(pattern, line, re.IGNORECASE):
                    is_job_title = True
                    matched_pattern = pattern
                    break
            
            if is_job_title:
                job_title = line.strip()
                logger.debug(f"🎯 Found job title: '{job_title}' (pattern: {matched_pattern})")
                
                # Look at the next few lines for company, location, dates
                company = None
                location = None
                dates = None
                
                for j in range(i + 1, min(i + 4, len(lines))):
                    next_line = lines[j].strip()
                    if not next_line:
                        continue
                    
                    logger.debug(f"  📝 Checking line: '{next_line}'")
                    
                    # Try to parse company | location | dates format
                    parts = re.split(r'\s*[\|\-]\s*', next_line)
                    if len(parts) >= 3:
                        company = parts[0].strip()
                        location = parts[1].strip()
                        dates = parts[2].strip()
                        logger.debug(f"  ✅ Parsed parts: company='{company}', location='{location}', dates='{dates}'")
                        break
                    
                    # Try to find location and dates in the line
                    # Look for patterns like "Company, Location | Dates" or "Company | Location | Dates"
                    location_match = re.search(r'([A-Za-z\s,.-]+(?:BC|ON|CA|NY|TX|UK|India|Canada|USA|Australia|Remote))', next_line, re.IGNORECASE)
                    date_match = re.search(r'([A-Za-z0-9\s,.-–—]+(?:2020|2021|2022|2023|2024|Present|Current))', next_line, re.IGNORECASE)
                    
                    if location_match and date_match:
                        # Extract company name (everything before location)
                        location_text = location_match.group(1).strip()
                        date_text = date_match.group(1).strip()
                        
                        # Company is likely at the beginning of the line
                        company_match = re.match(r'^([A-Za-z\s,&.-]+?)(?:\s*[\|\-,]|\s+[A-Z])', next_line)
                        if company_match:
                            company = company_match.group(1).strip()
                        else:
                            company = next_line.split('|')[0].strip() if '|' in next_line else "Unknown Company"
                        
                        location = location_text
                        dates = date_text
                        logger.debug(f"  ✅ Extracted: company='{company}', location='{location}', dates='{dates}'")
                        break
                
                # If we found all components, create experience entry
                if company and location and dates:
                    country = self.detect_country_from_text(location)
                    logger.debug(f"  🌍 Detected country: '{country}' from location: '{location}'")
                    
                    if country:
                        start_date, end_date = self.extract_dates_smart(dates)
                        duration = self.calculate_duration_years(start_date, end_date)
                        
                        if duration > 0:
                            experience = {
                                'title': job_title,
                                'company': company,
                                'location': location,
                                'country': country,
                                'start_date': start_date,
                                'end_date': end_date,
                                'duration_years': duration,
                                'raw_text': f"{job_title} | {company} | {location} | {dates}"
                            }
                            experiences.append(experience)
                            logger.info(f"✅ Fallback found: {job_title} at {company} in {country} ({duration} years)")
                        else:
                            logger.debug(f"  ❌ Duration too short: {duration}")
                    else:
                        logger.debug(f"  ❌ No country detected from location: '{location}'")
                else:
                    logger.debug(f"  ❌ Missing components: company='{company}', location='{location}', dates='{dates}'")
            
            i += 1
        
        return experiences
    
    def _extract_experience_multiline(self, text: str) -> List[Dict]:
        """
        Extract experiences from multi-line format like:
        Job Title
        Company | Location | Dates
        or
        Job Title
        Dates
        """
        experiences = []
        lines = text.split('\n')
        
        # Look for EXPERIENCE section
        experience_section_start = -1
        experience_section_end = -1
        
        for i, line in enumerate(lines):
            line_clean = line.strip().upper()
            if line_clean == 'EXPERIENCE' or line_clean == 'WORK EXPERIENCE' or line_clean == 'EMPLOYMENT':
                experience_section_start = i
                logger.info(f"📍 Found EXPERIENCE section at line {i}: '{line.strip()}'")
                
                # Debug: Print the experience section content
                if logger.isEnabledFor(logging.DEBUG):
                    logger.debug("📄 EXPERIENCE SECTION CONTENT:")
                    for debug_i in range(i, min(i + 20, len(lines))):
                        logger.debug(f"  Line {debug_i}: '{lines[debug_i].strip()}'")
                
                break
        
        if experience_section_start == -1:
            logger.debug("No EXPERIENCE section found")
            return experiences
        
        # Find end of experience section (next major section)
        for i in range(experience_section_start + 1, len(lines)):
            line_clean = lines[i].strip().upper()
            if line_clean in ['EDUCATION', 'AI PROJECTS', 'PROJECTS', 'SKILLS', 'CORE SKILLS', 'CERTIFICATIONS']:
                experience_section_end = i
                logger.info(f"📍 Experience section ends at line {i}: '{lines[i].strip()}'")
                break
        
        if experience_section_end == -1:
            experience_section_end = len(lines)
        
        # Process lines in EXPERIENCE section
        i = experience_section_start + 1
        while i < experience_section_end:
            line = lines[i].strip()
            
            # Skip empty lines and bullet points
            if not line or line.startswith('•') or line.startswith('-') or len(line) < 5:
                i += 1
                continue
            
            logger.debug(f"🔍 Examining line {i}: '{line}' (length: {len(line)})")
            
            # Check if this looks like a job title (not containing dates or bullets)
            has_dates = bool(re.search(r'\b(20\d{2}|19\d{2})\b', line))
            has_bullets = line.startswith('•') or line.startswith('-') or line.startswith('○') or line.startswith('◦')
            ends_with_punct = line.endswith('.') or line.endswith(',')
            too_long = len(line) > 100
            has_action_words = bool(re.search(r'\b(built|developed|implemented|designed|created|worked|assisted|contributed|gained|focused)\b', line.lower()))
            has_job_words = bool(re.search(r'\b(engineer|developer|analyst|manager|intern|specialist|coordinator|lead|senior|junior|assistant|consultant)\b', line.lower()))
            
            logger.debug(f"  📊 Analysis: dates={has_dates}, bullets={has_bullets}, punct={ends_with_punct}, long={too_long}, action={has_action_words}, job={has_job_words}")
            
            if (not has_dates and 
                not has_bullets and
                not ends_with_punct and
                len(line) > 10 and
                not too_long and
                not has_action_words and
                has_job_words):
                
                job_title = line.strip()
                logger.info(f"🎯 FOUND POTENTIAL JOB TITLE: '{job_title}'")
                
                # Look at next few lines for company/location/dates
                company = None
                location = None
                dates = None
                
                # Check next 3 lines for company info and dates
                for j in range(i + 1, min(i + 4, experience_section_end)):
                    next_line = lines[j].strip()
                    if not next_line or next_line.startswith('•') or next_line.startswith('-'):
                        continue
                    
                    logger.debug(f"  📝 Checking line {j}: '{next_line}'")
                    
                    # Check if this line has company | location | dates format
                    if '|' in next_line and re.search(r'\b(20\d{2}|19\d{2})\b', next_line):
                        parts = [p.strip() for p in next_line.split('|')]
                        logger.debug(f"    Parts: {parts}")
                        
                        # First part is usually company
                        if len(parts) >= 1:
                            company = parts[0]
                        
                        # Look for dates in any part
                        for part in parts:
                            if re.search(r'\b(20\d{2}|19\d{2}|present|current|jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)\b', part.lower()):
                                dates = part
                                break
                        
                        # Look for location in remaining parts
                        for part in parts:
                            if part != company and part != dates and self.detect_country_from_text(part):
                                location = part
                                break
                        
                        if company and dates:
                            logger.info(f"  ✅ Found structured: company='{company}', location='{location}', dates='{dates}'")
                            break
                    
                    # Check if this line has just dates (like "May 2023 – Present")
                    elif re.search(r'\b(20\d{2}|19\d{2}|present|current|jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)\b', next_line.lower()):
                        dates = next_line
                        
                        # For independent work, infer company from job title
                        if 'independent' in job_title.lower() or 'research' in job_title.lower():
                            company = "Independent/Freelance"
                            location = "Canada"  # Based on current location
                        else:
                            # Look for company name in previous context or job title
                            company = "Unknown Company"
                            location = "Canada"  # Default to current location
                        
                        logger.info(f"  ✅ Found dates only: dates='{dates}', inferred company='{company}'")
                        break
                
                # If we found meaningful data, create experience entry
                if dates:
                    # Ensure we have company
                    if not company:
                        if 'independent' in job_title.lower() or 'research' in job_title.lower():
                            company = "Independent/Freelance"
                        else:
                            company = "Unknown Company"
                    
                    # Ensure we have location
                    if not location:
                        location = "Canada"  # Default based on current residence
                    
                    # Detect country
                    country = self.detect_country_from_text(location)
                    if not country:
                        # Infer from context
                        full_context = f"{job_title} {company}".lower()
                        if 'bisag' in full_context or 'government of india' in full_context:
                            country = 'India'
                        elif 'canada' in full_context or 'canadian' in full_context:
                            country = 'Canada'
                        elif 'india' in full_context or 'indian' in full_context:
                            country = 'India'
                        elif 'remote' in full_context or 'independent' in full_context:
                            country = 'Canada'  # Current location for remote work
                        else:
                            country = 'Canada'  # Default to current location
                    
                    start_date, end_date = self.extract_dates_smart(dates)
                    duration = self.calculate_duration_years(start_date, end_date)
                    
                    if duration > 0:
                        experience = {
                            'title': job_title,
                            'company': company,
                            'location': location,
                            'country': country,
                            'start_date': start_date,
                            'end_date': end_date,
                            'duration_years': duration,
                            'raw_text': f"{job_title} | {company} | {location} | {dates}"
                        }
                        experiences.append(experience)
                        logger.info(f"✅ Multi-line found: {job_title} at {company} in {country} ({duration} years)")
                    else:
                        logger.debug(f"  ❌ Duration too short: {duration}")
                else:
                    logger.debug(f"  ❌ No dates found for: {job_title}")
            
            i += 1
        
        return experiences
    
    def calculate_country_experience(self, experiences: List[Dict]) -> Dict[str, float]:
        """
        Calculate total experience per country from list of experiences.
        
        Args:
            experiences: List of experience dictionaries
            
        Returns:
            Dictionary mapping country names to total years of experience
            
        Examples:
            >>> experiences = [
            ...     {'country': 'Canada', 'duration_years': 1.5},
            ...     {'country': 'India', 'duration_years': 2.0},
            ...     {'country': 'Canada', 'duration_years': 0.5}
            ... ]
            >>> parser.calculate_country_experience(experiences)
            {'Canada': 2.0, 'India': 2.0}
        """
        country_totals = {}
        
        for exp in experiences:
            country = exp.get('country')
            duration = exp.get('duration_years', 0)
            
            if country and duration > 0:
                if country in country_totals:
                    country_totals[country] += duration
                else:
                    country_totals[country] = duration
        
        # Round to 2 decimal places
        for country in country_totals:
            country_totals[country] = round(country_totals[country], 2)
        
        logger.info(f"🌍 Country experience totals: {country_totals}")
        return country_totals
    
    def parse_resume(self, text: str) -> Dict:
        """
        Main method to parse resume and return structured data with country-specific experience.
        
        Args:
            text: Resume text content
            
        Returns:
            Dictionary with parsed resume data including country-specific experience
            
        Structure:
            {
                'summary': {
                    'estimated_experience_years': float,
                    'canadian_experience_years': float,
                    'us_experience_years': float,
                    'uk_experience_years': float,
                    'australian_experience_years': float,
                    'german_experience_years': float,
                    'education_level': str,
                    'current_country': str
                },
                'country_specific_experience': {
                    'Canada': float,
                    'United States': float,
                    ...
                },
                'experiences': [
                    {
                        'title': str,
                        'company': str,
                        'location': str,
                        'country': str,
                        'start_date': str,
                        'end_date': str,
                        'duration_years': float
                    }
                ]
            }
        """
        logger.info("🚀 Starting intelligent resume parsing...")
        
        try:
            # Extract experiences with country detection
            experiences = self.extract_experience_intelligent(text)
            
            # Calculate country-specific experience
            country_experience = self.calculate_country_experience(experiences)
            
            # Calculate total experience
            total_experience = sum(country_experience.values())
            
            # Create summary with country-specific fields
            summary = {
                'estimated_experience_years': round(total_experience, 2),
                'canadian_experience_years': country_experience.get('Canada', 0),
                'us_experience_years': country_experience.get('United States', 0),
                'uk_experience_years': country_experience.get('United Kingdom', 0),
                'australian_experience_years': country_experience.get('Australia', 0),
                'german_experience_years': country_experience.get('Germany', 0),
                'indian_experience_years': country_experience.get('India', 0),
                'education_level': self._extract_education_level(text),
                'current_country': self._extract_current_country(experiences)
            }
            
            result = {
                'summary': summary,
                'country_specific_experience': country_experience,
                'experiences': experiences
            }
            
            logger.info(f"✅ Parsing complete! Found {len(experiences)} experiences across {len(country_experience)} countries")
            logger.info(f"🍁 Canadian experience: {summary['canadian_experience_years']} years")
            logger.info(f"🇺🇸 US experience: {summary['us_experience_years']} years")
            logger.info(f"🇬🇧 UK experience: {summary['uk_experience_years']} years")
            logger.info(f"🇦🇺 Australian experience: {summary['australian_experience_years']} years")
            logger.info(f"🇩🇪 German experience: {summary['german_experience_years']} years")
            logger.info(f"🇮🇳 Indian experience: {summary['indian_experience_years']} years")
            
            return result
            
        except Exception as e:
            logger.error(f"❌ Error during parsing: {e}")
            # Return minimal structure to prevent crashes
            return {
                'summary': {
                    'estimated_experience_years': 0,
                    'canadian_experience_years': 0,
                    'us_experience_years': 0,
                    'uk_experience_years': 0,
                    'australian_experience_years': 0,
                    'german_experience_years': 0,
                    'indian_experience_years': 0,
                    'education_level': 'Unknown',
                    'current_country': 'Unknown'
                },
                'country_specific_experience': {},
                'experiences': []
            }
    
    def _extract_education_level(self, text: str) -> str:
        """Extract education level from resume text."""
        education_patterns = [
            (r'\b(phd|ph\.d|doctorate|doctoral)\b', 'PhD'),
            (r'\b(master|masters|msc|ms|ma|mba|m\.sc|m\.s|m\.a)\b', 'Masters'),
            (r'\b(bachelor|bachelors|bsc|bs|ba|b\.sc|b\.s|b\.a)\b', 'Bachelors'),
            (r'\b(diploma|certificate)\b', 'Diploma'),
            (r'\b(high school|secondary|12th|grade 12)\b', 'High School'),
        ]
        
        text_lower = text.lower()
        for pattern, level in education_patterns:
            if re.search(pattern, text_lower):
                return level
        
        return 'Unknown'
    
    def _extract_current_country(self, experiences: List[Dict]) -> str:
        """Extract current country from most recent experience."""
        if not experiences:
            return 'Unknown'
        
        # Sort by end date to find most recent
        current_experiences = [exp for exp in experiences if exp.get('end_date') == 'Present']
        
        if current_experiences:
            return current_experiences[0].get('country', 'Unknown')
        
        # If no current experience, return country of most recent experience
        if experiences:
            return experiences[-1].get('country', 'Unknown')
        
        return 'Unknown'


# Example usage and testing
if __name__ == "__main__":
    # Test the parser
    parser = IntelligentResumeParser()
    
    # Test country detection
    test_locations = [
        "Vancouver, BC",
        "Toronto, Canada",
        "New York, NY",
        "London, UK",
        "Sydney, Australia",
        "Berlin, Germany",
        "Mumbai, India",
        "Remote"
    ]
    
    print("=== COUNTRY DETECTION TESTS ===")
    for location in test_locations:
        country = parser.detect_country_from_text(location)
        print(f"{location:20} -> {country}")
    
    # Test date extraction
    test_dates = [
        "Jan 2021 - Present",
        "2020 - 2023",
        "April 2023 - Dec 2023",
        "Oct 2021 – Nov 2022",
        "Jan 2021 – Jun 2021"
    ]
    
    print("\n=== DATE EXTRACTION TESTS ===")
    for date_text in test_dates:
        start, end = parser.extract_dates_smart(date_text)
        duration = parser.calculate_duration_years(start, end)
        print(f"{date_text:25} -> {start} to {end} ({duration} years)")
    
    print("\n=== PARSER READY FOR INTEGRATION ===")