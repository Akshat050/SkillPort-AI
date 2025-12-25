# 🤖 AI Roadmap Generator Setup Guide

This guide explains how to set up and use the AI-powered immigration roadmap generator using Google Gemini.

## 📋 Overview

The AI Roadmap Generator creates personalized, step-by-step immigration roadmaps based on:
- Your resume/profile data
- Target country immigration rules
- Your match analysis scores
- Real-time AI insights from Google Gemini

## 🚀 Quick Start

### 1. Get Your Google Gemini API Key

1. Visit [Google AI Studio](https://ai.google.dev/)
2. Click **"Get API key in Google AI Studio"**
3. Sign in with your Google account
4. Click **"Create API Key"**
5. Copy your API key

**Free Tier Limits:**
- 15 requests per minute
- 1 million tokens per minute
- 1,500 requests per day
- Perfect for development and testing!

### 2. Configure Environment Variables

1. Copy the example environment file:
   ```bash
   cd backend
   cp .env.example .env
   ```

2. Edit `.env` and add your API key:
   ```bash
   GOOGLE_API_KEY=your_actual_api_key_here
   ```

### 3. Install Dependencies

Make sure you have the Google Generative AI library installed:

```bash
pip install google-generativeai python-dotenv
```

Or install all dependencies:

```bash
pip install -r requirements.txt
```

### 4. Test the AI Roadmap Generator

Run the test script to verify everything works:

```bash
cd backend
python test_roadmap.py
```

This will:
- ✅ Initialize the AI generator
- ✅ Parse a sample resume
- ✅ Match countries
- ✅ Generate a full AI roadmap
- ✅ Generate quick advice
- ✅ Save results to `test_output/roadmap_result.json`

## 🎯 Using the API

### Start the Server

```bash
cd backend
python -m app.main
```

The API will be available at: `http://localhost:8000`

### API Endpoints

#### 1. Generate Full Roadmap

**Endpoint:** `POST /api/generate-roadmap`

**Request:**
```json
{
  "profile": {
    "contact": {"name": "John Doe"},
    "summary": {
      "education_level": "Master's",
      "estimated_experience_years": 5,
      "primary_field": "Software Engineering"
    },
    "skills": {
      "programming_languages": ["Python", "JavaScript"],
      "frameworks": ["React", "FastAPI"]
    }
  },
  "country": "Canada",
  "match_data": {
    "match_score": 85,
    "success_probability": 0.82,
    "estimated_points": 475,
    "strengths": ["High education", "Tech skills"],
    "weaknesses": ["No Canadian experience"]
  }
}
```

**Response:**
```json
{
  "success": true,
  "roadmap": {
    "executive_summary": "Based on your profile...",
    "month_by_month_plan": {
      "month_1": {
        "title": "Getting Started",
        "tasks": ["Task 1", "Task 2"],
        "focus": "Documentation",
        "estimated_cost": 300
      }
    },
    "critical_next_steps": [...],
    "pro_tips": [...],
    "budget_breakdown": {...},
    "risk_analysis": {...}
  }
}
```

#### 2. Get Quick Advice

**Endpoint:** `POST /api/quick-advice`

**Request:**
```json
{
  "profile": {...},
  "country": "Canada"
}
```

**Response:**
```json
{
  "success": true,
  "advice": "For Canada with your software engineering background...",
  "country": "Canada"
}
```

## 📊 Full Workflow Example

```python
import requests

# 1. Upload resume and get matches
with open('resume.pdf', 'rb') as f:
    response = requests.post(
        'http://localhost:8000/api/upload-resume',
        files={'file': f}
    )
    data = response.json()

# 2. Extract profile and top match
profile = data['profile']
top_match = data['matches'][0]
country = top_match['country']

# 3. Generate AI roadmap
roadmap_response = requests.post(
    'http://localhost:8000/api/generate-roadmap',
    json={
        'profile': profile,
        'country': country,
        'match_data': top_match
    }
)

roadmap = roadmap_response.json()['roadmap']

# 4. Display results
print(f"Roadmap for {country}:")
print(roadmap['executive_summary'])
print("\nNext Steps:")
for step in roadmap['critical_next_steps']:
    print(f"- {step['step']}")
```

## 🎨 What You Get

The AI Roadmap Generator provides:

### 📅 Month-by-Month Action Plan
- 6-month detailed timeline
- Specific tasks for each month
- Cost estimates per phase
- Focus areas and milestones

### 🎯 Critical Next Steps
- Prioritized action items
- Deadlines for each step
- Why each step is important
- High/Medium priority levels

### 💡 Pro Tips
- Country-specific insights
- Ways to improve chances
- Common mistakes to avoid
- Timeline optimization strategies
- Cost-saving tips

### 💰 Budget Breakdown
- Application fees
- Language tests
- Credential assessment
- Medical exams
- Legal consultation
- Contingency buffer
- Total estimated cost

### ⚠️ Risk Analysis
- Main risks specific to your profile
- Mitigation strategies
- Fallback immigration options
- Alternative pathways

### 🚀 Success Boosters
- Actions to significantly improve chances
- Ways to boost immigration points
- Application strengthening tips
- Fast-track opportunities

### 📋 Common Mistakes to Avoid
- Country-specific pitfalls
- Application delays to prevent
- Documentation errors to avoid

### 🎉 Personal Encouragement
- Motivational message
- Based on your specific prospects
- Realistic and supportive

## 🔧 Troubleshooting

### API Key Not Working

**Error:** `GOOGLE_API_KEY not found in .env file`

**Solution:**
1. Make sure you created a `.env` file (not `.env.example`)
2. Check that the API key is on the correct line
3. No spaces around the `=` sign
4. No quotes around the API key

### Quota Exceeded

**Error:** `429 Resource Exhausted`

**Solution:**
- Free tier: 15 requests/minute, 1,500/day
- Wait a minute and try again
- Consider upgrading if needed

### JSON Parse Errors

**Error:** `JSON Parse Error`

**Solution:**
- The fallback roadmap will be used automatically
- Check your API key is valid
- Try again (built-in retry logic)

### Import Errors

**Error:** `ModuleNotFoundError: No module named 'google.generativeai'`

**Solution:**
```bash
pip install google-generativeai
```

## 📚 API Documentation

Visit the interactive API docs at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 🎓 Model Information

**Model:** Google Gemini 1.5 Flash

**Why Gemini 1.5 Flash?**
- ⚡ Fast response times (2-5 seconds)
- 💰 Free tier with generous limits
- 🎯 Excellent for structured output
- 🧠 High-quality, contextual responses
- 🔒 Privacy-friendly (Google AI Studio)

**Configuration:**
- Temperature: 0.7 (balanced creativity)
- Max output tokens: 3,000 (comprehensive roadmaps)
- Top-p: 0.95 (diverse responses)
- Top-k: 40 (quality control)

## 🔐 Security Notes

- ✅ API key stored in `.env` (not committed to git)
- ✅ `.env` is in `.gitignore`
- ✅ No user data sent to external services without consent
- ✅ Fallback roadmap if API fails
- ✅ Rate limiting built-in

## 📈 Performance

**Typical Response Times:**
- Quick Advice: 2-3 seconds
- Full Roadmap: 10-30 seconds

**Success Rate:**
- ~95% success rate with valid API key
- Automatic fallback on failure
- 3 retry attempts with exponential backoff

## 🎯 Best Practices

1. **Cache Results:** Save roadmaps to avoid re-generation
2. **Batch Requests:** Generate roadmaps for multiple countries at once
3. **Monitor Quota:** Track your API usage
4. **Validate Input:** Ensure complete profile data
5. **Handle Errors:** Always check response status

## 🌟 Next Steps

1. ✅ Set up your API key
2. ✅ Run the test script
3. ✅ Start the API server
4. ✅ Test via Swagger UI
5. ✅ Integrate with your frontend
6. 🎉 Launch your application!

## 📞 Support

- API Issues: Check [Google AI Studio Status](https://ai.google.dev/)
- Feature Requests: Open an issue on GitHub
- Questions: Check the API docs at `/docs`

---

**Happy Building! 🚀**
