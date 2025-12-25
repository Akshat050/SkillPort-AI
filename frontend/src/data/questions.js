export const profileQuestions = {
  personal: {
    title: 'Personal Information',
    icon: '👤',
    fields: [
      {
        name: 'age',
        label: 'Age',
        type: 'number',
        required: true,
        min: 18,
        max: 100,
        help: 'Your current age'
      },
      {
        name: 'current_citizenship',
        label: 'Current Citizenship',
        type: 'text',
        required: true,
        help: 'Country of your current citizenship'
      },
      {
        name: 'current_residence_country',
        label: 'Country of Residence',
        type: 'text',
        required: true,
        help: 'Where you currently live'
      },
      {
        name: 'marital_status',
        label: 'Marital Status',
        type: 'select',
        required: true,
        options: ['Single', 'Married', 'Common-law', 'Divorced', 'Widowed'],
      },
    ],
  },
  language: {
    title: 'Language Proficiency',
    icon: '🗣️',
    fields: [
      {
        name: 'english_test_type',
        label: 'English Test Type',
        type: 'select',
        required: true,
        options: ['IELTS', 'CELPIP', 'PTE', 'TOEFL', 'None'],
      },
      {
        name: 'english_reading',
        label: 'Reading Score',
        type: 'number',
        required: true,
        min: 0,
        max: 9,
        step: 0.5,
      },
      {
        name: 'english_writing',
        label: 'Writing Score',
        type: 'number',
        required: true,
        min: 0,
        max: 9,
        step: 0.5,
      },
      {
        name: 'english_speaking',
        label: 'Speaking Score',
        type: 'number',
        required: true,
        min: 0,
        max: 9,
        step: 0.5,
      },
      {
        name: 'english_listening',
        label: 'Listening Score',
        type: 'number',
        required: true,
        min: 0,
        max: 9,
        step: 0.5,
      },
    ],
  },
  financial: {
    title: 'Financial Information',
    icon: '💰',
    fields: [
      {
        name: 'available_funds_usd',
        label: 'Available Funds (USD)',
        type: 'number',
        required: true,
        min: 0,
        help: 'Total funds available for immigration'
      },
      {
        name: 'current_annual_income_usd',
        label: 'Current Annual Income (USD)',
        type: 'number',
        required: false,
        min: 0,
        help: 'Your current annual income'
      },
      {
        name: 'proof_of_funds_available',
        label: 'Can you provide proof of funds?',
        type: 'radio',
        required: true,
        options: [true, false],
        labels: ['Yes', 'No'],
      },
    ],
  },
  legal: {
    title: 'Legal Background',
    icon: '⚖️',
    fields: [
      {
        name: 'criminal_record',
        label: 'Do you have a criminal record?',
        type: 'radio',
        required: true,
        options: [true, false],
        labels: ['Yes', 'No'],
      },
      {
        name: 'visa_refusal_history',
        label: 'Have you ever been refused a visa?',
        type: 'radio',
        required: true,
        options: [true, false],
        labels: ['Yes', 'No'],
      },
      {
        name: 'medical_inadmissibility',
        label: 'Any medical conditions that might affect admissibility?',
        type: 'radio',
        required: true,
        options: [true, false],
        labels: ['Yes', 'No'],
      },
    ],
  },
  preferences: {
    title: 'Immigration Preferences',
    icon: '🎯',
    fields: [
      {
        name: 'preferred_countries',
        label: 'Preferred Countries (select all that apply)',
        type: 'multiselect',
        required: false,
        options: ['Canada', 'Australia', 'Germany', 'United Kingdom'],
      },
      {
        name: 'max_processing_time_months',
        label: 'Maximum Processing Time (months)',
        type: 'number',
        required: false,
        min: 1,
        max: 60,
        help: 'Maximum time you are willing to wait'
      },
      {
        name: 'willing_to_learn_language',
        label: 'Are you willing to learn a new language?',
        type: 'radio',
        required: false,
        options: [true, false],
        labels: ['Yes', 'No'],
      },
    ],
  },
};