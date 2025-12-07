"""
CLI Entry Point
Command-line interface for astrological insight generation.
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

import argparse
import json
import sys
from datetime import datetime

from zodiac_calculator import ZodiacCalculator
from astrological_logic import AstrologicalLogic
from llm_service import LLMService
from cache import InsightCache


def main():
    """Main CLI function."""
    parser = argparse.ArgumentParser(
        description="Generate personalized astrological insights"
    )
    parser.add_argument(
        "--name",
        type=str,
        default="Mourdhwaj Kumar",
        help="User's name (default: Mourdhwaj Kumar)"
    )
    parser.add_argument(
        "--birth-date",
        type=str,
        default="2000-07-01",
        help="Birth date in YYYY-MM-DD format (default: 2000-07-01)"
    )
    parser.add_argument(
        "--birth-time",
        type=str,
        default=None,
        help="Birth time in HH:MM format (24-hour)"
    )
    parser.add_argument(
        "--birth-place",
        type=str,
        default=None,
        help="Birth place/location"
    )
    parser.add_argument(
        "--language",
        type=str,
        default="en",
        choices=["en", "hi"],
        help="Output language (en or hi)"
    )
    parser.add_argument(
        "--format",
        type=str,
        default="json",
        choices=["json", "text"],
        help="Output format (json or text)"
    )
    parser.add_argument(
        "--no-cache",
        action="store_true",
        help="Disable caching"
    )
    
    args = parser.parse_args()
    
    try:
        # Calculate zodiac sign
        zodiac_info = ZodiacCalculator.calculate_zodiac(
            args.birth_date,
            args.birth_time
        )
        
        # Initialize services
        llm_service = LLMService()
        cache = InsightCache(ttl_hours=24)
        
        # Check cache if enabled
        insight_text = None
        cached = False
        
        if not args.no_cache:
            today = datetime.now().strftime("%Y-%m-%d")
            cached_result = cache.get(
                zodiac_sign=zodiac_info["sign"],
                user_name=args.name,
                date=today
            )
            
            if cached_result:
                insight_text = cached_result.get("insight", "")
                cached = True
        
        # Generate insight if not cached
        if not insight_text:
            insight_text = llm_service.generate_insight(
                zodiac_info=zodiac_info,
                user_name=args.name,
                language=args.language
            )
            
            # Cache the result
            if not args.no_cache:
                cache.set(
                    zodiac_sign=zodiac_info["sign"],
                    insight_data={
                        "insight": insight_text,
                        "language": args.language,
                    },
                    user_name=args.name,
                    date=datetime.now().strftime("%Y-%m-%d")
                )
        
        # Format output
        result = {
            "zodiac": zodiac_info["sign"],
            "element": zodiac_info["element"],
            "insight": insight_text,
            "language": args.language,
            "user_name": args.name,
            "birth_date": args.birth_date,
            "cached": cached,
        }
        
        if args.format == "json":
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            print(f"\n🌟 Astrological Insight for {args.name} ({zodiac_info['sign']})")
            print("=" * 60)
            print(f"\n{insight_text}\n")
            print("=" * 60)
            print(f"\nZodiac: {zodiac_info['sign']} ({zodiac_info['element']})")
            if cached:
                print("(Result from cache)")
        
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

