"""
Test script for date parsing functionality in resume parser
"""

import re
from datetime import datetime


def test_date_parsing():
    """Test the enhanced date parsing logic."""
    
    # Sample resume text with various date formats
    sample_text = """
    Senior Software Engineer
    Tech Corp Inc.
    Jan 2020 - Present
    - Led development of microservices architecture
    
    Software Engineer
    StartupXYZ
    Jun 2016 - Dec 2019
    - Developed React-based web applications
    
    Junior Developer
    CodeCorp
    2014 - 2016
    - Built web applications
    
    Intern
    TechStart
    May 2013 to Aug 2013
    - Summer internship program
    """
    
    current_date = datetime.now()
    total_months = 0
    
    # Enhanced date patterns
    date_patterns = [
        # "Jan 2020 - Present", "January 2020 - Current"
        r'(?P<start_month>Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (?P<start_year>\d{4})\s*[-–—]\s*(?P<end>Present|Current)',
        # "Jan 2020 - Dec 2022"
        r'(?P<start_month>Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (?P<start_year>\d{4})\s*[-–—]\s*(?P<end_month>Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (?P<end_year>\d{4})',
        # "2020 - Present", "2020 - Current"
        r'(?P<start_year>\d{4})\s*[-–—]\s*(?P<end>Present|Current)',
        # "2020 - 2022"
        r'(?P<start_year>\d{4})\s*[-–—]\s*(?P<end_year>\d{4})',
        # "Jan 2020 to Present"
        r'(?P<start_month>Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (?P<start_year>\d{4})\s*(?:to|until)\s*(?P<end>Present|Current)',
        # "Jan 2020 to Dec 2022"
        r'(?P<start_month>Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (?P<start_year>\d{4})\s*(?:to|until)\s*(?P<end_month>Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (?P<end_year>\d{4})'
    ]
    
    # Month name to number mapping
    month_map = {
        'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6,
        'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12
    }
    
    print("Testing Date Parsing Logic")
    print("=" * 50)
    
    job_experiences = []
    
    for pattern in date_patterns:
        matches = re.finditer(pattern, sample_text, re.IGNORECASE)
        
        for match in matches:
            try:
                groups = match.groupdict()
                print(f"\nFound match: {match.group(0)}")
                print(f"Groups: {groups}")
                
                # Parse start date
                start_year = int(groups['start_year'])
                start_month = 1  # Default to January
                
                if 'start_month' in groups and groups['start_month']:
                    start_month = month_map.get(groups['start_month'].lower()[:3], 1)
                
                start_date = datetime(start_year, start_month, 1)
                
                # Parse end date
                if 'end' in groups and groups['end'] and groups['end'].lower() in ['present', 'current']:
                    end_date = current_date
                    end_str = groups['end']
                else:
                    end_year = int(groups.get('end_year', start_year))
                    end_month = 12  # Default to December
                    
                    if 'end_month' in groups and groups['end_month']:
                        end_month = month_map.get(groups['end_month'].lower()[:3], 12)
                    
                    end_date = datetime(end_year, end_month, 1)
                    end_str = f"{end_month}/{end_year}"
                
                # Calculate months of experience for this job
                if end_date > start_date:
                    months_diff = (end_date.year - start_date.year) * 12 + (end_date.month - start_date.month)
                    total_months += months_diff
                    
                    years_diff = round(months_diff / 12, 1)
                    
                    job_experiences.append({
                        'duration_text': match.group(0),
                        'start_date': start_date,
                        'end_date': end_date,
                        'months': months_diff,
                        'years': years_diff
                    })
                    
                    print(f"Start: {start_date.strftime('%B %Y')}")
                    print(f"End: {end_date.strftime('%B %Y') if 'end' not in groups or not groups['end'] else groups['end']}")
                    print(f"Duration: {months_diff} months ({years_diff} years)")
                    
            except (ValueError, KeyError) as e:
                print(f"Error parsing date: {e}")
                continue
    
    # Convert total months to years
    total_years = round(total_months / 12, 1)
    
    print(f"\n" + "=" * 50)
    print(f"SUMMARY:")
    print(f"Total jobs found: {len(job_experiences)}")
    print(f"Total months of experience: {total_months}")
    print(f"Total years of experience: {total_years}")
    
    print(f"\nJob breakdown:")
    for i, job in enumerate(job_experiences, 1):
        print(f"{i}. {job['duration_text']} → {job['years']} years")


if __name__ == "__main__":
    test_date_parsing()