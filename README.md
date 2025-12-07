# 🌟 Astrological Insight Generator

A service that generates personalized daily astrological insights based on user birth details, using zodiac logic and LLM-based language generation.

## 📋 Features

- **Zodiac Sign Calculation**: Automatically determines zodiac sign from birth date
- **LLM-Powered Insights**: Uses LangChain with Groq (free LLM access) to generate personalized insights
- **Multilingual Support**: Supports English and Hindi output
- **Caching**: Simple caching mechanism for daily insights
- **REST API**: FastAPI-based REST API for easy integration
- **CLI Tool**: Command-line interface for direct usage
- **Modular Design**: Easy to extend with real Panchang data or other LLMs

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd MyNakshAssignment
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. (Recommended) Set up Groq API key for LLM features (free access):
   - Get a free API key from [Groq Console](https://console.groq.com/)
   - Set it as an environment variable:
   ```bash
   export GROQ_API_KEY="your-groq-api-key-here"
   ```
   
   Or create a `.env` file:
   ```
   GROQ_API_KEY=your-groq-api-key-here
   ```

**Note**: The service works without an API key using a mock LLM, but insights will be simpler. Groq provides free access to powerful LLMs like Llama 3.3 70B.

**Getting a Groq API Key (Free)**:
1. Visit [Groq Console](https://console.groq.com/)
2. Sign up for a free account
3. Navigate to API Keys section
4. Create a new API key
5. Copy and set it as `GROQ_API_KEY` environment variable

### Running the REST API

Start the FastAPI server:
```bash
python api.py
```

Or using uvicorn directly:
```bash
uvicorn api:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

### API Endpoints

#### 1. Generate Insight (POST `/predict`)

Generate a personalized astrological insight.

**Request:**
```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Mourdhwaj Kumar",
    "birth_date": "2000-07-01",
    "birth_time": "12:00",
    "birth_place": "India",
    "language": "en"
  }'
```

**Response:**
```json
{
  "zodiac": "Cancer",
  "element": "Water",
  "insight": "Mourdhwaj Kumar, Today, as a Cancer, your intuitive nature will help you navigate new beginnings and fresh starts. Trust your intuition and nurture relationships.",
  "language": "en",
  "user_name": "Mourdhwaj Kumar",
  "birth_date": "2000-07-01",
  "cached": false
}
```

#### 2. Health Check (GET `/health`)

Check service health and cache statistics.

```bash
curl http://localhost:8000/health
```

#### 3. Get Zodiac Info (GET `/zodiac/{birth_date}`)

Get zodiac sign information for a birth date.

```bash
curl http://localhost:8000/zodiac/2000-07-01
```

#### 4. API Documentation

Interactive API documentation available at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Using the CLI Tool

Generate insights from the command line:

```bash
python main.py --name "Mourdhwaj Kumar" --birth-date "2000-07-01" --language en
```

Or use defaults (Mourdhwaj Kumar, 2000-07-01):
```bash
python main.py
```

**Options:**
- `--name`: User's name (default: Mourdhwaj Kumar)
- `--birth-date`: Birth date in YYYY-MM-DD format (default: 2000-07-01)
- `--birth-time`: Birth time in HH:MM format (optional)
- `--birth-place`: Birth place (optional)
- `--language`: Output language - `en` or `hi` (default: `en`)
- `--format`: Output format - `json` or `text` (default: `json`)
- `--no-cache`: Disable caching

**Example Output (JSON):**
```json
{
  "zodiac": "Cancer",
  "element": "Water",
  "insight": "Mourdhwaj Kumar, Today, as a Cancer, your intuitive nature will help you navigate new beginnings and fresh starts. Trust your intuition and nurture relationships.",
  "language": "en",
  "user_name": "Mourdhwaj Kumar",
  "birth_date": "2000-07-01",
  "cached": false
}
```

## 🏗️ Architecture

### Project Structure

```
MyNakshAssignment/
├── api.py                 # FastAPI REST API
├── main.py                # CLI entry point
├── zodiac_calculator.py   # Zodiac sign calculation logic
├── astrological_logic.py  # Simplified astrological rules
├── llm_service.py         # LangChain LLM integration
├── cache.py               # Caching mechanism
├── models.py              # Pydantic data models
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

### Module Descriptions

1. **zodiac_calculator.py**: 
   - Calculates zodiac sign from birth date
   - Provides zodiac traits and characteristics
   - Maps elements (Fire, Earth, Air, Water) and modalities

2. **astrological_logic.py**:
   - Simplified rule base for daily predictions
   - Day-of-week themes and element-based guidance
   - Generates base insight structure for LLM prompts

3. **llm_service.py**:
   - LangChain integration for LLM-based insight generation
   - Supports Groq API (free LLM access) or mock LLM fallback
   - Handles multilingual output (English/Hindi)

4. **cache.py**:
   - Simple in-memory caching with TTL
   - Prevents redundant LLM calls for same day
   - Cache statistics and management

5. **api.py**:
   - FastAPI REST API with multiple endpoints
   - Request validation using Pydantic models
   - Error handling and CORS support

6. **main.py**:
   - Command-line interface
   - Supports JSON and text output formats
   - Cache control options

## 🔧 Configuration

### Environment Variables

- `GROQ_API_KEY`: Groq API key for LLM features (optional, get free key from https://console.groq.com/)

### Extensibility Points

The system is designed for easy extension:

1. **Panchang Integration**: 
   - Add Panchang calculation in `zodiac_calculator.py`
   - Extend `AstrologicalLogic` with Panchang-based rules

2. **Different LLMs**:
   - Modify `LLMService` to support other LangChain LLM providers
   - Add HuggingFace, Anthropic, or local model support

3. **Translation Services**:
   - Enhance `translate_insight()` in `llm_service.py`
   - Integrate IndicTrans2, NLLB, or other translation services

4. **Vector Store**:
   - Add vector database integration for astrological corpus retrieval
   - Implement RAG (Retrieval-Augmented Generation) in `llm_service.py`

5. **User Profiles**:
   - Extend caching to store user preferences
   - Add personalization scoring based on past interactions

## 📊 Design Choices

### Models Used

- **Zodiac Calculation**: Western astrology (simplified date ranges)
- **LLM**: Groq (Llama 3.3 70B or Mixtral) via LangChain (with mock fallback)
- **Framework**: FastAPI for REST API, Pydantic for validation

### Data Flow

1. User provides birth details (name, date, time, place)
2. Zodiac sign is calculated from birth date
3. Base astrological context is generated (traits, daily theme, element)
4. LLM prompt is constructed with context
5. LLM generates personalized insight (or mock insight if no API key)
6. Result is cached for the day
7. Response is returned in requested language

### Assumptions

- Western zodiac system (can be extended to Vedic/Panchang)
- Daily insights are valid for 24 hours (cache TTL)
- Birth time is optional (used for future Panchang integration)
- Mock LLM provides basic insights when API key is unavailable

## 🧪 Testing

### Manual Testing

Test the API with curl:

```bash
# Test prediction endpoint
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Mourdhwaj Kumar",
    "birth_date": "2000-07-01",
    "birth_time": "12:00",
    "birth_place": "India",
    "language": "en"
  }'

# Test health endpoint
curl http://localhost:8000/health

# Test zodiac endpoint
curl http://localhost:8000/zodiac/2000-07-01
```

### CLI Testing

```bash
# Use defaults (Mourdhwaj Kumar, 2000-07-01)
python main.py

# JSON output
python main.py --name "Mourdhwaj Kumar" --birth-date "2000-07-01" --format json

# Text output
python main.py --name "Mourdhwaj Kumar" --birth-date "2000-07-01" --format text

# Hindi output
python main.py --name "Mourdhwaj Kumar" --birth-date "2000-07-01" --language hi
```

## 🎯 Future Enhancements

- [ ] Integration with real Panchang API for Vedic astrology
- [ ] Support for multiple zodiac systems (Western, Vedic, Chinese)
- [ ] Vector store for astrological corpus retrieval
- [ ] User profile system with preference learning
- [ ] Advanced translation using IndicTrans2 or NLLB
- [ ] Database persistence for caching and user data
- [ ] Authentication and user management
- [ ] Batch processing for multiple users
- [ ] Historical insight tracking

## 📝 License

This project is provided as-is for the assignment.

## 👤 Author

Built for MyNaksh Assignment

