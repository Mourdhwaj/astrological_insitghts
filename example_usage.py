"""
Example Usage Script
Demonstrates how to use the astrological insight generator programmatically.
"""

from zodiac_calculator import ZodiacCalculator
from astrological_logic import AstrologicalLogic
from llm_service import LLMService
from cache import InsightCache


def example_basic_usage():
    """Basic example of generating an insight."""
    print("=" * 60)
    print("Example 1: Basic Usage")
    print("=" * 60)
    
    # Birth details
    birth_date = "2000-07-01"
    birth_time = "14:30"
    user_name = "Mourdhwaj Kumar"
    
    # Calculate zodiac
    zodiac_info = ZodiacCalculator.calculate_zodiac(birth_date, birth_time)
    print(f"\nZodiac Sign: {zodiac_info['sign']}")
    print(f"Element: {zodiac_info['element']}")
    print(f"Modality: {zodiac_info.get('modality', 'N/A')}")
    
    # Get traits
    traits = ZodiacCalculator.get_zodiac_traits(zodiac_info['sign'])
    print(f"\nKeywords: {', '.join(traits['keywords'])}")
    print(f"Strengths: {', '.join(traits['strengths'])}")
    
    # Generate insight
    llm_service = LLMService()
    insight = llm_service.generate_insight(
        zodiac_info=zodiac_info,
        user_name=user_name,
        language="en"
    )
    
    print(f"\nInsight: {insight}\n")


def example_with_caching():
    """Example demonstrating caching functionality."""
    print("=" * 60)
    print("Example 2: Caching")
    print("=" * 60)
    
    birth_date = "1990-05-15"
    user_name = "Amit"
    
    zodiac_info = ZodiacCalculator.calculate_zodiac(birth_date)
    llm_service = LLMService()
    cache = InsightCache(ttl_hours=24)
    
    # First call - not cached
    print("\nFirst call (not cached):")
    insight1 = llm_service.generate_insight(
        zodiac_info=zodiac_info,
        user_name=user_name,
        language="en"
    )
    print(f"Insight: {insight1}")
    
    # Cache the result
    cache.set(
        zodiac_sign=zodiac_info['sign'],
        insight_data={"insight": insight1, "language": "en"},
        user_name=user_name
    )
    
    # Second call - from cache
    print("\nSecond call (from cache):")
    cached_insight = cache.get(
        zodiac_sign=zodiac_info['sign'],
        user_name=user_name
    )
    if cached_insight:
        print(f"Insight: {cached_insight['insight']}")
        print("(Retrieved from cache)")
    
    # Cache stats
    stats = cache.get_stats()
    print(f"\nCache Stats: {stats}\n")


def example_multilingual():
    """Example demonstrating multilingual support."""
    print("=" * 60)
    print("Example 3: Multilingual Support")
    print("=" * 60)
    
    birth_date = "1992-11-10"
    user_name = "Priya"
    
    zodiac_info = ZodiacCalculator.calculate_zodiac(birth_date)
    llm_service = LLMService()
    
    # English insight
    print("\nEnglish Insight:")
    insight_en = llm_service.generate_insight(
        zodiac_info=zodiac_info,
        user_name=user_name,
        language="en"
    )
    print(f"{insight_en}\n")
    
    # Hindi insight
    print("Hindi Insight:")
    insight_hi = llm_service.generate_insight(
        zodiac_info=zodiac_info,
        user_name=user_name,
        language="hi"
    )
    print(f"{insight_hi}\n")


def example_astrological_context():
    """Example showing astrological context generation."""
    print("=" * 60)
    print("Example 4: Astrological Context")
    print("=" * 60)
    
    birth_date = "1988-03-25"
    zodiac_info = ZodiacCalculator.calculate_zodiac(birth_date)
    
    # Get base insight structure
    base_insight = AstrologicalLogic.generate_base_insight(
        zodiac_info,
        user_name="Rahul"
    )
    
    print(f"\nZodiac: {base_insight['zodiac_sign']}")
    print(f"Element: {base_insight['element']}")
    print(f"Daily Theme: {base_insight['daily_theme']}")
    print(f"Strength Focus: {base_insight['strength_focus']}")
    print(f"Challenge Awareness: {base_insight['challenge_awareness']}")
    print(f"Element Energy: {base_insight['element_energy']}")
    print(f"Element Focus: {base_insight['element_focus']}")
    print(f"Element Advice: {base_insight['element_advice']}\n")


if __name__ == "__main__":
    print("\n🌟 Astrological Insight Generator - Examples\n")
    
    try:
        example_basic_usage()
        example_with_caching()
        example_multilingual()
        example_astrological_context()
        
        print("=" * 60)
        print("All examples completed successfully!")
        print("=" * 60)
    except Exception as e:
        print(f"\nError running examples: {e}")
        import traceback
        traceback.print_exc()

