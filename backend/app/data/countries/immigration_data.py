"""
SkillPort AI - Comprehensive Immigration Database

This module contains detailed immigration information for major destination countries,
including visa programs, points systems, occupation demand, and processing details.

Data is based on official government sources and updated as of 2025.
"""

COUNTRY_IMMIGRATION_DATA = {
    "Canada": {
        "programs": {
            "Express Entry": {
                "description": "Points-based system for skilled workers through Federal Skilled Worker, Canadian Experience Class, and Federal Skilled Trades programs",
                "processing_time": "6 months",
                "min_crs_score": 480,
                "key_factors": ["Age", "Education", "Work Experience", "Language Proficiency", "Adaptability"],
                "required_docs": [
                    "Language test results (IELTS/CELPIP for English, TEF for French)",
                    "Educational Credential Assessment (ECA)",
                    "Reference letters from employers",
                    "Police clearance certificates",
                    "Medical examination",
                    "Proof of funds",
                    "Valid passport"
                ],
                "occupation_demand": {
                    "Software Engineer": {
                        "demand": "very_high",
                        "noc_code": "21232",
                        "points_boost": 50,
                        "avg_salary_cad": 95000,
                        "job_outlook": "Excellent",
                        "description": "Design, develop, and maintain software applications"
                    },
                    "Data Scientist": {
                        "demand": "very_high",
                        "noc_code": "21211",
                        "points_boost": 50,
                        "avg_salary_cad": 105000,
                        "job_outlook": "Excellent",
                        "description": "Analyze complex data using statistical methods and ML"
                    },
                    "Registered Nurse": {
                        "demand": "critical",
                        "noc_code": "31301",
                        "points_boost": 75,
                        "avg_salary_cad": 78000,
                        "job_outlook": "Excellent",
                        "description": "Provide direct patient care in healthcare settings"
                    },
                    "Accountant": {
                        "demand": "medium",
                        "noc_code": "11100",
                        "points_boost": 25,
                        "avg_salary_cad": 72000,
                        "job_outlook": "Good",
                        "description": "Prepare financial statements and tax returns"
                    },
                    "Civil Engineer": {
                        "demand": "high",
                        "noc_code": "21300",
                        "points_boost": 40,
                        "avg_salary_cad": 85000,
                        "job_outlook": "Very Good",
                        "description": "Design and oversee infrastructure projects"
                    },
                    "Web Developer": {
                        "demand": "high",
                        "noc_code": "21234",
                        "points_boost": 45,
                        "avg_salary_cad": 78000,
                        "job_outlook": "Very Good",
                        "description": "Create and maintain websites and web applications"
                    },
                    "Project Manager": {
                        "demand": "medium",
                        "noc_code": "10029",
                        "points_boost": 30,
                        "avg_salary_cad": 95000,
                        "job_outlook": "Good",
                        "description": "Plan and oversee project execution and delivery"
                    },
                    "Electrical Engineer": {
                        "demand": "high",
                        "noc_code": "21310",
                        "points_boost": 40,
                        "avg_salary_cad": 88000,
                        "job_outlook": "Very Good",
                        "description": "Design electrical systems and equipment"
                    },
                    "Database Administrator": {
                        "demand": "high",
                        "noc_code": "21223",
                        "points_boost": 45,
                        "avg_salary_cad": 90000,
                        "job_outlook": "Very Good",
                        "description": "Manage and maintain database systems"
                    },
                    "Mechanical Engineer": {
                        "demand": "medium",
                        "noc_code": "21301",
                        "points_boost": 35,
                        "avg_salary_cad": 82000,
                        "job_outlook": "Good",
                        "description": "Design mechanical systems and machinery"
                    },
                    "DevOps Engineer": {
                        "demand": "very_high",
                        "noc_code": "21230",
                        "points_boost": 50,
                        "avg_salary_cad": 98000,
                        "job_outlook": "Excellent",
                        "description": "Automate deployment and infrastructure management"
                    },
                    "UX Designer": {
                        "demand": "medium",
                        "noc_code": "21233",
                        "points_boost": 30,
                        "avg_salary_cad": 75000,
                        "job_outlook": "Good",
                        "description": "Design user interfaces and experiences"
                    },
                    "Pharmacist": {
                        "demand": "high",
                        "noc_code": "31120",
                        "points_boost": 45,
                        "avg_salary_cad": 92000,
                        "job_outlook": "Very Good",
                        "description": "Dispense medications and provide pharmaceutical care"
                    },
                    "Marketing Manager": {
                        "demand": "medium",
                        "noc_code": "10022",
                        "points_boost": 25,
                        "avg_salary_cad": 85000,
                        "job_outlook": "Good",
                        "description": "Develop and execute marketing strategies"
                    },
                    "Human Resources Manager": {
                        "demand": "medium",
                        "noc_code": "10011",
                        "points_boost": 25,
                        "avg_salary_cad": 80000,
                        "job_outlook": "Good",
                        "description": "Manage HR operations and employee relations"
                    }
                }
            },
            "Provincial Nominee Program": {
                "description": "Province-specific immigration pathways with lower CRS requirements. Nomination adds 600 points to Express Entry score",
                "processing_time": "12-18 months",
                "advantage": "Lower CRS requirements with provincial nomination (+600 points)",
                "popular_provinces": {
                    "Ontario": "Tech workers, healthcare professionals",
                    "British Columbia": "Tech workers, skilled trades",
                    "Alberta": "Energy sector, healthcare",
                    "Saskatchewan": "Agriculture, manufacturing",
                    "Manitoba": "Various in-demand occupations"
                }
            }
        },
        "points_calculator": {
            "age": {
                "18-35": 110,
                "36": 105,
                "37": 100,
                "38": 95,
                "39": 90,
                "40": 85,
                "41": 80,
                "42": 75,
                "43": 70,
                "44": 60,
                "45+": 0
            },
            "education": {
                "PhD": 150,
                "Masters": 135,
                "Two or more degrees": 128,
                "Bachelors": 120,
                "Three-year diploma": 90,
                "Two-year diploma": 85,
                "One-year diploma": 70,
                "High school": 30
            },
            "experience_canada": {
                "1": 40,
                "2": 53,
                "3": 64,
                "4": 72,
                "5+": 80
            },
            "experience_foreign": {
                "1": 25,
                "2": 31,
                "3": 38,
                "4": 44,
                "5+": 50
            },
            "language_first": {
                "CLB_10": 136,
                "CLB_9": 124,
                "CLB_8": 105,
                "CLB_7": 84,
                "CLB_6": 67,
                "CLB_5": 32,
                "CLB_4": 6
            },
            "language_second": {
                "CLB_9+": 24,
                "CLB_7-8": 16,
                "CLB_5-6": 8
            }
        },
        "language_requirement": {
            "minimum": "CLB 7",
            "recommended": "CLB 9",
            "test_options": ["IELTS", "CELPIP", "TEF Canada (French)"]
        },
        "advantages": [
            "High quality of life and safety",
            "Universal healthcare system",
            "Path to citizenship in 3 years",
            "Strong economy and job market",
            "Multicultural and welcoming society",
            "Excellent public education system",
            "Comprehensive social safety net",
            "Beautiful natural landscapes"
        ],
        "challenges": [
            "Cold climate in many regions (-20°C to -40°C in winter)",
            "Competitive job market in Toronto and Vancouver",
            "High cost of living in major cities",
            "Geographic distance from other countries",
            "French language requirement in Quebec",
            "Long winters can be difficult for newcomers"
        ],
        "avg_processing_time_months": 6,
        "success_rate": 0.75,
        "cost_estimate_usd": 2500,
        "settlement_funds_required_usd": 13310,
        "family_friendly": True,
        "pathway_to_citizenship": "3 years",
        "popular_cities": ["Toronto", "Vancouver", "Montreal", "Calgary", "Ottawa", "Edmonton"]
    },

    "Australia": {
        "programs": {
            "Skilled Independent Visa (Subclass 189)": {
                "description": "Points-based permanent residence visa for skilled workers without sponsorship",
                "processing_time": "8-12 months",
                "min_points_score": 65,
                "competitive_score": 80,
                "key_factors": ["Age", "English Proficiency", "Skilled Employment", "Education", "Australian Study"],
                "required_docs": [
                    "Skills assessment from relevant authority",
                    "English language test (IELTS/PTE/TOEFL)",
                    "Educational qualifications",
                    "Employment references",
                    "Police clearance",
                    "Health examination",
                    "Expression of Interest (EOI)"
                ],
                "occupation_demand": {
                    "Software Engineer": {
                        "demand": "very_high",
                        "anzsco_code": "261313",
                        "points_boost": 20,
                        "avg_salary_aud": 110000,
                        "job_outlook": "Excellent",
                        "description": "Design and develop software solutions"
                    },
                    "Registered Nurse": {
                        "demand": "critical",
                        "anzsco_code": "254411",
                        "points_boost": 25,
                        "avg_salary_aud": 75000,
                        "job_outlook": "Excellent",
                        "description": "Provide nursing care in healthcare facilities"
                    },
                    "Civil Engineer": {
                        "demand": "high",
                        "anzsco_code": "233211",
                        "points_boost": 20,
                        "avg_salary_aud": 95000,
                        "job_outlook": "Very Good",
                        "description": "Plan and design civil engineering projects"
                    },
                    "Accountant": {
                        "demand": "medium",
                        "anzsco_code": "221111",
                        "points_boost": 10,
                        "avg_salary_aud": 78000,
                        "job_outlook": "Good",
                        "description": "Prepare financial reports and tax returns"
                    },
                    "Mechanical Engineer": {
                        "demand": "high",
                        "anzsco_code": "233512",
                        "points_boost": 15,
                        "avg_salary_aud": 92000,
                        "job_outlook": "Very Good",
                        "description": "Design mechanical systems and equipment"
                    },
                    "ICT Business Analyst": {
                        "demand": "high",
                        "anzsco_code": "261111",
                        "points_boost": 20,
                        "avg_salary_aud": 98000,
                        "job_outlook": "Very Good",
                        "description": "Analyze business requirements for IT solutions"
                    },
                    "Database Administrator": {
                        "demand": "high",
                        "anzsco_code": "262111",
                        "points_boost": 20,
                        "avg_salary_aud": 100000,
                        "job_outlook": "Very Good",
                        "description": "Design and administer database systems"
                    },
                    "Chef": {
                        "demand": "medium",
                        "anzsco_code": "351311",
                        "points_boost": 10,
                        "avg_salary_aud": 58000,
                        "job_outlook": "Good",
                        "description": "Plan and prepare meals in restaurants"
                    },
                    "Electrical Engineer": {
                        "demand": "high",
                        "anzsco_code": "233311",
                        "points_boost": 15,
                        "avg_salary_aud": 96000,
                        "job_outlook": "Very Good",
                        "description": "Design electrical systems and equipment"
                    },
                    "Physiotherapist": {
                        "demand": "high",
                        "anzsco_code": "252511",
                        "points_boost": 15,
                        "avg_salary_aud": 82000,
                        "job_outlook": "Very Good",
                        "description": "Treat physical injuries and movement disorders"
                    },
                    "Developer Programmer": {
                        "demand": "very_high",
                        "anzsco_code": "261312",
                        "points_boost": 20,
                        "avg_salary_aud": 105000,
                        "job_outlook": "Excellent",
                        "description": "Develop and maintain software applications"
                    },
                    "Medical Practitioner": {
                        "demand": "critical",
                        "anzsco_code": "253111",
                        "points_boost": 25,
                        "avg_salary_aud": 150000,
                        "job_outlook": "Excellent",
                        "description": "Diagnose and treat medical conditions"
                    },
                    "Construction Project Manager": {
                        "demand": "high",
                        "anzsco_code": "133111",
                        "points_boost": 15,
                        "avg_salary_aud": 120000,
                        "job_outlook": "Very Good",
                        "description": "Manage construction projects"
                    },
                    "Secondary School Teacher": {
                        "demand": "medium",
                        "anzsco_code": "241411",
                        "points_boost": 10,
                        "avg_salary_aud": 75000,
                        "job_outlook": "Good",
                        "description": "Teach secondary school students"
                    },
                    "Telecommunications Engineer": {
                        "demand": "medium",
                        "anzsco_code": "263311",
                        "points_boost": 15,
                        "avg_salary_aud": 94000,
                        "job_outlook": "Good",
                        "description": "Design telecommunications networks"
                    }
                }
            },
            "Skilled Nominated Visa (Subclass 190)": {
                "description": "State-nominated permanent residence visa with additional 5 points",
                "processing_time": "8-12 months",
                "advantage": "Additional 5 points for state nomination"
            }
        },
        "points_calculator": {
            "age": {
                "18-24": 25,
                "25-32": 30,
                "33-39": 25,
                "40-44": 15,
                "45+": 0
            },
            "english": {
                "Superior (IELTS 8+)": 20,
                "Proficient (IELTS 7+)": 10,
                "Competent (IELTS 6+)": 0
            },
            "skilled_employment_australia": {
                "1-2": 5,
                "3-4": 10,
                "5-7": 15,
                "8+": 20
            },
            "skilled_employment_overseas": {
                "3-4": 5,
                "5-7": 10,
                "8+": 15
            },
            "education": {
                "PhD": 20,
                "Masters": 15,
                "Bachelors": 15,
                "Diploma/Trade": 10
            },
            "australian_study": {
                "2+ years in Australia": 5
            },
            "specialist_education": {
                "Masters by research or PhD in STEM": 10
            }
        },
        "language_requirement": {
            "minimum": "Competent (IELTS 6.0)",
            "recommended": "Proficient (IELTS 7.0)",
            "test_options": ["IELTS", "PTE Academic", "TOEFL iBT"]
        },
        "advantages": [
            "High standard of living",
            "Excellent climate and outdoor lifestyle",
            "Strong economy with high wages",
            "Quality healthcare system (Medicare)",
            "World-class education system",
            "Safe and politically stable",
            "Multicultural society",
            "Beautiful beaches and nature"
        ],
        "challenges": [
            "High cost of living in Sydney and Melbourne",
            "Geographic isolation from rest of world",
            "Competitive points-based system",
            "Skills assessment can be lengthy",
            "Strict immigration requirements",
            "Distance from family in other countries"
        ],
        "avg_processing_time_months": 10,
        "success_rate": 0.65,
        "cost_estimate_usd": 4000,
        "settlement_funds_required_usd": 15000,
        "family_friendly": True,
        "pathway_to_citizenship": "4 years",
        "popular_cities": ["Sydney", "Melbourne", "Brisbane", "Perth", "Adelaide"]
    },

    "Germany": {
        "programs": {
            "EU Blue Card": {
                "description": "Work and residence permit for highly qualified non-EU workers",
                "processing_time": "3-6 months",
                "min_salary_general": 58400,
                "min_salary_shortage": 45552,
                "currency": "EUR",
                "key_factors": ["University Degree", "Job Offer", "Salary Threshold", "Language Skills"],
                "required_docs": [
                    "University degree certificate",
                    "Job contract from German employer",
                    "Proof of salary meeting threshold",
                    "German language certificate (A1 minimum)",
                    "Valid passport",
                    "Health insurance",
                    "Accommodation proof"
                ],
                "occupation_demand": {
                    "Software Developer": {
                        "demand": "critical",
                        "shortage_occupation": True,
                        "avg_salary_eur": 65000,
                        "job_outlook": "Excellent",
                        "description": "Develop software applications and systems"
                    },
                    "Data Scientist": {
                        "demand": "very_high",
                        "shortage_occupation": True,
                        "avg_salary_eur": 72000,
                        "job_outlook": "Excellent",
                        "description": "Analyze data and build ML models"
                    },
                    "Mechanical Engineer": {
                        "demand": "high",
                        "shortage_occupation": True,
                        "avg_salary_eur": 62000,
                        "job_outlook": "Very Good",
                        "description": "Design mechanical systems for manufacturing"
                    },
                    "Electrical Engineer": {
                        "demand": "high",
                        "shortage_occupation": True,
                        "avg_salary_eur": 64000,
                        "job_outlook": "Very Good",
                        "description": "Develop electrical engineering solutions"
                    },
                    "IT Consultant": {
                        "demand": "high",
                        "shortage_occupation": True,
                        "avg_salary_eur": 68000,
                        "job_outlook": "Very Good",
                        "description": "Advise on IT systems and solutions"
                    },
                    "Nurse": {
                        "demand": "critical",
                        "shortage_occupation": True,
                        "avg_salary_eur": 42000,
                        "job_outlook": "Excellent",
                        "description": "Provide patient care in hospitals"
                    },
                    "Doctor": {
                        "demand": "critical",
                        "shortage_occupation": True,
                        "avg_salary_eur": 85000,
                        "job_outlook": "Excellent",
                        "description": "Diagnose and treat medical conditions"
                    },
                    "Civil Engineer": {
                        "demand": "high",
                        "shortage_occupation": True,
                        "avg_salary_eur": 60000,
                        "job_outlook": "Very Good",
                        "description": "Plan infrastructure and construction projects"
                    },
                    "DevOps Engineer": {
                        "demand": "very_high",
                        "shortage_occupation": True,
                        "avg_salary_eur": 70000,
                        "job_outlook": "Excellent",
                        "description": "Manage CI/CD and infrastructure automation"
                    },
                    "Architect": {
                        "demand": "medium",
                        "shortage_occupation": False,
                        "avg_salary_eur": 55000,
                        "job_outlook": "Good",
                        "description": "Design buildings and structures"
                    },
                    "Project Manager": {
                        "demand": "high",
                        "shortage_occupation": False,
                        "avg_salary_eur": 72000,
                        "job_outlook": "Very Good",
                        "description": "Manage business and IT projects"
                    },
                    "Quality Assurance Engineer": {
                        "demand": "high",
                        "shortage_occupation": True,
                        "avg_salary_eur": 58000,
                        "job_outlook": "Very Good",
                        "description": "Ensure product quality standards"
                    },
                    "Cloud Architect": {
                        "demand": "very_high",
                        "shortage_occupation": True,
                        "avg_salary_eur": 78000,
                        "job_outlook": "Excellent",
                        "description": "Design cloud infrastructure solutions"
                    },
                    "Research Scientist": {
                        "demand": "high",
                        "shortage_occupation": True,
                        "avg_salary_eur": 68000,
                        "job_outlook": "Very Good",
                        "description": "Conduct scientific research"
                    },
                    "Automotive Engineer": {
                        "demand": "high",
                        "shortage_occupation": True,
                        "avg_salary_eur": 66000,
                        "job_outlook": "Very Good",
                        "description": "Develop automotive systems and vehicles"
                    }
                }
            },
            "Skilled Workers Immigration Act": {
                "description": "Streamlined immigration for skilled workers with vocational training",
                "processing_time": "3-6 months",
                "advantage": "Includes vocational qualifications, not just university degrees"
            }
        },
        "language_requirement": {
            "minimum": "A1 (Basic)",
            "recommended": "B2 (Upper Intermediate)",
            "test_options": ["Goethe-Zertifikat", "TestDaF", "telc Deutsch"],
            "note": "Higher language proficiency significantly improves job prospects"
        },
        "advantages": [
            "Strong economy and job market",
            "Excellent healthcare system",
            "Free university education",
            "Central location in Europe",
            "High quality of life",
            "Efficient public transportation",
            "Worker protections and benefits",
            "Path to permanent residence in 3-4 years"
        ],
        "challenges": [
            "German language requirement for most jobs",
            "Bureaucratic processes (Bürokratie)",
            "Recognition of foreign qualifications can be complex",
            "Cold winters in many regions",
            "Cultural adjustment may take time",
            "High taxes (35-45% income tax bracket)"
        ],
        "avg_processing_time_months": 4,
        "success_rate": 0.80,
        "cost_estimate_usd": 1500,
        "settlement_funds_required_usd": 8000,
        "family_friendly": True,
        "pathway_to_citizenship": "8 years (6 with integration course)",
        "popular_cities": ["Berlin", "Munich", "Frankfurt", "Hamburg", "Stuttgart", "Cologne"]
    },

    "United Kingdom": {
        "programs": {
            "Skilled Worker Visa": {
                "description": "Points-based visa for skilled workers with a job offer from a UK employer",
                "processing_time": "3 weeks",
                "min_points_required": 70,
                "min_salary": 25600,
                "currency": "GBP",
                "key_factors": ["Job Offer", "Skill Level", "Salary", "English Language"],
                "required_docs": [
                    "Certificate of Sponsorship from UK employer",
                    "Proof of English language proficiency",
                    "Proof of funds (£1,270)",
                    "Valid passport",
                    "Tuberculosis test results (if applicable)",
                    "Criminal record certificate"
                ],
                "occupation_demand": {
                    "Software Engineer": {
                        "demand": "very_high",
                        "soc_code": "2136",
                        "min_salary_gbp": 28000,
                        "avg_salary_gbp": 55000,
                        "job_outlook": "Excellent",
                        "description": "Design and develop software solutions"
                    },
                    "Data Scientist": {
                        "demand": "very_high",
                        "soc_code": "2425",
                        "min_salary_gbp": 30000,
                        "avg_salary_gbp": 62000,
                        "job_outlook": "Excellent",
                        "description": "Analyze complex datasets using ML"
                    },
                    "Registered Nurse": {
                        "demand": "critical",
                        "soc_code": "2231",
                        "min_salary_gbp": 24000,
                        "avg_salary_gbp": 35000,
                        "job_outlook": "Excellent",
                        "description": "Provide nursing care in NHS hospitals"
                    },
                    "Civil Engineer": {
                        "demand": "high",
                        "soc_code": "2121",
                        "min_salary_gbp": 28000,
                        "avg_salary_gbp": 48000,
                        "job_outlook": "Very Good",
                        "description": "Design infrastructure projects"
                    },
                    "Web Developer": {
                        "demand": "high",
                        "soc_code": "2137",
                        "min_salary_gbp": 26000,
                        "avg_salary_gbp": 45000,
                        "job_outlook": "Very Good",
                        "description": "Build and maintain web applications"
                    },
                    "Accountant": {
                        "demand": "medium",
                        "soc_code": "2421",
                        "min_salary_gbp": 26000,
                        "avg_salary_gbp": 42000,
                        "job_outlook": "Good",
                        "description": "Manage financial records and reporting"
                    },
                    "Electrical Engineer": {
                        "demand": "high",
                        "soc_code": "2126",
                        "min_salary_gbp": 28000,
                        "avg_salary_gbp": 50000,
                        "job_outlook": "Very Good",
                        "description": "Design electrical systems"
                    },
                    "Mechanical Engineer": {
                        "demand": "high",
                        "soc_code": "2122",
                        "min_salary_gbp": 28000,
                        "avg_salary_gbp": 47000,
                        "job_outlook": "Very Good",
                        "description": "Design mechanical systems and equipment"
                    },
                    "DevOps Engineer": {
                        "demand": "very_high",
                        "soc_code": "2136",
                        "min_salary_gbp": 32000,
                        "avg_salary_gbp": 60000,
                        "job_outlook": "Excellent",
                        "description": "Manage infrastructure and deployments"
                    },
                    "Doctor": {
                        "demand": "critical",
                        "soc_code": "2211",
                        "min_salary_gbp": 35000,
                        "avg_salary_gbp": 75000,
                        "job_outlook": "Excellent",
                        "description": "Diagnose and treat patients in NHS"
                    },
                    "Pharmacist": {
                        "demand": "high",
                        "soc_code": "2216",
                        "min_salary_gbp": 28000,
                        "avg_salary_gbp": 44000,
                        "job_outlook": "Very Good",
                        "description": "Dispense medications and advise patients"
                    },
                    "Teacher": {
                        "demand": "high",
                        "soc_code": "2314",
                        "min_salary_gbp": 25000,
                        "avg_salary_gbp": 38000,
                        "job_outlook": "Very Good",
                        "description": "Teach in primary or secondary schools"
                    },
                    "Business Analyst": {
                        "demand": "high",
                        "soc_code": "2423",
                        "min_salary_gbp": 28000,
                        "avg_salary_gbp": 52000,
                        "job_outlook": "Very Good",
                        "description": "Analyze business requirements and processes"
                    },
                    "Project Manager": {
                        "demand": "medium",
                        "soc_code": "2426",
                        "min_salary_gbp": 30000,
                        "avg_salary_gbp": 55000,
                        "job_outlook": "Good",
                        "description": "Lead and deliver projects"
                    },
                    "Cloud Architect": {
                        "demand": "very_high",
                        "soc_code": "2136",
                        "min_salary_gbp": 35000,
                        "avg_salary_gbp": 70000,
                        "job_outlook": "Excellent",
                        "description": "Design cloud infrastructure"
                    }
                }
            },
            "Global Talent Visa": {
                "description": "For leaders and emerging leaders in digital technology, science, arts",
                "processing_time": "3 weeks",
                "advantage": "No job offer required, fast-track to settlement"
            }
        },
        "points_calculator": {
            "job_offer": 20,
            "job_at_appropriate_skill_level": 20,
            "english_language": 10,
            "salary_25600_plus": 20,
            "shortage_occupation": 20,
            "phd_relevant": 10,
            "phd_stem": 20
        },
        "language_requirement": {
            "minimum": "B1 (CEFR)",
            "test_options": ["IELTS", "TOEFL", "PTE Academic"],
            "exemptions": "Nationals from English-speaking countries may be exempt"
        },
        "advantages": [
            "Fast visa processing (3 weeks)",
            "Access to NHS healthcare",
            "No points system - just job offer needed",
            "Rich history and culture",
            "Gateway to Europe (though post-Brexit)",
            "English-speaking country",
            "Strong financial services sector",
            "Path to settlement in 5 years"
        ],
        "challenges": [
            "High cost of living in London",
            "Post-Brexit uncertainty",
            "Weather can be gloomy",
            "Competitive job market",
            "Immigration skills charge for employers",
            "Must find sponsoring employer first"
        ],
        "avg_processing_time_months": 1,
        "success_rate": 0.85,
        "cost_estimate_usd": 2000,
        "settlement_funds_required_usd": 1600,
        "family_friendly": True,
        "pathway_to_citizenship": "5 years",
        "popular_cities": ["London", "Manchester", "Edinburgh", "Birmingham", "Bristol"]
    },

    "New Zealand": {
        "programs": {
            "Skilled Migrant Category": {
                "description": "Points-based residence visa for skilled workers",
                "processing_time": "6-12 months",
                "min_points_required": 160,
                "key_factors": ["Age", "Work Experience", "Qualifications", "Job Offer", "Partner Skills"],
                "required_docs": [
                    "Expression of Interest (EOI)",
                    "English language test results (IELTS/PTE)",
                    "Educational qualifications",
                    "Employment references",
                    "Police certificates",
                    "Medical examination",
                    "Proof of funds"
                ],
                "occupation_demand": {
                    "Software Engineer": {
                        "demand": "very_high",
                        "anzsco_code": "261313",
                        "points_boost": 30,
                        "avg_salary_nzd": 95000,
                        "job_outlook": "Excellent",
                        "description": "Develop software applications"
                    },
                    "Registered Nurse": {
                        "demand": "critical",
                        "anzsco_code": "254411",
                        "points_boost": 40,
                        "avg_salary_nzd": 68000,
                        "job_outlook": "Excellent",
                        "description": "Provide nursing care"
                    },
                    "Civil Engineer": {
                        "demand": "high",
                        "anzsco_code": "233211",
                        "points_boost": 30,
                        "avg_salary_nzd": 85000,
                        "job_outlook": "Very Good",
                        "description": "Design civil engineering projects"
                    },
                    "Construction Project Manager": {
                        "demand": "high",
                        "anzsco_code": "133111",
                        "points_boost": 30,
                        "avg_salary_nzd": 105000,
                        "job_outlook": "Very Good",
                        "description": "Manage construction projects"
                    },
                    "Accountant": {
                        "demand": "medium",
                        "anzsco_code": "221111",
                        "points_boost": 15,
                        "avg_salary_nzd": 72000,
                        "job_outlook": "Good",
                        "description": "Manage financial accounts"
                    },
                    "Mechanical Engineer": {
                        "demand": "high",
                        "anzsco_code": "233512",
                        "points_boost": 25,
                        "avg_salary_nzd": 82000,
                        "job_outlook": "Very Good",
                        "description": "Design mechanical systems"
                    },
                    "Primary School Teacher": {
                        "demand": "high",
                        "anzsco_code": "241111",
                        "points_boost": 25,
                        "avg_salary_nzd": 65000,
                        "job_outlook": "Very Good",
                        "description": "Teach primary school students"
                    },
                    "Electrician": {
                        "demand": "high",
                        "anzsco_code": "341111",
                        "points_boost": 25,
                        "avg_salary_nzd": 70000,
                        "job_outlook": "Very Good",
                        "description": "Install and maintain electrical systems"
                    },
                    "Carpenter": {
                        "demand": "high",
                        "anzsco_code": "331212",
                        "points_boost": 25,
                        "avg_salary_nzd": 65000,
                        "job_outlook": "Very Good",
                        "description": "Construct and repair building frameworks"
                    },
                    "Web Developer": {
                        "demand": "high",
                        "anzsco_code": "261212",
                        "points_boost": 25,
                        "avg_salary_nzd": 78000,
                        "job_outlook": "Very Good",
                        "description": "Develop web applications"
                    },
                    "Medical Practitioner": {
                        "demand": "critical",
                        "anzsco_code": "253111",
                        "points_boost": 40,
                        "avg_salary_nzd": 135000,
                        "job_outlook": "Excellent",
                        "description": "Diagnose and treat medical conditions"
                    },
                    "Chef": {
                        "demand": "medium",
                        "anzsco_code": "351311",
                        "points_boost": 15,
                        "avg_salary_nzd": 52000,
                        "job_outlook": "Good",
                        "description": "Prepare and cook meals"
                    },
                    "Database Administrator": {
                        "demand": "high",
                        "anzsco_code": "262111",
                        "points_boost": 25,
                        "avg_salary_nzd": 88000,
                        "job_outlook": "Very Good",
                        "description": "Manage database systems"
                    },
                    "Marketing Specialist": {
                        "demand": "medium",
                        "anzsco_code": "225113",
                        "points_boost": 15,
                        "avg_salary_nzd": 75000,
                        "job_outlook": "Good",
                        "description": "Develop marketing strategies"
                    },
                    "Physiotherapist": {
                        "demand": "high",
                        "anzsco_code": "252511",
                        "points_boost": 25,
                        "avg_salary_nzd": 76000,
                        "job_outlook": "Very Good",
                        "description": "Treat physical injuries"
                    }
                }
            },
            "Work to Residence": {
                "description": "Work visa pathway leading to residence",
                "processing_time": "3-6 months for work visa",
                "advantage": "Simpler pathway with job offer in skill shortage area"
            }
        },
        "points_calculator": {
            "age": {
                "20-39": 30,
                "40-44": 20,
                "45-49": 10,
                "50-55": 5
            },
            "work_experience": {
                "2": 10,
                "4": 20,
                "6": 30,
                "8": 40,
                "10+": 50
            },
            "qualification": {
                "PhD": 70,
                "Masters": 70,
                "Bachelors": 50,
                "Diploma": 40
            },
            "skilled_employment": {
                "Current job offer": 50,
                "Current job 12+ months": 60
            },
            "bonus": {
                "Partner qualifications": 20,
                "NZ work experience": 15
            }
        },
        "language_requirement": {
            "minimum": "IELTS 6.5 overall",
            "test_options": ["IELTS", "PTE Academic", "TOEFL iBT"],
            "exemptions": "Citizens of English-speaking countries may be exempt"
        },
        "advantages": [
            "Stunning natural beauty",
            "Safe and peaceful country",
            "High quality of life",
            "Excellent work-life balance",
            "English-speaking country",
            "Proximity to Australia",
            "Universal healthcare",
            "Family-friendly environment"
        ],
        "challenges": [
            "Geographic isolation",
            "Smaller job market",
            "High cost of living in Auckland",
            "Distance from rest of world",
            "Earthquake risk in some areas",
            "Limited career progression in some fields"
        ],
        "avg_processing_time_months": 9,
        "success_rate": 0.70,
        "cost_estimate_usd": 3500,
        "settlement_funds_required_usd": 12000,
        "family_friendly": True,
        "pathway_to_citizenship": "5 years",
        "popular_cities": ["Auckland", "Wellington", "Christchurch", "Hamilton", "Tauranga"]
    },

    "Singapore": {
        "programs": {
            "Employment Pass": {
                "description": "Work pass for foreign professionals, managers, and executives",
                "processing_time": "3 weeks",
                "min_salary": 5000,
                "min_salary_experienced": 5500,
                "currency": "SGD",
                "key_factors": ["Salary", "Qualifications", "Work Experience", "Job Type"],
                "required_docs": [
                    "Job offer letter",
                    "Educational certificates",
                    "Professional qualifications",
                    "Valid passport",
                    "Recent photograph",
                    "Previous employment documents"
                ],
                "occupation_demand": {
                    "Software Engineer": {
                        "demand": "very_high",
                        "min_salary_sgd": 5500,
                        "avg_salary_sgd": 80000,
                        "job_outlook": "Excellent",
                        "description": "Develop software solutions"
                    },
                    "Data Scientist": {
                        "demand": "very_high",
                        "min_salary_sgd": 6000,
                        "avg_salary_sgd": 95000,
                        "job_outlook": "Excellent",
                        "description": "Analyze data and build ML models"
                    },
                    "Financial Analyst": {
                        "demand": "high",
                        "min_salary_sgd": 5500,
                        "avg_salary_sgd": 75000,
                        "job_outlook": "Very Good",
                        "description": "Analyze financial data and markets"
                    },
                    "DevOps Engineer": {
                        "demand": "very_high",
                        "min_salary_sgd": 6000,
                        "avg_salary_sgd": 88000,
                        "job_outlook": "Excellent",
                        "description": "Manage infrastructure and CI/CD"
                    },
                    "Cybersecurity Specialist": {
                        "demand": "very_high",
                        "min_salary_sgd": 6500,
                        "avg_salary_sgd": 92000,
                        "job_outlook": "Excellent",
                        "description": "Protect systems from cyber threats"
                    },
                    "Product Manager": {
                        "demand": "high",
                        "min_salary_sgd": 7000,
                        "avg_salary_sgd": 100000,
                        "job_outlook": "Very Good",
                        "description": "Manage product development lifecycle"
                    },
                    "Marketing Manager": {
                        "demand": "medium",
                        "min_salary_sgd": 6000,
                        "avg_salary_sgd": 85000,
                        "job_outlook": "Good",
                        "description": "Develop marketing strategies"
                    },
                    "Accountant": {
                        "demand": "medium",
                        "min_salary_sgd": 5000,
                        "avg_salary_sgd": 65000,
                        "job_outlook": "Good",
                        "description": "Manage financial accounts and reporting"
                    },
                    "Cloud Architect": {
                        "demand": "very_high",
                        "min_salary_sgd": 7000,
                        "avg_salary_sgd": 105000,
                        "job_outlook": "Excellent",
                        "description": "Design cloud infrastructure"
                    },
                    "Business Analyst": {
                        "demand": "high",
                        "min_salary_sgd": 5500,
                        "avg_salary_sgd": 72000,
                        "job_outlook": "Very Good",
                        "description": "Analyze business processes"
                    },
                    "Project Manager": {
                        "demand": "high",
                        "min_salary_sgd": 6500,
                        "avg_salary_sgd": 90000,
                        "job_outlook": "Very Good",
                        "description": "Manage business projects"
                    },
                    "UX Designer": {
                        "demand": "high",
                        "min_salary_sgd": 5500,
                        "avg_salary_sgd": 75000,
                        "job_outlook": "Very Good",
                        "description": "Design user experiences"
                    },
                    "Investment Banker": {
                        "demand": "medium",
                        "min_salary_sgd": 8000,
                        "avg_salary_sgd": 120000,
                        "job_outlook": "Good",
                        "description": "Provide financial advisory services"
                    },
                    "Supply Chain Manager": {
                        "demand": "medium",
                        "min_salary_sgd": 6000,
                        "avg_salary_sgd": 82000,
                        "job_outlook": "Good",
                        "description": "Manage supply chain operations"
                    },
                    "AI Engineer": {
                        "demand": "very_high",
                        "min_salary_sgd": 7000,
                        "avg_salary_sgd": 98000,
                        "job_outlook": "Excellent",
                        "description": "Develop AI and ML solutions"
                    }
                }
            },
            "Personalised Employment Pass": {
                "description": "For high-earning Employment Pass holders",
                "min_salary": 18000,
                "processing_time": "2 weeks",
                "advantage": "Greater job flexibility, not tied to specific employer"
            }
        },
        "language_requirement": {
            "minimum": "Business English proficiency",
            "test_options": "No formal test required, assessed during application",
            "note": "English is an official language in Singapore"
        },
        "advantages": [
            "Business hub of Southeast Asia",
            "Low tax rates (0-22% personal income tax)",
            "Excellent public transportation",
            "Safe and clean environment",
            "Tropical climate year-round",
            "Strategic location in Asia",
            "High-quality healthcare",
            "Multicultural society"
        ],
        "challenges": [
            "Very high cost of living",
            "Hot and humid climate",
            "Limited space and high density",
            "Strict laws and regulations",
            "Competitive work environment",
            "Difficult path to permanent residence",
            "No minimum wage protection",
            "Small country with limited nature"
        ],
        "avg_processing_time_months": 1,
        "success_rate": 0.75,
        "cost_estimate_usd": 500,
        "settlement_funds_required_usd": 5000,
        "family_friendly": True,
        "pathway_to_citizenship": "Very difficult, typically 10+ years",
        "popular_cities": ["Singapore City (only city-state)"]
    }
}


# Global occupation demand data
GLOBAL_OCCUPATION_DEMAND = {
    "Software Engineer": {
        "alternative_titles": [
            "Software Developer",
            "Full Stack Developer",
            "Backend Developer",
            "Frontend Developer",
            "Applications Developer",
            "Software Programmer"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "Germany", "UK", "Singapore", "New Zealand"],
        "global_avg_salary_usd": 85000,
        "growth_rate": "22%",
        "shortage_level": "Critical",
        "required_skills": ["Python", "JavaScript", "Java", "Cloud", "Databases", "Git"],
        "certifications_help": ["AWS Certified Developer", "Azure Developer", "Google Cloud Certified"],
        "education_required": "Bachelors in Computer Science or related field",
        "experience_preferred": "2-5 years"
    },
    "Data Scientist": {
        "alternative_titles": [
            "Data Analyst",
            "Machine Learning Engineer",
            "AI Specialist",
            "Analytics Consultant"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "Germany", "UK", "Singapore", "New Zealand"],
        "global_avg_salary_usd": 95000,
        "growth_rate": "28%",
        "shortage_level": "Critical",
        "required_skills": ["Python", "R", "SQL", "Machine Learning", "Statistics", "TensorFlow", "PyTorch"],
        "certifications_help": ["Google Data Analytics", "AWS Machine Learning", "Microsoft Data Scientist"],
        "education_required": "Masters in Data Science, Statistics, or related field preferred",
        "experience_preferred": "3-5 years"
    },
    "Registered Nurse": {
        "alternative_titles": [
            "Nurse",
            "Clinical Nurse",
            "Staff Nurse",
            "Charge Nurse"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "UK", "New Zealand", "Germany"],
        "global_avg_salary_usd": 55000,
        "growth_rate": "9%",
        "shortage_level": "Critical",
        "required_skills": ["Patient Care", "Clinical Skills", "Communication", "Medical Procedures"],
        "certifications_help": ["RN License", "BLS", "ACLS", "Specialty Certifications"],
        "education_required": "Nursing degree (BSN) and license",
        "experience_preferred": "2+ years clinical experience"
    },
    "DevOps Engineer": {
        "alternative_titles": [
            "Site Reliability Engineer",
            "Infrastructure Engineer",
            "Cloud DevOps Engineer",
            "Platform Engineer"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "Germany", "UK", "Singapore", "New Zealand"],
        "global_avg_salary_usd": 92000,
        "growth_rate": "25%",
        "shortage_level": "Very High",
        "required_skills": ["Docker", "Kubernetes", "CI/CD", "AWS", "Terraform", "Jenkins", "Linux"],
        "certifications_help": ["CKA", "AWS DevOps", "Azure DevOps Engineer"],
        "education_required": "Bachelors in Computer Science or related field",
        "experience_preferred": "3-5 years"
    },
    "Civil Engineer": {
        "alternative_titles": [
            "Structural Engineer",
            "Construction Engineer",
            "Infrastructure Engineer"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "UK", "New Zealand", "Germany"],
        "global_avg_salary_usd": 72000,
        "growth_rate": "8%",
        "shortage_level": "High",
        "required_skills": ["AutoCAD", "Project Management", "Structural Analysis", "Construction"],
        "certifications_help": ["PE License", "PMP", "LEED Certification"],
        "education_required": "Bachelors in Civil Engineering",
        "experience_preferred": "3-5 years"
    },
    "Mechanical Engineer": {
        "alternative_titles": [
            "Design Engineer",
            "Manufacturing Engineer",
            "Automotive Engineer"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "Germany", "UK", "New Zealand"],
        "global_avg_salary_usd": 75000,
        "growth_rate": "7%",
        "shortage_level": "Medium to High",
        "required_skills": ["CAD", "SolidWorks", "Manufacturing Processes", "Thermodynamics"],
        "certifications_help": ["PE License", "Six Sigma", "PMP"],
        "education_required": "Bachelors in Mechanical Engineering",
        "experience_preferred": "3-5 years"
    },
    "Web Developer": {
        "alternative_titles": [
            "Frontend Developer",
            "Full Stack Developer",
            "UI Developer"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "Germany", "UK", "Singapore", "New Zealand"],
        "global_avg_salary_usd": 70000,
        "growth_rate": "23%",
        "shortage_level": "High",
        "required_skills": ["HTML", "CSS", "JavaScript", "React", "Node.js", "Git"],
        "certifications_help": ["AWS Certified", "Google UX Design", "Meta Frontend Developer"],
        "education_required": "Bachelors or relevant bootcamp certification",
        "experience_preferred": "2-4 years"
    },
    "Accountant": {
        "alternative_titles": [
            "Financial Accountant",
            "Management Accountant",
            "Tax Accountant"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "UK", "New Zealand", "Singapore"],
        "global_avg_salary_usd": 58000,
        "growth_rate": "6%",
        "shortage_level": "Medium",
        "required_skills": ["Financial Reporting", "Tax Preparation", "Excel", "Accounting Software"],
        "certifications_help": ["CPA", "ACCA", "CMA"],
        "education_required": "Bachelors in Accounting or Finance",
        "experience_preferred": "3-5 years"
    },
    "Electrical Engineer": {
        "alternative_titles": [
            "Electronics Engineer",
            "Power Systems Engineer",
            "Controls Engineer"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "Germany", "UK", "New Zealand"],
        "global_avg_salary_usd": 78000,
        "growth_rate": "7%",
        "shortage_level": "High",
        "required_skills": ["Circuit Design", "Power Systems", "AutoCAD", "PLC Programming"],
        "certifications_help": ["PE License", "PMP"],
        "education_required": "Bachelors in Electrical Engineering",
        "experience_preferred": "3-5 years"
    },
    "Cloud Architect": {
        "alternative_titles": [
            "Solutions Architect",
            "Cloud Infrastructure Architect",
            "Enterprise Architect"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "Germany", "UK", "Singapore"],
        "global_avg_salary_usd": 120000,
        "growth_rate": "30%",
        "shortage_level": "Critical",
        "required_skills": ["AWS", "Azure", "GCP", "Kubernetes", "Terraform", "Security"],
        "certifications_help": ["AWS Solutions Architect", "Azure Architect", "Google Cloud Architect"],
        "education_required": "Bachelors in Computer Science or related field",
        "experience_preferred": "5-8 years"
    },
    "Project Manager": {
        "alternative_titles": [
            "Program Manager",
            "Delivery Manager",
            "Scrum Master"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "UK", "Singapore", "Germany"],
        "global_avg_salary_usd": 82000,
        "growth_rate": "11%",
        "shortage_level": "Medium to High",
        "required_skills": ["Agile", "Scrum", "Leadership", "Risk Management", "Stakeholder Management"],
        "certifications_help": ["PMP", "PRINCE2", "CSM", "SAFe"],
        "education_required": "Bachelors degree, MBA preferred",
        "experience_preferred": "5-7 years"
    },
    "Database Administrator": {
        "alternative_titles": [
            "Database Engineer",
            "Data Engineer",
            "DBA"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "UK", "New Zealand", "Singapore"],
        "global_avg_salary_usd": 82000,
        "growth_rate": "10%",
        "shortage_level": "High",
        "required_skills": ["SQL", "PostgreSQL", "MongoDB", "Performance Tuning", "Backup & Recovery"],
        "certifications_help": ["Oracle DBA", "Microsoft SQL Server", "MongoDB Certified"],
        "education_required": "Bachelors in Computer Science or related field",
        "experience_preferred": "3-5 years"
    },
    "UX Designer": {
        "alternative_titles": [
            "User Experience Designer",
            "UI/UX Designer",
            "Product Designer"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "UK", "Singapore", "Germany"],
        "global_avg_salary_usd": 75000,
        "growth_rate": "18%",
        "shortage_level": "High",
        "required_skills": ["Figma", "Adobe XD", "User Research", "Prototyping", "Wireframing"],
        "certifications_help": ["Google UX Design", "Nielsen Norman Group Certification"],
        "education_required": "Bachelors in Design or related field",
        "experience_preferred": "2-4 years"
    },
    "Cybersecurity Specialist": {
        "alternative_titles": [
            "Information Security Analyst",
            "Security Engineer",
            "Penetration Tester"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "UK", "Singapore", "Germany"],
        "global_avg_salary_usd": 95000,
        "growth_rate": "35%",
        "shortage_level": "Critical",
        "required_skills": ["Network Security", "Ethical Hacking", "SIEM", "Incident Response", "Compliance"],
        "certifications_help": ["CISSP", "CEH", "CompTIA Security+", "CISM"],
        "education_required": "Bachelors in Cybersecurity or Computer Science",
        "experience_preferred": "3-5 years"
    },
    "Business Analyst": {
        "alternative_titles": [
            "Systems Analyst",
            "Requirements Analyst",
            "Process Analyst"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "UK", "Singapore", "New Zealand"],
        "global_avg_salary_usd": 72000,
        "growth_rate": "14%",
        "shortage_level": "Medium to High",
        "required_skills": ["Requirements Gathering", "SQL", "Data Analysis", "Process Mapping", "Agile"],
        "certifications_help": ["CBAP", "PMI-PBA", "Agile Analysis"],
        "education_required": "Bachelors in Business or IT",
        "experience_preferred": "3-5 years"
    },
    "Doctor": {
        "alternative_titles": [
            "Physician",
            "Medical Practitioner",
            "General Practitioner",
            "Specialist"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "UK", "New Zealand", "Germany"],
        "global_avg_salary_usd": 150000,
        "growth_rate": "7%",
        "shortage_level": "Critical",
        "required_skills": ["Clinical Diagnosis", "Patient Care", "Medical Knowledge", "Communication"],
        "certifications_help": ["Medical License", "Board Certification", "Specialty Certifications"],
        "education_required": "Medical Degree (MD/MBBS) and license",
        "experience_preferred": "Varies by specialty"
    },
    "Teacher": {
        "alternative_titles": [
            "Primary School Teacher",
            "Secondary School Teacher",
            "Educator",
            "Instructor"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "UK", "New Zealand"],
        "global_avg_salary_usd": 52000,
        "growth_rate": "8%",
        "shortage_level": "High",
        "required_skills": ["Classroom Management", "Curriculum Development", "Communication", "Assessment"],
        "certifications_help": ["Teaching License", "Subject-specific Certifications"],
        "education_required": "Bachelors in Education or subject + teaching credential",
        "experience_preferred": "2-3 years"
    },
    "Pharmacist": {
        "alternative_titles": [
            "Clinical Pharmacist",
            "Hospital Pharmacist",
            "Retail Pharmacist"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "UK", "New Zealand"],
        "global_avg_salary_usd": 85000,
        "growth_rate": "6%",
        "shortage_level": "Medium to High",
        "required_skills": ["Pharmaceutical Knowledge", "Patient Counseling", "Prescription Review", "Compounding"],
        "certifications_help": ["Pharmacist License", "Board Certification"],
        "education_required": "Doctor of Pharmacy (PharmD) and license",
        "experience_preferred": "2-3 years"
    },
    "Marketing Manager": {
        "alternative_titles": [
            "Marketing Director",
            "Brand Manager",
            "Digital Marketing Manager"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "UK", "Singapore"],
        "global_avg_salary_usd": 78000,
        "growth_rate": "10%",
        "shortage_level": "Medium",
        "required_skills": ["Digital Marketing", "SEO", "Analytics", "Campaign Management", "Social Media"],
        "certifications_help": ["Google Analytics", "HubSpot", "Facebook Blueprint"],
        "education_required": "Bachelors in Marketing or Business",
        "experience_preferred": "5-7 years"
    },
    "Construction Project Manager": {
        "alternative_titles": [
            "Site Manager",
            "Construction Manager",
            "Project Director"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "UK", "New Zealand"],
        "global_avg_salary_usd": 88000,
        "growth_rate": "11%",
        "shortage_level": "High",
        "required_skills": ["Project Planning", "Budget Management", "Construction Knowledge", "Leadership"],
        "certifications_help": ["PMP", "PRINCE2", "LEED", "Construction Management Certificate"],
        "education_required": "Bachelors in Construction Management or Engineering",
        "experience_preferred": "5-8 years"
    },
    "Product Manager": {
        "alternative_titles": [
            "Product Owner",
            "Technical Product Manager",
            "Senior Product Manager"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "UK", "Singapore", "Germany"],
        "global_avg_salary_usd": 105000,
        "growth_rate": "19%",
        "shortage_level": "High",
        "required_skills": ["Product Strategy", "Agile", "User Research", "Analytics", "Roadmapping"],
        "certifications_help": ["CSPO", "Pragmatic Marketing", "Product Management Certificate"],
        "education_required": "Bachelors in Business, CS, or related field; MBA preferred",
        "experience_preferred": "5-7 years"
    },
    "Physiotherapist": {
        "alternative_titles": [
            "Physical Therapist",
            "Rehab Therapist",
            "Sports Physiotherapist"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "UK", "New Zealand"],
        "global_avg_salary_usd": 68000,
        "growth_rate": "21%",
        "shortage_level": "Medium to High",
        "required_skills": ["Manual Therapy", "Exercise Prescription", "Patient Assessment", "Rehabilitation"],
        "certifications_help": ["PT License", "Sports Therapy Certification", "Manual Therapy Certification"],
        "education_required": "Doctor of Physical Therapy or equivalent",
        "experience_preferred": "2-4 years"
    },
    "AI Engineer": {
        "alternative_titles": [
            "Machine Learning Engineer",
            "Deep Learning Engineer",
            "NLP Engineer"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "Germany", "UK", "Singapore"],
        "global_avg_salary_usd": 125000,
        "growth_rate": "40%",
        "shortage_level": "Critical",
        "required_skills": ["Python", "TensorFlow", "PyTorch", "Deep Learning", "NLP", "Computer Vision"],
        "certifications_help": ["AWS Machine Learning", "Google ML Engineer", "Deep Learning Specialization"],
        "education_required": "Masters or PhD in CS, AI, or related field preferred",
        "experience_preferred": "3-5 years"
    },
    "Quality Assurance Engineer": {
        "alternative_titles": [
            "QA Tester",
            "Test Engineer",
            "Automation Engineer"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "Germany", "UK", "Singapore"],
        "global_avg_salary_usd": 68000,
        "growth_rate": "12%",
        "shortage_level": "Medium to High",
        "required_skills": ["Test Automation", "Selenium", "API Testing", "Agile", "Bug Tracking"],
        "certifications_help": ["ISTQB", "Certified Agile Tester"],
        "education_required": "Bachelors in Computer Science or related field",
        "experience_preferred": "2-4 years"
    },
    "Financial Analyst": {
        "alternative_titles": [
            "Investment Analyst",
            "Budget Analyst",
            "Corporate Finance Analyst"
        ],
        "countries_in_high_demand": ["Canada", "Australia", "UK", "Singapore"],
        "global_avg_salary_usd": 72000,
        "growth_rate": "9%",
        "shortage_level": "Medium",
        "required_skills": ["Financial Modeling", "Excel", "Data Analysis", "Forecasting", "Reporting"],
        "certifications_help": ["CFA", "CPA", "Financial Modeling Certification"],
        "education_required": "Bachelors in Finance, Accounting, or Economics",
        "experience_preferred": "3-5 years"
    }
}


def get_country_data(country_name: str):
    """Get immigration data for a specific country."""
    return COUNTRY_IMMIGRATION_DATA.get(country_name)


def get_occupation_data(occupation_name: str):
    """Get global occupation demand data."""
    return GLOBAL_OCCUPATION_DEMAND.get(occupation_name)


def get_all_countries():
    """Get list of all countries in database."""
    return list(COUNTRY_IMMIGRATION_DATA.keys())


def get_all_occupations():
    """Get list of all occupations in database."""
    return list(GLOBAL_OCCUPATION_DEMAND.keys())


if __name__ == "__main__":
    print("SkillPort AI - Immigration Database Statistics")
    print("=" * 60)
    print(f"\nTotal Countries: {len(COUNTRY_IMMIGRATION_DATA)}")
    print(f"Countries: {', '.join(get_all_countries())}")
    print(f"\nTotal Occupations: {len(GLOBAL_OCCUPATION_DEMAND)}")
    print(f"\nOccupations per Country:")
    for country, data in COUNTRY_IMMIGRATION_DATA.items():
        total_occupations = 0
        for program in data['programs'].values():
            if 'occupation_demand' in program:
                total_occupations += len(program['occupation_demand'])
        print(f"  {country}: {total_occupations} occupations")
