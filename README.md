# 🕵️ The Profiler - Complete Edition

AI-powered resume parser with reasoning agents that extract structured data and discover hidden skills.

## 📁 Project Structure

```
profiler_complete/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── config/
│   └── settings.py                # Configuration management
├── models/
│   └── schemas.py                 # Pydantic data models
├── agents/
│   ├── tool_selector.py           # Strategic tool selection agent
│   └── profile_extractor.py       # Profile extraction with fallback
├── tools/
│   ├── pdf_handler.py             # PDF text & image extraction
│   └── vision_ocr.py              # Enhanced OCR with Ollama
├── pipeline/
│   └── agent_pipeline.py          # Main orchestration with logging
└── ui/
    └── styles.py                  # Complete CSS styling
```

## ✨ Features

- **🧠 Reasoning Agents**: DSPy-powered decision making
- **⚡ The Speed**: Direct text layer extraction
- **👁️ The Vision**: Typhoon OCR for scanned documents
- **🔀 Hybrid Mode**: Best of both strategies
- **🎯 Hidden Skills Discovery**: AI infers latent competencies
- **📊 KPI Tracking**: Parse <2s, discover 3+ hidden skills
- **📝 Comprehensive Logging**: Real-time agent reasoning
- **🎨 Beautiful UI**: Gradient cards, animated tags

## 🚀 Quick Start

```bash
cd profiler_complete
pip install -r requirements.txt
streamlit run app.py
```

## 📋 Requirements

- Python 3.8+
- Ollama server running with models:
  - Vision: scb10x/typhoon-ocr1.5-3b
  - Text: gemma3:12b

## 🎯 Key Performance Indicators (KPIs)

- **KR1**: Parse resumes in < 2 seconds
- **KR2**: Discover 3+ hidden skills per profile

## 🏗️ The 3 Pillars

1. **⚡ The Speed** - Direct text layer extraction for digital PDFs
2. **👁️ The Vision** - Typhoon OCR for scanned documents
3. **🏗️ The Structure** - DSPy intelligence for reasoning

## 💡 Agent Decision Process

The tool selector agent analyzes:
- Text layer quality (character count, encoding)
- Document complexity (pages, file size)
- KPI constraints (must complete within 2 seconds)

Then selects optimal strategy: Speed, Vision, or Hybrid

## 🔧 Configuration

Update API endpoints in the sidebar:
- Vision API URL
- Text API URL
- API Key (if required)
- Model names

## 📊 Output Format

Structured JSON with:
- Contact information
- Academic profile
- Hard skills (technical)
- Soft skills (personality)
- Interests & hobbies
- Hidden skills (AI-inferred competencies)

## 🎨 UI Components

- Agent info box with mission statement
- KPI cards with color-coded status
- Reasoning box showing agent logic
- Real-time logging with timestamps
- Skill tags with gradient styling
- Tabbed interface for detailed results

## 🛡️ Safety Features

- Thread-safe DSPy initialization
- Comprehensive error handling
- Intelligent fallback mechanisms
- Manual extraction when AI parsing fails
- OCR validation and warnings

## 📝 License

MIT License - Feel free to use and modify!

---

Created with ❤️ using DSPy, Streamlit, and Ollama
