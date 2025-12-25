"""
Test script for Immigration Database

This script demonstrates the comprehensive immigration data for different countries.
"""

from app.data.countries.immigration_data import (
    COUNTRY_IMMIGRATION_DATA,
    GLOBAL_OCCUPATION_DEMAND,
    get_country_data,
    get_occupation_data,
    get_all_countries,
    get_all_occupations
)
import json


def display_country_overview():
    """Display overview of all countries in the database."""
    print("=" * 80)
    print("SKILLPORT AI - IMMIGRATION DATABASE OVERVIEW")
    print("=" * 80)

    print(f"\nTotal Countries: {len(get_all_countries())}")
    print(f"Countries Available: {', '.join(get_all_countries())}")

    print(f"\n{'Country':<20} {'Avg Processing':<20} {'Success Rate':<15} {'Cost (USD)'}")
    print("-" * 80)

    for country_name in get_all_countries():
        country = get_country_data(country_name)
        print(f"{country_name:<20} {country['avg_processing_time_months']:<20} {country['success_rate']:<15} ${country['cost_estimate_usd']}")


def display_country_details(country_name):
    """Display detailed information for a specific country."""
    country = get_country_data(country_name)

    if not country:
        print(f"Country '{country_name}' not found.")
        return

    print(f"\n{'=' * 80}")
    print(f"DETAILED IMMIGRATION INFORMATION - {country_name.upper()}")
    print(f"{'=' * 80}")

    # Basic Info
    print(f"\n📊 OVERVIEW:")
    print(f"  Average Processing Time: {country['avg_processing_time_months']} months")
    print(f"  Success Rate: {country['success_rate'] * 100}%")
    print(f"  Application Cost: ${country['cost_estimate_usd']:,}")
    print(f"  Settlement Funds Required: ${country['settlement_funds_required_usd']:,}")
    print(f"  Family Friendly: {'Yes' if country['family_friendly'] else 'No'}")
    print(f"  Path to Citizenship: {country['pathway_to_citizenship']}")

    # Programs
    print(f"\n🏛️  IMMIGRATION PROGRAMS:")
    for program_name, program_data in country['programs'].items():
        print(f"\n  {program_name}:")
        print(f"    Description: {program_data['description']}")
        print(f"    Processing Time: {program_data['processing_time']}")

        if 'occupation_demand' in program_data:
            print(f"    Occupations Tracked: {len(program_data['occupation_demand'])}")

    # Language Requirements
    if 'language_requirement' in country:
        print(f"\n🗣️  LANGUAGE REQUIREMENTS:")
        print(f"  Minimum: {country['language_requirement']['minimum']}")
        print(f"  Recommended: {country['language_requirement']['recommended']}")
        print(f"  Test Options: {', '.join(country['language_requirement']['test_options'])}")

    # Advantages
    print(f"\n✅ ADVANTAGES:")
    for advantage in country['advantages'][:5]:
        print(f"  • {advantage}")

    # Challenges
    print(f"\n⚠️  CHALLENGES:")
    for challenge in country['challenges'][:5]:
        print(f"  • {challenge}")

    # Popular Cities
    print(f"\n🏙️  POPULAR CITIES:")
    print(f"  {', '.join(country['popular_cities'])}")


def display_occupation_in_country(country_name, occupation_name):
    """Display occupation-specific information for a country."""
    country = get_country_data(country_name)

    if not country:
        print(f"Country '{country_name}' not found.")
        return

    print(f"\n{'=' * 80}")
    print(f"{occupation_name.upper()} in {country_name.upper()}")
    print(f"{'=' * 80}")

    # Find occupation in country's programs
    found = False
    for program_name, program_data in country['programs'].items():
        if 'occupation_demand' in program_data:
            if occupation_name in program_data['occupation_demand']:
                occ_data = program_data['occupation_demand'][occupation_name]
                found = True

                print(f"\nProgram: {program_name}")
                print(f"  Demand Level: {occ_data['demand'].upper()}")
                print(f"  Job Outlook: {occ_data['job_outlook']}")

                # Country-specific codes and salary
                if 'noc_code' in occ_data:
                    print(f"  NOC Code: {occ_data['noc_code']}")
                    print(f"  Average Salary: CAD ${occ_data['avg_salary_cad']:,}")
                elif 'anzsco_code' in occ_data:
                    print(f"  ANZSCO Code: {occ_data['anzsco_code']}")
                    print(f"  Average Salary: AUD ${occ_data['avg_salary_aud']:,}")
                elif 'soc_code' in occ_data:
                    print(f"  SOC Code: {occ_data['soc_code']}")
                    print(f"  Average Salary: GBP £{occ_data['avg_salary_gbp']:,}")
                elif 'avg_salary_eur' in occ_data:
                    print(f"  Average Salary: EUR €{occ_data['avg_salary_eur']:,}")
                elif 'avg_salary_sgd' in occ_data:
                    print(f"  Minimum Salary: SGD ${occ_data['min_salary_sgd']:,}")
                    print(f"  Average Salary: SGD ${occ_data['avg_salary_sgd']:,}")
                elif 'avg_salary_nzd' in occ_data:
                    print(f"  Average Salary: NZD ${occ_data['avg_salary_nzd']:,}")

                if 'points_boost' in occ_data:
                    print(f"  Points Boost: +{occ_data['points_boost']}")

                print(f"  Description: {occ_data['description']}")

    if not found:
        print(f"\n{occupation_name} not found in {country_name}'s occupation list.")


def display_global_occupation(occupation_name):
    """Display global information for an occupation."""
    occ_data = get_occupation_data(occupation_name)

    if not occ_data:
        print(f"Occupation '{occupation_name}' not found.")
        return

    print(f"\n{'=' * 80}")
    print(f"GLOBAL DEMAND - {occupation_name.upper()}")
    print(f"{'=' * 80}")

    print(f"\n📈 GLOBAL STATISTICS:")
    print(f"  Global Average Salary: ${occ_data['global_avg_salary_usd']:,} USD")
    print(f"  Job Growth Rate: {occ_data['growth_rate']}")
    print(f"  Shortage Level: {occ_data['shortage_level']}")

    print(f"\n🌍 HIGH DEMAND COUNTRIES:")
    for country in occ_data['countries_in_high_demand']:
        print(f"  • {country}")

    print(f"\n🔧 REQUIRED SKILLS:")
    print(f"  {', '.join(occ_data['required_skills'])}")

    print(f"\n📜 HELPFUL CERTIFICATIONS:")
    for cert in occ_data['certifications_help']:
        print(f"  • {cert}")

    print(f"\n🎓 EDUCATION REQUIRED:")
    print(f"  {occ_data['education_required']}")

    print(f"\n💼 EXPERIENCE PREFERRED:")
    print(f"  {occ_data['experience_preferred']}")

    print(f"\n🏷️  ALTERNATIVE TITLES:")
    print(f"  {', '.join(occ_data['alternative_titles'])}")


def compare_countries_for_occupation(occupation_name):
    """Compare how different countries view the same occupation."""
    print(f"\n{'=' * 80}")
    print(f"COUNTRY COMPARISON FOR: {occupation_name.upper()}")
    print(f"{'=' * 80}")

    print(f"\n{'Country':<15} {'Demand':<15} {'Avg Salary':<20} {'Job Outlook'}")
    print("-" * 80)

    for country_name in get_all_countries():
        country = get_country_data(country_name)

        for program_name, program_data in country['programs'].items():
            if 'occupation_demand' in program_data:
                if occupation_name in program_data['occupation_demand']:
                    occ_data = program_data['occupation_demand'][occupation_name]

                    # Format salary based on country
                    salary_str = ""
                    if 'avg_salary_cad' in occ_data:
                        salary_str = f"CAD ${occ_data['avg_salary_cad']:,}"
                    elif 'avg_salary_aud' in occ_data:
                        salary_str = f"AUD ${occ_data['avg_salary_aud']:,}"
                    elif 'avg_salary_gbp' in occ_data:
                        salary_str = f"GBP £{occ_data['avg_salary_gbp']:,}"
                    elif 'avg_salary_eur' in occ_data:
                        salary_str = f"EUR €{occ_data['avg_salary_eur']:,}"
                    elif 'avg_salary_sgd' in occ_data:
                        salary_str = f"SGD ${occ_data['avg_salary_sgd']:,}"
                    elif 'avg_salary_nzd' in occ_data:
                        salary_str = f"NZD ${occ_data['avg_salary_nzd']:,}"

                    print(f"{country_name:<15} {occ_data['demand']:<15} {salary_str:<20} {occ_data['job_outlook']}")
                    break


if __name__ == "__main__":
    # Display overview
    display_country_overview()

    # Display detailed info for Canada
    display_country_details("Canada")

    # Display occupation in country
    display_occupation_in_country("Canada", "Software Engineer")

    # Display global occupation data
    display_global_occupation("Software Engineer")

    # Compare countries for an occupation
    compare_countries_for_occupation("Software Engineer")

    print("\n" + "=" * 80)
    print("Test completed successfully!")
    print("=" * 80)
