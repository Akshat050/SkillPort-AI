"""
SkillPort AI - User Profile Models

This module defines comprehensive Pydantic V2 models for collecting complete user information
required for accurate immigration assessment and country matching.

The models collect information beyond just resume data, including:
- Personal demographics and citizenship
- Spouse information (if applicable)
- Language proficiency test scores
- Financial information and proof of funds
- Legal background checks
- Immigration preferences and constraints
"""

from datetime import datetime
from typing import Dict, List, Optional
from uuid import uuid4
from enum import Enum

from pydantic import BaseModel, Field, field_validator, model_validator
from pydantic.types import UUID4


class MaritalStatus(str, Enum):
    """Enumeration for marital status options."""
    SINGLE = "Single"
    MARRIED = "Married"
    COMMON_LAW = "Common-law"
    DIVORCED = "Divorced"
    WIDOWED = "Widowed"


class EducationLevel(str, Enum):
    """Enumeration for education levels."""
    HIGH_SCHOOL = "High School"
    BACHELORS = "Bachelors"
    MASTERS = "Masters"
    PHD = "PhD"


class EnglishTestType(str, Enum):
    """Enumeration for English language test types."""
    IELTS = "IELTS"
    CELPIP = "CELPIP"
    TOEFL = "TOEFL"
    PTE = "PTE"
    NONE = "None"


class FrenchTestType(str, Enum):
    """Enumeration for French language test types."""
    TEF = "TEF"
    TCF = "TCF"
    NONE = "None"


class PersonalInfo(BaseModel):
    """
    Personal demographic information required for immigration assessment.
    
    This model collects basic personal details including age, citizenship,
    and current residence which are fundamental for determining eligibility.
    
    Example:
        ```python
        personal = PersonalInfo(
            age=28,
            current_citizenship="India",
            current_residence_country="United States",
            marital_status=MaritalStatus.MARRIED
        )
        ```
    """
    
    age: int = Field(
        ...,
        ge=18,
        le=100,
        description="Age of the applicant (must be between 18-100)"
    )
    
    current_citizenship: str = Field(
        ...,
        min_length=2,
        max_length=100,
        description="Current citizenship/nationality of the applicant"
    )
    
    current_residence_country: str = Field(
        ...,
        min_length=2,
        max_length=100,
        description="Country where the applicant currently resides"
    )
    
    marital_status: MaritalStatus = Field(
        ...,
        description="Current marital status of the applicant"
    )

    @field_validator('current_citizenship', 'current_residence_country')
    @classmethod
    def validate_country_names(cls, v: str) -> str:
        """Validate and normalize country names."""
        if not v or not v.strip():
            raise ValueError("Country name cannot be empty")
        return v.strip().title()

    @field_validator('age')
    @classmethod
    def validate_age(cls, v: int) -> int:
        """Validate age is within reasonable immigration range."""
        if v < 18:
            raise ValueError("Applicant must be at least 18 years old for immigration")
        if v > 100:
            raise ValueError("Age must be 100 or less")
        return v


class SpouseInfo(BaseModel):
    """
    Information about the applicant's spouse (if married).
    
    This information is crucial for countries like Canada where spouse
    credentials can significantly impact immigration scores.
    
    Example:
        ```python
        spouse = SpouseInfo(
            has_spouse=True,
            education_level=EducationLevel.MASTERS,
            years_of_experience=5,
            primary_field="Software Engineering",
            language_test_score=7.5
        )
        ```
    """
    
    has_spouse: bool = Field(
        ...,
        description="Whether the applicant has a spouse/partner"
    )
    
    education_level: Optional[EducationLevel] = Field(
        None,
        description="Highest education level of the spouse"
    )
    
    years_of_experience: Optional[int] = Field(
        None,
        ge=0,
        le=50,
        description="Years of work experience of the spouse"
    )
    
    primary_field: Optional[str] = Field(
        None,
        max_length=200,
        description="Primary occupation/field of the spouse"
    )
    
    language_test_score: Optional[float] = Field(
        None,
        ge=0.0,
        le=12.0,
        description="Language test score of the spouse (if available)"
    )

    @model_validator(mode='after')
    def validate_spouse_details(self):
        """Validate that spouse details are provided if has_spouse is True."""
        if self.has_spouse:
            if not self.education_level:
                raise ValueError("Education level is required when spouse information is provided")
            if self.years_of_experience is None:
                raise ValueError("Years of experience is required when spouse information is provided")
        return self


class LanguageProficiency(BaseModel):
    """
    Language proficiency test scores for English and French.
    
    Language scores are critical for immigration to English/French speaking countries.
    Different countries accept different test types with varying score ranges.
    
    Example:
        ```python
        language = LanguageProficiency(
            english_test_type=EnglishTestType.IELTS,
            english_overall_score=7.5,
            english_reading=8.0,
            english_writing=7.0,
            english_speaking=7.5,
            english_listening=8.0,
            french_test_type=FrenchTestType.NONE
        )
        ```
    """
    
    # English Language Tests
    english_test_type: Optional[EnglishTestType] = Field(
        EnglishTestType.NONE,
        description="Type of English language test taken"
    )
    
    english_overall_score: Optional[float] = Field(
        None,
        ge=0.0,
        description="Overall English test score"
    )
    
    english_reading: Optional[float] = Field(
        None,
        ge=0.0,
        description="English reading score"
    )
    
    english_writing: Optional[float] = Field(
        None,
        ge=0.0,
        description="English writing score"
    )
    
    english_speaking: Optional[float] = Field(
        None,
        ge=0.0,
        description="English speaking score"
    )
    
    english_listening: Optional[float] = Field(
        None,
        ge=0.0,
        description="English listening score"
    )
    
    # French Language Tests
    french_test_type: Optional[FrenchTestType] = Field(
        FrenchTestType.NONE,
        description="Type of French language test taken"
    )
    
    french_overall_score: Optional[float] = Field(
        None,
        ge=0.0,
        description="Overall French test score"
    )

    @field_validator('english_overall_score', 'english_reading', 'english_writing', 
                    'english_speaking', 'english_listening')
    @classmethod
    def validate_english_scores(cls, v: Optional[float], info) -> Optional[float]:
        """Validate English test scores based on test type."""
        if v is None:
            return v
        
        # Get the test type from the model data
        test_type = info.data.get('english_test_type')
        
        if test_type == EnglishTestType.IELTS:
            if not (0.0 <= v <= 9.0):
                raise ValueError("IELTS scores must be between 0.0 and 9.0")
        elif test_type == EnglishTestType.CELPIP:
            if not (1.0 <= v <= 12.0):
                raise ValueError("CELPIP scores must be between 1.0 and 12.0")
        elif test_type == EnglishTestType.TOEFL:
            if not (0.0 <= v <= 120.0):
                raise ValueError("TOEFL scores must be between 0.0 and 120.0")
        elif test_type == EnglishTestType.PTE:
            if not (10.0 <= v <= 90.0):
                raise ValueError("PTE scores must be between 10.0 and 90.0")
        
        return v

    @field_validator('french_overall_score')
    @classmethod
    def validate_french_scores(cls, v: Optional[float], info) -> Optional[float]:
        """Validate French test scores based on test type."""
        if v is None:
            return v
        
        test_type = info.data.get('french_test_type')
        
        if test_type in [FrenchTestType.TEF, FrenchTestType.TCF]:
            if not (0.0 <= v <= 699.0):  # TEF/TCF typical range
                raise ValueError("TEF/TCF scores must be between 0.0 and 699.0")
        
        return v

    @model_validator(mode='after')
    def validate_language_consistency(self):
        """Validate that scores are provided if test type is specified."""
        if (self.english_test_type and 
            self.english_test_type != EnglishTestType.NONE and 
            not self.english_overall_score):
            raise ValueError("Overall English score is required when test type is specified")
        
        if (self.french_test_type and 
            self.french_test_type != FrenchTestType.NONE and 
            not self.french_overall_score):
            raise ValueError("Overall French score is required when test type is specified")
        
        return self


class FinancialInfo(BaseModel):
    """
    Financial information including proof of funds and income.
    
    Most countries require proof of sufficient funds to support the applicant
    and their family during the initial settlement period.
    
    Example:
        ```python
        financial = FinancialInfo(
            available_funds_usd=25000,
            proof_of_funds_available=True,
            current_annual_income_usd=75000
        )
        ```
    """
    
    available_funds_usd: int = Field(
        ...,
        ge=0,
        description="Available funds in USD for immigration and settlement"
    )
    
    proof_of_funds_available: bool = Field(
        ...,
        description="Whether official proof of funds documentation is available"
    )
    
    current_annual_income_usd: Optional[int] = Field(
        None,
        ge=0,
        description="Current annual income in USD (if employed)"
    )

    @field_validator('available_funds_usd')
    @classmethod
    def validate_funds(cls, v: int) -> int:
        """Validate that funds are reasonable."""
        if v < 0:
            raise ValueError("Available funds cannot be negative")
        if v > 10_000_000:  # 10 million USD cap for reasonableness
            raise ValueError("Available funds seem unreasonably high")
        return v

    @field_validator('current_annual_income_usd')
    @classmethod
    def validate_income(cls, v: Optional[int]) -> Optional[int]:
        """Validate annual income if provided."""
        if v is not None:
            if v < 0:
                raise ValueError("Annual income cannot be negative")
            if v > 5_000_000:  # 5 million USD cap for reasonableness
                raise ValueError("Annual income seems unreasonably high")
        return v


class LegalInfo(BaseModel):
    """
    Legal background information required for immigration assessment.
    
    Immigration authorities require disclosure of criminal history,
    previous visa refusals, and medical inadmissibility issues.
    
    Example:
        ```python
        legal = LegalInfo(
            criminal_record=False,
            visa_refusal_history=False,
            medical_inadmissibility=False
        )
        ```
    """
    
    criminal_record: bool = Field(
        ...,
        description="Whether the applicant has any criminal record or convictions"
    )
    
    visa_refusal_history: bool = Field(
        ...,
        description="Whether the applicant has been refused a visa to any country"
    )
    
    medical_inadmissibility: bool = Field(
        ...,
        description="Whether the applicant has any medical conditions that might affect admissibility"
    )


class ImmigrationPreferences(BaseModel):
    """
    Immigration preferences and constraints specified by the applicant.
    
    These preferences help filter and prioritize immigration options
    based on the applicant's specific needs and constraints.
    
    Example:
        ```python
        preferences = ImmigrationPreferences(
            preferred_countries=["Canada", "Australia", "New Zealand"],
            max_processing_time_months=18,
            max_budget_usd=15000,
            willing_to_learn_language=True,
            job_search_help_needed=True
        )
        ```
    """
    
    preferred_countries: List[str] = Field(
        default_factory=list,
        max_length=10,
        description="List of preferred destination countries (maximum 10)"
    )
    
    max_processing_time_months: Optional[int] = Field(
        None,
        ge=1,
        le=120,
        description="Maximum acceptable processing time in months"
    )
    
    max_budget_usd: Optional[int] = Field(
        None,
        ge=0,
        description="Maximum budget available for immigration process in USD"
    )
    
    willing_to_learn_language: bool = Field(
        True,
        description="Whether the applicant is willing to learn a new language if required"
    )
    
    job_search_help_needed: bool = Field(
        False,
        description="Whether the applicant needs assistance with job search in destination country"
    )

    @field_validator('preferred_countries')
    @classmethod
    def validate_preferred_countries(cls, v: List[str]) -> List[str]:
        """Validate preferred countries list."""
        if len(v) > 10:
            raise ValueError("Maximum 10 preferred countries allowed")
        
        # Remove duplicates and empty strings
        cleaned = [country.strip().title() for country in v if country.strip()]
        
        if len(set(cleaned)) != len(cleaned):
            raise ValueError("Duplicate countries not allowed in preferences")
        
        return cleaned

    @field_validator('max_processing_time_months')
    @classmethod
    def validate_processing_time(cls, v: Optional[int]) -> Optional[int]:
        """Validate processing time is reasonable."""
        if v is not None:
            if v < 1:
                raise ValueError("Processing time must be at least 1 month")
            if v > 120:
                raise ValueError("Processing time cannot exceed 120 months (10 years)")
        return v


class AdditionalProfileInfo(BaseModel):
    """
    Combined model containing all additional profile information beyond resume data.
    
    This model aggregates all the supplementary information needed for
    comprehensive immigration assessment.
    
    Example:
        ```python
        additional_info = AdditionalProfileInfo(
            personal_info=PersonalInfo(...),
            spouse_info=SpouseInfo(...),
            language_proficiency=LanguageProficiency(...),
            financial_info=FinancialInfo(...),
            legal_info=LegalInfo(...),
            preferences=ImmigrationPreferences(...)
        )
        ```
    """
    
    personal_info: PersonalInfo = Field(
        ...,
        description="Personal demographic information"
    )
    
    spouse_info: Optional[SpouseInfo] = Field(
        None,
        description="Spouse information (if applicable)"
    )
    
    language_proficiency: LanguageProficiency = Field(
        ...,
        description="Language test scores and proficiency information"
    )
    
    financial_info: FinancialInfo = Field(
        ...,
        description="Financial information and proof of funds"
    )
    
    legal_info: LegalInfo = Field(
        ...,
        description="Legal background and admissibility information"
    )
    
    preferences: Optional[ImmigrationPreferences] = Field(
        None,
        description="Immigration preferences and constraints"
    )

    @model_validator(mode='after')
    def validate_spouse_consistency(self):
        """Validate spouse information consistency with marital status."""
        is_married = self.personal_info.marital_status in [
            MaritalStatus.MARRIED, 
            MaritalStatus.COMMON_LAW
        ]
        
        if is_married and not self.spouse_info:
            raise ValueError("Spouse information is required for married/common-law applicants")
        
        if not is_married and self.spouse_info and self.spouse_info.has_spouse:
            raise ValueError("Spouse information provided but marital status indicates single")
        
        return self

    @model_validator(mode='after')
    def validate_preferences_consistency(self):
        """Validate that at least one preferred country is specified if preferences are provided."""
        if self.preferences and not self.preferences.preferred_countries:
            raise ValueError("At least one preferred country must be specified in preferences")
        
        return self


class CompleteUserProfile(BaseModel):
    """
    Complete user profile combining resume data with additional information.
    
    This is the main model that represents a complete user profile for
    immigration assessment, combining parsed resume data with additional
    information collected through forms.
    
    Example:
        ```python
        profile = CompleteUserProfile(
            profile_id="123e4567-e89b-12d3-a456-426614174000",
            resume_data={"name": "John Doe", "experience": [...]},
            additional_info=AdditionalProfileInfo(...),
            created_at=datetime.now(),
            updated_at=datetime.now()
        )
        ```
    """
    
    profile_id: str = Field(
        default_factory=lambda: str(uuid4()),
        description="Unique identifier for the user profile"
    )
    
    resume_data: Dict = Field(
        ...,
        description="Parsed resume data from EnhancedResumeParser"
    )
    
    additional_info: AdditionalProfileInfo = Field(
        ...,
        description="Additional profile information beyond resume"
    )
    
    created_at: datetime = Field(
        default_factory=datetime.now,
        description="Timestamp when the profile was created"
    )
    
    updated_at: datetime = Field(
        default_factory=datetime.now,
        description="Timestamp when the profile was last updated"
    )

    @field_validator('resume_data')
    @classmethod
    def validate_resume_data(cls, v: Dict) -> Dict:
        """Validate that resume data contains required fields."""
        required_fields = ['contact', 'experience', 'skills', 'total_experience_years']
        
        for field in required_fields:
            if field not in v:
                raise ValueError(f"Resume data must contain '{field}' field")
        
        return v

    @field_validator('profile_id')
    @classmethod
    def validate_profile_id(cls, v: str) -> str:
        """Validate profile ID format."""
        if not v or len(v) < 10:
            raise ValueError("Profile ID must be at least 10 characters long")
        return v

    @model_validator(mode='after')
    def validate_timestamps(self):
        """Validate timestamp consistency."""
        if self.updated_at < self.created_at:
            raise ValueError("Updated timestamp cannot be earlier than created timestamp")
        return self

    def update_timestamp(self) -> None:
        """Update the updated_at timestamp to current time."""
        self.updated_at = datetime.now()

    def get_total_experience_years(self) -> float:
        """Get total years of experience from resume data."""
        return self.resume_data.get('total_experience_years', 0.0)

    def get_primary_field(self) -> str:
        """Get primary occupation field from resume data."""
        return self.resume_data.get('primary_field', 'General')

    def get_education_level(self) -> str:
        """Get education level from resume data."""
        summary = self.resume_data.get('summary', {})
        return summary.get('education_level', 'Other')

    def has_spouse(self) -> bool:
        """Check if the applicant has a spouse."""
        return (self.additional_info.spouse_info is not None and 
                self.additional_info.spouse_info.has_spouse)

    def get_age(self) -> int:
        """Get applicant's age."""
        return self.additional_info.personal_info.age

    def get_citizenship(self) -> str:
        """Get applicant's current citizenship."""
        return self.additional_info.personal_info.current_citizenship

    def get_available_funds(self) -> int:
        """Get available funds in USD."""
        return self.additional_info.financial_info.available_funds_usd

    def has_language_scores(self) -> bool:
        """Check if the applicant has language test scores."""
        lang = self.additional_info.language_proficiency
        return (lang.english_overall_score is not None or 
                lang.french_overall_score is not None)

    def get_preferred_countries(self) -> List[str]:
        """Get list of preferred destination countries."""
        if self.additional_info.preferences:
            return self.additional_info.preferences.preferred_countries
        return []

    class Config:
        """Pydantic configuration."""
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }
        validate_assignment = True
        use_enum_values = True


# Helper functions for creating profiles

def create_basic_profile(resume_data: Dict, personal_info: PersonalInfo, 
                        language_proficiency: LanguageProficiency,
                        financial_info: FinancialInfo, 
                        legal_info: LegalInfo) -> CompleteUserProfile:
    """
    Create a basic user profile with minimal required information.
    
    Args:
        resume_data: Parsed resume data from EnhancedResumeParser
        personal_info: Personal demographic information
        language_proficiency: Language test scores
        financial_info: Financial information
        legal_info: Legal background information
    
    Returns:
        CompleteUserProfile: Complete user profile instance
    """
    additional_info = AdditionalProfileInfo(
        personal_info=personal_info,
        language_proficiency=language_proficiency,
        financial_info=financial_info,
        legal_info=legal_info
    )
    
    return CompleteUserProfile(
        resume_data=resume_data,
        additional_info=additional_info
    )


def create_full_profile(resume_data: Dict, personal_info: PersonalInfo,
                       spouse_info: Optional[SpouseInfo],
                       language_proficiency: LanguageProficiency,
                       financial_info: FinancialInfo,
                       legal_info: LegalInfo,
                       preferences: Optional[ImmigrationPreferences]) -> CompleteUserProfile:
    """
    Create a complete user profile with all optional information.
    
    Args:
        resume_data: Parsed resume data from EnhancedResumeParser
        personal_info: Personal demographic information
        spouse_info: Spouse information (if applicable)
        language_proficiency: Language test scores
        financial_info: Financial information
        legal_info: Legal background information
        preferences: Immigration preferences
    
    Returns:
        CompleteUserProfile: Complete user profile instance
    """
    additional_info = AdditionalProfileInfo(
        personal_info=personal_info,
        spouse_info=spouse_info,
        language_proficiency=language_proficiency,
        financial_info=financial_info,
        legal_info=legal_info,
        preferences=preferences
    )
    
    return CompleteUserProfile(
        resume_data=resume_data,
        additional_info=additional_info
    )


if __name__ == "__main__":
    # Example usage and validation
    print("SkillPort AI - User Profile Models")
    print("=" * 50)
    
    # Example of creating a complete profile
    try:
        # Sample resume data (would come from EnhancedResumeParser)
        sample_resume = {
            'contact': {'name': 'John Doe', 'email': 'john@example.com'},
            'experience': [{'title': 'Software Engineer', 'duration_months': 36}],
            'skills': {'programming_languages': ['Python', 'Java']},
            'total_experience_years': 3.0,
            'primary_field': 'Software Engineering',
            'summary': {'education_level': 'Masters'}
        }
        
        # Create profile components
        personal = PersonalInfo(
            age=28,
            current_citizenship="India",
            current_residence_country="United States",
            marital_status=MaritalStatus.MARRIED
        )
        
        spouse = SpouseInfo(
            has_spouse=True,
            education_level=EducationLevel.BACHELORS,
            years_of_experience=3,
            primary_field="Marketing",
            language_test_score=6.5
        )
        
        language = LanguageProficiency(
            english_test_type=EnglishTestType.IELTS,
            english_overall_score=7.5,
            english_reading=8.0,
            english_writing=7.0,
            english_speaking=7.5,
            english_listening=8.0
        )
        
        financial = FinancialInfo(
            available_funds_usd=25000,
            proof_of_funds_available=True,
            current_annual_income_usd=75000
        )
        
        legal = LegalInfo(
            criminal_record=False,
            visa_refusal_history=False,
            medical_inadmissibility=False
        )
        
        preferences = ImmigrationPreferences(
            preferred_countries=["Canada", "Australia"],
            max_processing_time_months=18,
            willing_to_learn_language=True
        )
        
        # Create complete profile
        profile = create_full_profile(
            resume_data=sample_resume,
            personal_info=personal,
            spouse_info=spouse,
            language_proficiency=language,
            financial_info=financial,
            legal_info=legal,
            preferences=preferences
        )
        
        print("✓ Complete user profile created successfully!")
        print(f"Profile ID: {profile.profile_id}")
        print(f"Age: {profile.get_age()}")
        print(f"Citizenship: {profile.get_citizenship()}")
        print(f"Experience: {profile.get_total_experience_years()} years")
        print(f"Has spouse: {profile.has_spouse()}")
        print(f"Preferred countries: {profile.get_preferred_countries()}")
        
    except Exception as e:
        print(f"✗ Error creating profile: {e}")