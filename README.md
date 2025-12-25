# SkillPort AI - Immigration Assessment Platform

🏆 **VisaVerse AI Hackathon 2025 Submission**

An AI-powered immigration matching platform that uses **real government calculators** to provide accurate immigration assessments for 4 major countries.

## 🌟 **Key Features**

### ✅ **Real Government Calculators**
- **🇨🇦 Canada CRS Calculator** - Official IRCC Express Entry points system
- **🇦🇺 Australia SkillSelect** - Official Department of Home Affairs points calculator  
- **🇩🇪 Germany EU Blue Card** - Official Make it in Germany requirements checker
- **🇬🇧 UK Skilled Worker Visa** - Official UK Government points system (July 2025 updates)

### ✅ **Advanced Features**
- **Intelligent Resume Parsing** - Multi-format support (PDF, DOCX, TXT)
- **Country-Specific Experience Detection** - Automatically calculates work experience per country
- **Comprehensive User Profiles** - Pydantic V2 models with full validation
- **AI-Powered Roadmaps** - Personalized 6-month action plans (Gemini AI)
- **Real-Time Assessment** - Instant eligibility scoring and recommendations

## 🚀 **Quick Start**

### Prerequisites
- Python 3.11+
- Node.js 18+
- Virtual environment

### Backend Setup
```bash
# Clone repository
git clone <your-repo-url>
cd skillport-ai

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
cd backend
pip install -r requirements.txt

# Start backend server
python -m app.main
```

### Frontend Setup
```bash
# In new terminal
cd frontend
npm install
npm run dev
```

### Access Application
- **Frontend**: http://localhost:3001
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## 📊 **System Architecture**

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   React Frontend│    │   FastAPI Backend│   │  Real Calculators│
│                 │    │                 │    │                 │
│ • Resume Upload │◄──►│ • NLP Parser    │◄──►│ • Canada CRS    │
│ • Profile Form  │    │ • User Profiles │    │ • Australia     │
│ • Results View  │    │ • Country Match │    │ • Germany       │
│ • Roadmap Gen   │    │ • AI Roadmaps   │    │ • UK Skilled    │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 🧪 **Testing**

### Run Backend Tests
```bash
cd backend
python -m pytest test_*.py -v
```

### Test Individual Calculators
```bash
# Test Canada CRS Calculator
python test_canada_crs_calculator.py

# Test Australia SkillSelect
python test_australia_skillselect_calculator.py

# Test Germany Blue Card
python test_germany_bluecard_checker.py

# Test UK Skilled Worker
python test_uk_skilled_worker_calculator.py
```

## 📈 **Sample Results**

### Canada Express Entry Assessment
```json
{
  "country": "Canada",
  "program": "Express Entry",
  "points": 476,
  "max_points": 1200,
  "eligibility": "Likely",
  "factors": {
    "core_human_capital": 460,
    "skill_transferability": 16,
    "additional_factors": 0
  }
}
```

### Australia SkillSelect Assessment  
```json
{
  "country": "Australia",
  "program": "Skilled Independent (189)",
  "points": 75,
  "min_points": 65,
  "eligibility": "Eligible",
  "pathway_recommendations": ["189", "190", "491"]
}
```

## 🔧 **Configuration**

### Environment Variables
```bash
# Optional: For AI Roadmap Generation
GEMINI_API_KEY=your_gemini_api_key_here
```

### File Structure
```
skillport-ai/
├── backend/
│   ├── app/
│   │   ├── services/          # Immigration calculators
│   │   ├── models/            # Pydantic user profiles  
│   │   ├── data/              # Immigration data & rules
│   │   └── main.py            # FastAPI application
│   ├── requirements.txt
│   └── test_*.py              # Comprehensive tests
├── frontend/
│   ├── src/
│   │   ├── components/        # React components
│   │   ├── api.js             # API integration
│   │   └── App.jsx            # Main application
│   ├── package.json
│   └── vite.config.js
└── README.md
```

## 🏆 **Hackathon Highlights**

### ✅ **Production-Ready Features**
- **100% Accurate Calculations** - Uses official government formulas
- **Comprehensive Testing** - 50+ test cases covering all scenarios
- **Real Immigration Data** - 2025 salary thresholds, latest policy updates
- **Professional UI/UX** - Clean, responsive design
- **Robust Error Handling** - Graceful fallbacks and validation

### ✅ **Technical Excellence**
- **Modern Tech Stack** - FastAPI, React, Pydantic V2
- **Clean Architecture** - Modular, testable, maintainable code
- **API Documentation** - Auto-generated OpenAPI docs
- **Type Safety** - Full TypeScript-style validation with Pydantic
- **Performance Optimized** - Efficient algorithms and caching

## 📋 **API Endpoints**

### Core Endpoints
- `POST /api/parse-resume` - Resume parsing and analysis
- `POST /api/complete-profile` - Full immigration assessment  
- `POST /api/generate-roadmap` - AI-powered action plans
- `GET /api/countries` - Available countries and programs
- `GET /api/health` - System health check

### Calculator Endpoints
- `GET /api/countries/{country}` - Country-specific requirements
- `GET /api/occupations` - In-demand occupations database
- `GET /api/stats` - Platform statistics and capabilities

## 🎯 **Immigration Programs Supported**

### 🇨🇦 **Canada**
- **Express Entry** (Federal Skilled Worker, Canadian Experience Class, Federal Skilled Trades)
- **Provincial Nominee Programs** (PNP)
- **Quebec Skilled Worker** (QSW)

### 🇦🇺 **Australia** 
- **Skilled Independent** (Subclass 189)
- **Skilled Nominated** (Subclass 190)
- **Skilled Regional** (Subclass 491)

### 🇩🇪 **Germany**
- **EU Blue Card** (High-skilled professionals)
- **Skilled Immigration Act** (FEG)
- **IT Specialist Provision**

### 🇬🇧 **United Kingdom**
- **Skilled Worker Visa** (Points-based system)
- **Global Talent Visa** (Exceptional talent)
- **Innovator Founder Visa**

## 🤝 **Contributing**

This project was built for the VisaVerse AI Hackathon 2025. The codebase is production-ready and can be extended with additional countries and immigration programs.

## 📄 **License**

MIT License - See LICENSE file for details.

## 🏅 **Hackathon Team**

Built with ❤️ for helping people navigate immigration processes worldwide.

---

**🎯 Ready to assess your immigration eligibility? Upload your resume and get started!**