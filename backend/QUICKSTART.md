# 🚀 Quick Start Guide - SkillPort AI with Google Gemini

Get up and running with the AI-powered immigration roadmap generator in 5 minutes!

## ⚡ Prerequisites

- Python 3.9 or higher
- pip (Python package manager)
- A Google account (for free Gemini API key)

## 📦 Installation Steps

### Step 1: Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

This installs:
- FastAPI (web framework)
- Google Generative AI (Gemini)
- Document parsers (PDF, DOCX)
- NLP tools (spaCy)
- And more...

### Step 2: Download spaCy Language Model

```bash
python -m spacy download en_core_web_sm
```

This downloads the English language model for resume parsing.

### Step 3: Get Your Google Gemini API Key

1. Visit **https://ai.google.dev/**
2. Click **"Get API key in Google AI Studio"**
3. Sign in with your Google account
4. Click **"Create API Key"**
5. Copy the API key

**Free Tier:** 1,500 requests/day - perfect for development!

### Step 4: Configure Environment

```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your API key
# GOOGLE_API_KEY=your_actual_api_key_here
```

Edit the `.env` file and replace `your_google_gemini_api_key_here` with your actual API key.

### Step 5: Verify Installation

```bash
# Run the test script
python test_roadmap.py
```

Expected output:
```
🤖 AI ROADMAP GENERATOR TEST - Using Google Gemini
✅ AI Roadmap Generator initialized successfully
✅ Resume parsed successfully
✅ Found 6 country matches
✅ AI Roadmap generated successfully!
```

## 🎯 Running the API Server

### Start the server:

```bash
python -m app.main
```

Output:
```
🚀 SkillPort AI API Starting...
📊 Countries loaded: 6
💼 Occupations tracked: 30+
🎯 Skills in database: 443
🤖 AI Roadmap Generator: Enabled (Gemini 1.5 Flash)
✅ API Ready!
```

### Access the API:

- **API Base:** http://localhost:8000
- **Interactive Docs:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## 🧪 Testing the API

### Option 1: Use Swagger UI (Recommended)

1. Open http://localhost:8000/docs
2. Expand **POST /api/upload-resume**
3. Click **"Try it out"**
4. Upload your resume (PDF or DOCX)
5. Click **Execute**
6. See your country matches!

### Option 2: Use curl

```bash
# Upload a resume
curl -X POST "http://localhost:8000/api/upload-resume" \
  -F "file=@path/to/your/resume.pdf"
```

### Option 3: Use Python requests

```python
import requests

# Upload resume
with open('resume.pdf', 'rb') as f:
    response = requests.post(
        'http://localhost:8000/api/upload-resume',
        files={'file': f}
    )

data = response.json()
print(f"Top match: {data['top_match']['country']}")
print(f"Match score: {data['top_match']['match_score']}/100")

# Generate AI roadmap
roadmap = requests.post(
    'http://localhost:8000/api/generate-roadmap',
    json={
        'profile': data['profile'],
        'country': data['top_match']['country'],
        'match_data': data['top_match']
    }
).json()

print(roadmap['roadmap']['executive_summary'])
```

## 📋 API Endpoints Quick Reference

### Core Features

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/upload-resume` | POST | Upload resume and get country matches |
| `/api/analyze-profile` | POST | Analyze existing profile data |
| `/api/generate-roadmap` | POST | Generate AI-powered immigration roadmap |
| `/api/quick-advice` | POST | Get quick AI advice (faster) |

### Information

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/countries` | GET | List all countries with info |
| `/api/countries/{name}` | GET | Get specific country details |
| `/api/occupations` | GET | List occupations with demand |
| `/api/stats` | GET | Platform statistics |

## 🎨 Example: Full Workflow

```python
import requests
import json

# 1. Upload Resume
with open('resume.pdf', 'rb') as f:
    upload = requests.post(
        'http://localhost:8000/api/upload-resume',
        files={'file': f}
    ).json()

print(f"✅ Resume parsed: {upload['profile']['contact']['name']}")
print(f"✅ Countries analyzed: {upload['total_countries_analyzed']}")

# 2. Get Top Match
top_match = upload['matches'][0]
print(f"\n🏆 Top Match: {top_match['country']}")
print(f"   Score: {top_match['match_score']}/100")
print(f"   Success Rate: {top_match['success_probability']*100:.0f}%")

# 3. Generate AI Roadmap
roadmap = requests.post(
    'http://localhost:8000/api/generate-roadmap',
    json={
        'profile': upload['profile'],
        'country': top_match['country'],
        'match_data': top_match
    }
).json()['roadmap']

print(f"\n📋 Executive Summary:")
print(roadmap['executive_summary'])

print(f"\n🎯 Critical Next Steps:")
for step in roadmap['critical_next_steps'][:3]:
    print(f"   • {step['step']} (Priority: {step['priority']})")

print(f"\n💰 Total Budget: ${roadmap['budget_breakdown']['total_estimated']:,}")

# Save roadmap
with open('my_roadmap.json', 'w') as f:
    json.dump(roadmap, f, indent=2)

print(f"\n💾 Roadmap saved to my_roadmap.json")
```

## 🐛 Troubleshooting

### "GOOGLE_API_KEY not found"

**Solution:**
- Check you created `.env` (not `.env.example`)
- Verify the API key is on the line `GOOGLE_API_KEY=your_key_here`
- No quotes, no spaces around `=`

### "No module named 'google.generativeai'"

**Solution:**
```bash
pip install google-generativeai
```

### "spaCy model not found"

**Solution:**
```bash
python -m spacy download en_core_web_sm
```

### "Resume parsing failed"

**Solution:**
- Ensure file is PDF or DOCX
- File size under 10MB
- File is not password-protected
- Try with a different resume

### Port 8000 already in use

**Solution:**
```bash
# Use a different port
uvicorn app.main:app --port 8001
```

## 📊 What's Included

### ✅ Resume Parser
- Extracts name, email, phone, location
- Identifies education level and field
- Calculates years of experience
- Extracts 443 technical skills across 15 categories
- Identifies certifications

### ✅ Country Matcher
- Analyzes 6 major immigration destinations:
  - 🇨🇦 Canada
  - 🇦🇺 Australia
  - 🇩🇪 Germany
  - 🇬🇧 United Kingdom
  - 🇳🇿 New Zealand
  - 🇸🇬 Singapore
- Calculates immigration points
- Estimates success probability
- Matches to occupation demand
- Provides personalized recommendations

### ✅ AI Roadmap Generator (Google Gemini)
- Month-by-month action plan
- Critical next steps with priorities
- Budget breakdown
- Pro tips and success boosters
- Risk analysis and mitigation
- Common mistakes to avoid
- Personal encouragement

## 🎯 Testing Data

Sample test resume is in `test_data/sample_resume.pdf`. Use it to test the system!

## 📚 Next Steps

1. ✅ Complete installation
2. ✅ Test with sample resume
3. ✅ Explore API docs at `/docs`
4. ✅ Test with your own resume
5. 🎉 Build your frontend!

## 🔗 Useful Links

- **API Docs:** http://localhost:8000/docs
- **Get Gemini API Key:** https://ai.google.dev/
- **Full Setup Guide:** [AI_ROADMAP_SETUP.md](AI_ROADMAP_SETUP.md)
- **FastAPI Docs:** https://fastapi.tiangolo.com/

## 🎉 You're Ready!

Your AI-powered immigration platform is now running! 🚀

Start testing the endpoints and building your amazing application!

---

**Questions?** Check out the detailed setup guide in `AI_ROADMAP_SETUP.md`
