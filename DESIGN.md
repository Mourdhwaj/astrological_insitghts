# Design Document: Astrological Insight Generator

## Overview

This document describes the design choices, architecture, and implementation details of the Astrological Insight Generator service.

## System Architecture

### High-Level Design

```
┌─────────────┐
│   Client    │
│  (API/CLI)  │
└──────┬──────┘
       │
       ▼
┌─────────────────────────────────┐
│      FastAPI REST API           │
│      (api.py)                   │
└──────┬──────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│   Zodiac Calculator             │
│   (zodiac_calculator.py)        │
└──────┬──────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│   Astrological Logic            │
│   (astrological_logic.py)      │
└──────┬──────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│   LLM Service                   │
│   (llm_service.py)              │
│   └─ LangChain Integration      │
└──────┬──────────────────────────┘
       │
       ▼
┌─────────────────────────────────┐
│   Cache Layer                   │
│   (cache.py)                    │
└─────────────────────────────────┘
```

## Module Design

### 1. Zodiac Calculator (`zodiac_calculator.py`)

**Purpose**: Calculate zodiac sign from birth date and provide zodiac-related information.

**Key Components**:
- `ZodiacCalculator` class with static methods
- Zodiac sign date ranges (Western astrology)
- Element mapping (Fire, Earth, Air, Water)
- Modality mapping (Cardinal, Fixed, Mutable)
- Traits dictionary for each sign

**Design Decisions**:
- Used Western astrology for simplicity (easily extensible to Vedic)
- Static methods for stateless operations
- Comprehensive traits dictionary for LLM context

**Extensibility**:
- Can add Panchang calculation for Vedic astrology
- Can integrate with astronomical libraries for precise calculations
- Can add ascendant/rising sign calculation with birth time and location

### 2. Astrological Logic (`astrological_logic.py`)

**Purpose**: Generate base astrological context and rules for insight generation.

**Key Components**:
- Day-of-week themes
- Element-based guidance
- Base insight structure generation
- Prompt template generation

**Design Decisions**:
- Simplified rule base for demonstration
- Day-of-week themes add variety to daily insights
- Element-based guidance provides structure
- Templates designed for LLM prompt engineering

**Extensibility**:
- Can add planetary positions and aspects
- Can integrate real-time astrological data
- Can add transit calculations
- Can incorporate Panchang elements (tithi, nakshatra, etc.)

### 3. LLM Service (`llm_service.py`)

**Purpose**: Generate personalized insights using LangChain and LLMs.

**Key Components**:
- LangChain integration with Groq (free LLM access)
- Mock LLM fallback when API key unavailable
- Multilingual support (English/Hindi)
- Prompt engineering for astrological insights

**Design Decisions**:
- LangChain chosen for flexibility and extensibility
- Groq selected for free access to powerful LLMs (Llama 3.3 70B, Mixtral)
- Mock LLM ensures service works without API key
- Temperature set to 0.7 for creative but consistent output
- System message defines AI persona

**Extensibility**:
- Easy to swap Groq with other LangChain providers (OpenAI, Anthropic, etc.)
- Can add HuggingFace models
- Can implement local LLM support
- Translation function stubbed for IndicTrans2/NLLB integration

### 4. Cache Module (`cache.py`)

**Purpose**: Cache daily insights to avoid redundant LLM calls.

**Key Components**:
- In-memory cache with TTL
- MD5-based cache keys
- Cache statistics

**Design Decisions**:
- Simple in-memory cache for demonstration
- 24-hour TTL aligns with daily insights
- Cache key includes zodiac, name, and date for personalization

**Extensibility**:
- Can replace with Redis for distributed systems
- Can add database persistence
- Can implement cache warming strategies
- Can add cache invalidation policies

### 5. API Module (`api.py`)

**Purpose**: REST API interface using FastAPI.

**Key Components**:
- FastAPI application
- Request/response models (Pydantic)
- Error handling
- CORS middleware

**Design Decisions**:
- FastAPI chosen for modern async support and auto-documentation
- Pydantic models ensure type safety and validation
- CORS enabled for web client integration
- Health check endpoint for monitoring

**Endpoints**:
- `POST /predict`: Main insight generation endpoint
- `GET /health`: Health check with cache stats
- `GET /zodiac/{date}`: Zodiac information endpoint

### 6. CLI Module (`main.py`)

**Purpose**: Command-line interface for direct usage.

**Key Components**:
- Argument parsing
- JSON and text output formats
- Cache control

**Design Decisions**:
- argparse for standard CLI interface
- Multiple output formats for flexibility
- Cache can be disabled for testing

## Data Flow

### Request Flow

1. **Input Validation**: Pydantic models validate birth details
2. **Zodiac Calculation**: Birth date → Zodiac sign + element
3. **Cache Check**: Look for existing insight for today
4. **Context Generation**: Create astrological context (traits, themes, guidance)
5. **LLM Prompt**: Construct prompt with context
6. **Insight Generation**: LLM generates personalized insight
7. **Caching**: Store result in cache
8. **Response**: Return formatted insight

### Error Handling

- Input validation errors return 400 Bad Request
- Zodiac calculation errors handled gracefully
- LLM errors fall back to mock LLM
- General errors return 500 with error message

## Technology Choices

### Python
- **Rationale**: Excellent ecosystem for ML/AI, easy integration with LangChain
- **Version**: Python 3.8+ for modern features

### FastAPI
- **Rationale**: Modern, fast, async support, automatic OpenAPI docs
- **Alternative Considered**: Flask (chose FastAPI for better async and validation)

### LangChain
- **Rationale**: Abstraction layer for LLM integration, easy to swap providers
- **Alternative Considered**: Direct Groq SDK (chose LangChain for extensibility)

### Groq
- **Rationale**: Free access to powerful LLMs (Llama 3.3 70B, Mixtral), fast inference
- **Models**: llama-3.3-70b-versatile (default), mixtral-8x7b-32768, gemma2-9b-it

### Pydantic
- **Rationale**: Type-safe data validation, automatic API documentation
- **Version**: v2 for modern features

### Pytz
- **Rationale**: Timezone handling for future Panchang integration
- **Usage**: Currently minimal, ready for location-based calculations

## Extensibility Points

### 1. Panchang Integration

**Location**: `zodiac_calculator.py`

**Implementation**:
```python
def calculate_panchang(birth_date, birth_time, birth_place):
    # Use Panchang API or library
    # Calculate tithi, nakshatra, yoga, karana
    # Return Panchang data
```

### 2. Vector Store Integration

**Location**: `llm_service.py`

**Implementation**:
```python
from langchain.vectorstores import Chroma
from langchain.embeddings import HuggingFaceEmbeddings  # or Groq embeddings

def retrieve_astrological_context(query):
    # Search vector store for relevant astrological texts
    # Return context for RAG
```

### 3. Advanced Translation

**Location**: `llm_service.py`

**Implementation**:
```python
from indicTrans import IndicTrans

def translate_insight(insight, target_language):
    # Use IndicTrans2 for Hindi translation
    # Or use NLLB for multiple languages
```

### 4. User Profiles

**Location**: New module `user_profiles.py`

**Implementation**:
```python
class UserProfile:
    def __init__(self, user_id):
        self.preferences = {}
        self.history = []
    
    def personalize_insight(self, base_insight):
        # Adjust insight based on user preferences
        # Use past interactions for personalization
```

## Performance Considerations

### Caching Strategy
- Daily insights cached for 24 hours
- Reduces LLM API calls significantly
- Cache key includes user name for personalization

### LLM Optimization
- Mock LLM used when API key unavailable
- Prompt engineering for concise outputs
- Temperature tuning for consistency

### Scalability
- Stateless design allows horizontal scaling
- Cache can be moved to Redis for distributed systems
- Database can be added for persistence

## Security Considerations

### Input Validation
- Pydantic models validate all inputs
- Date/time format validation
- Language code validation

### API Security
- CORS configured (should be restricted in production)
- No authentication (should be added for production)
- Error messages don't expose internal details

## Testing Strategy

### Unit Tests (Future)
- Zodiac calculation tests
- Cache functionality tests
- LLM service mock tests

### Integration Tests (Future)
- API endpoint tests
- End-to-end flow tests
- Error handling tests

### Manual Testing
- CLI tool testing
- API endpoint testing via curl
- Different zodiac signs and languages

## Deployment Considerations

### Environment Variables
- `GROQ_API_KEY`: Required for LLM features (get free key from https://console.groq.com/)
- Can add database connection strings
- Can add Redis connection for distributed cache

### Docker (Future)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Production Recommendations
- Add authentication/authorization
- Use environment-specific configurations
- Add logging and monitoring
- Implement rate limiting
- Use production-grade cache (Redis)
- Add database for persistence
- Set up CI/CD pipeline

## Conclusion

The system is designed with modularity and extensibility in mind. Each component can be enhanced or replaced without affecting others. The use of LangChain makes it easy to integrate different LLM providers, and the modular structure allows for easy addition of Panchang data, vector stores, and advanced features.

