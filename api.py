"""
REST API Module
FastAPI-based REST API for astrological insight generation.
"""

# Load environment variables from .env file
try:
    from dotenv import load_dotenv
    import os as os_module
    # Load .env file from the current directory
    env_path = os_module.path.join(os_module.path.dirname(__file__), '.env')
    load_dotenv(dotenv_path=env_path)
    # Also try loading from current working directory
    load_dotenv()
except ImportError:
    # python-dotenv not installed, try manual read
    pass

# Fallback: Manual .env file reading (handles BOM and encoding issues)
try:
    import os as os_module
    from pathlib import Path
    env_file = Path(os_module.path.dirname(__file__)) / '.env'
    if not env_file.exists():
        env_file = Path('.env')  # Try current directory
    
    if env_file.exists():
        with open(env_file, 'r', encoding='utf-8-sig') as f:  # utf-8-sig handles BOM
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    key = key.strip()
                    value = value.strip().strip('"').strip("'")
                    if key and value:
                        os_module.environ[key] = value
except Exception:
    pass

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
from datetime import datetime

from models import BirthDetails, AstrologicalInsight, HealthCheck
from zodiac_calculator import ZodiacCalculator
from astrological_logic import AstrologicalLogic
from llm_service import LLMService
from cache import InsightCache


# Initialize FastAPI app
app = FastAPI(
    title="Astrological Insight Generator",
    description="Generate personalized daily astrological insights based on birth details",
    version="1.0.0",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
llm_service = LLMService()
cache = InsightCache(ttl_hours=24)


@app.get("/", response_model=dict)
async def root():
    """Root endpoint with API information."""
    return {
        "message": "Astrological Insight Generator API",
        "version": "1.0.0",
        "status": "running",
        "endpoints": {
            "POST /predict": "Generate astrological insight",
            "GET /health": "Health check",
            "GET /docs": "API documentation (Swagger UI)",
            "GET /redoc": "API documentation (ReDoc)",
        },
        "example_request": {
            "url": "/predict",
            "method": "POST",
            "body": {
                "name": "Mourdhwaj Kumar",
                "birth_date": "2000-07-01",
                "birth_time": "12:00",
                "birth_place": "India",
                "language": "en"
            }
        }
    }


@app.post("/predict", response_model=AstrologicalInsight)
async def predict_insight(birth_details: BirthDetails):
    """
    Generate personalized astrological insight.
    
    Args:
        birth_details: Birth details including name, date, time, place, and language
        
    Returns:
        Astrological insight with zodiac sign and personalized message
    """
    try:
        # Check cache first
        today = datetime.now().strftime("%Y-%m-%d")
        cached_result = cache.get(
            zodiac_sign="",  # Will be determined after calculation
            user_name=birth_details.name,
            date=today
        )
        
        # Calculate zodiac sign
        zodiac_info = ZodiacCalculator.calculate_zodiac(
            birth_details.birth_date,
            birth_details.birth_time
        )
        
        # Check cache with actual zodiac sign
        cached_result = cache.get(
            zodiac_sign=zodiac_info["sign"],
            user_name=birth_details.name,
            date=today
        )
        
        if cached_result:
            return AstrologicalInsight(
                zodiac=zodiac_info["sign"],
                element=zodiac_info["element"],
                insight=cached_result.get("insight", ""),
                language=birth_details.language,
                user_name=birth_details.name,
                birth_date=birth_details.birth_date,
                cached=True,
            )
        
        # Generate new insight
        insight_text = llm_service.generate_insight(
            zodiac_info=zodiac_info,
            user_name=birth_details.name,
            language=birth_details.language
        )
        
        # Cache the result
        cache.set(
            zodiac_sign=zodiac_info["sign"],
            insight_data={
                "insight": insight_text,
                "language": birth_details.language,
            },
            user_name=birth_details.name,
            date=today
        )
        
        return AstrologicalInsight(
            zodiac=zodiac_info["sign"],
            element=zodiac_info["element"],
            insight=insight_text,
            language=birth_details.language,
            user_name=birth_details.name,
            birth_date=birth_details.birth_date,
            cached=False,
        )
        
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@app.get("/health", response_model=HealthCheck)
async def health_check():
    """Health check endpoint."""
    return HealthCheck(
        status="healthy",
        timestamp=datetime.now().isoformat(),
        cache_stats=cache.get_stats(),
    )


@app.get("/zodiac/{birth_date}")
async def get_zodiac(birth_date: str):
    """
    Get zodiac sign information for a birth date.
    
    Args:
        birth_date: Date in YYYY-MM-DD format
        
    Returns:
        Zodiac sign information
    """
    try:
        zodiac_info = ZodiacCalculator.calculate_zodiac(birth_date)
        traits = ZodiacCalculator.get_zodiac_traits(zodiac_info["sign"])
        
        return {
            "zodiac_sign": zodiac_info["sign"],
            "element": zodiac_info["element"],
            "modality": zodiac_info.get("modality", "Unknown"),
            "traits": traits,
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    # Use 127.0.0.1 for localhost access (0.0.0.0 binds to all interfaces but can't be accessed directly)
    print("\n" + "="*60)
    print("Starting Astrological Insight API Server")
    print("="*60)
    print(f"Server running at: http://127.0.0.1:8000")
    print(f"API Documentation: http://127.0.0.1:8000/docs")
    print(f"Alternative URL: http://localhost:8000")
    print("="*60)
    print("Press Ctrl+C to stop the server\n")
    uvicorn.run(app, host="127.0.0.1", port=8000)

