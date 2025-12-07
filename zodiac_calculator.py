"""
Zodiac Sign Calculator Module
Calculates zodiac sign from birth date and time.
"""

from datetime import datetime
from typing import Optional
try:
    import pytz
except ImportError:
    pytz = None  # Optional - only needed for timezone conversions


class ZodiacCalculator:
    """Calculate zodiac sign from birth date and time."""
    
    # Zodiac sign date ranges (simplified - using Western astrology)
    ZODIAC_SIGNS = [
        ("Capricorn", (12, 22), (1, 19)),
        ("Aquarius", (1, 20), (2, 18)),
        ("Pisces", (2, 19), (3, 20)),
        ("Aries", (3, 21), (4, 19)),
        ("Taurus", (4, 20), (5, 20)),
        ("Gemini", (5, 21), (6, 20)),
        ("Cancer", (6, 21), (7, 22)),
        ("Leo", (7, 23), (8, 22)),
        ("Virgo", (8, 23), (9, 22)),
        ("Libra", (9, 23), (10, 22)),
        ("Scorpio", (10, 23), (11, 21)),
        ("Sagittarius", (11, 22), (12, 21)),
    ]
    
    # Element associations for each zodiac sign
    ELEMENT_MAP = {
        "Aries": "Fire",
        "Taurus": "Earth",
        "Gemini": "Air",
        "Cancer": "Water",
        "Leo": "Fire",
        "Virgo": "Earth",
        "Libra": "Air",
        "Scorpio": "Water",
        "Sagittarius": "Fire",
        "Capricorn": "Earth",
        "Aquarius": "Air",
        "Pisces": "Water",
    }
    
    # Modality (quality) associations
    MODALITY_MAP = {
        "Aries": "Cardinal",
        "Taurus": "Fixed",
        "Gemini": "Mutable",
        "Cancer": "Cardinal",
        "Leo": "Fixed",
        "Virgo": "Mutable",
        "Libra": "Cardinal",
        "Scorpio": "Fixed",
        "Sagittarius": "Mutable",
        "Capricorn": "Cardinal",
        "Aquarius": "Fixed",
        "Pisces": "Mutable",
    }
    
    @staticmethod
    def calculate_zodiac(birth_date: str, birth_time: Optional[str] = None) -> dict:
        """
        Calculate zodiac sign from birth date.
        
        Args:
            birth_date: Date in format "YYYY-MM-DD"
            birth_time: Optional time in format "HH:MM"
            
        Returns:
            Dictionary with zodiac sign and associated properties
        """
        try:
            # Parse birth date
            date_obj = datetime.strptime(birth_date, "%Y-%m-%d")
            month = date_obj.month
            day = date_obj.day
            
            # Find zodiac sign
            zodiac_sign = None
            for sign, (start_month, start_day), (end_month, end_day) in ZodiacCalculator.ZODIAC_SIGNS:
                if start_month == end_month:
                    # Same month range (e.g., Capricorn spans Dec 22 - Jan 19)
                    if month == start_month and day >= start_day:
                        zodiac_sign = sign
                        break
                    elif month == end_month and day <= end_day:
                        zodiac_sign = sign
                        break
                else:
                    # Different month range
                    if (month == start_month and day >= start_day) or \
                       (month == end_month and day <= end_day):
                        zodiac_sign = sign
                        break
            
            if not zodiac_sign:
                # Fallback to first sign if not found (shouldn't happen)
                zodiac_sign = "Aries"
            
            # Get element and modality
            element = ZodiacCalculator.ELEMENT_MAP.get(zodiac_sign, "Unknown")
            modality = ZodiacCalculator.MODALITY_MAP.get(zodiac_sign, "Unknown")
            
            # Parse time if provided (for future use with Panchang)
            hour = None
            if birth_time:
                try:
                    time_obj = datetime.strptime(birth_time, "%H:%M")
                    hour = time_obj.hour
                except ValueError:
                    pass
            
            return {
                "sign": zodiac_sign,
                "element": element,
                "modality": modality,
                "birth_month": month,
                "birth_day": day,
                "birth_hour": hour,
            }
            
        except ValueError as e:
            raise ValueError(f"Invalid date format: {birth_date}. Expected YYYY-MM-DD format.") from e
    
    @staticmethod
    def get_zodiac_traits(zodiac_sign: str) -> dict:
        """
        Get basic traits for a zodiac sign (simplified rule base).
        
        Args:
            zodiac_sign: Name of the zodiac sign
            
        Returns:
            Dictionary with traits and characteristics
        """
        traits_map = {
            "Aries": {
                "keywords": ["leadership", "courage", "initiative", "impulsiveness"],
                "strengths": ["bold", "adventurous", "confident"],
                "challenges": ["impatient", "aggressive", "short-tempered"],
            },
            "Taurus": {
                "keywords": ["stability", "patience", "sensuality", "stubbornness"],
                "strengths": ["reliable", "practical", "determined"],
                "challenges": ["stubborn", "possessive", "inflexible"],
            },
            "Gemini": {
                "keywords": ["communication", "curiosity", "versatility", "restlessness"],
                "strengths": ["witty", "adaptable", "expressive"],
                "challenges": ["inconsistent", "nervous", "superficial"],
            },
            "Cancer": {
                "keywords": ["nurturing", "emotional", "intuitive", "moodiness"],
                "strengths": ["loyal", "empathetic", "protective"],
                "challenges": ["moody", "overly sensitive", "clingy"],
            },
            "Leo": {
                "keywords": ["leadership", "creativity", "generosity", "pride"],
                "strengths": ["confident", "warm", "charismatic"],
                "challenges": ["arrogant", "stubborn", "dramatic"],
            },
            "Virgo": {
                "keywords": ["analytical", "practical", "perfectionism", "criticism"],
                "strengths": ["organized", "reliable", "modest"],
                "challenges": ["overly critical", "worried", "picky"],
            },
            "Libra": {
                "keywords": ["balance", "harmony", "diplomacy", "indecisiveness"],
                "strengths": ["cooperative", "gracious", "fair-minded"],
                "challenges": ["indecisive", "avoids confrontations", "self-pitying"],
            },
            "Scorpio": {
                "keywords": ["intensity", "passion", "mystery", "jealousy"],
                "strengths": ["resourceful", "brave", "passionate"],
                "challenges": ["distrusting", "secretive", "violent"],
            },
            "Sagittarius": {
                "keywords": ["adventure", "optimism", "philosophy", "impatience"],
                "strengths": ["generous", "idealistic", "great sense of humor"],
                "challenges": ["promises more than can deliver", "impatient", "tactless"],
            },
            "Capricorn": {
                "keywords": ["ambition", "discipline", "responsibility", "pessimism"],
                "strengths": ["responsible", "disciplined", "self-control"],
                "challenges": ["know-it-all", "unforgiving", "condescending"],
            },
            "Aquarius": {
                "keywords": ["innovation", "independence", "humanitarianism", "detachment"],
                "strengths": ["progressive", "original", "independent"],
                "challenges": ["runs from emotional expression", "temperamental", "uncompromising"],
            },
            "Pisces": {
                "keywords": ["compassion", "intuition", "artistic", "escapism"],
                "strengths": ["compassionate", "artistic", "intuitive"],
                "challenges": ["fearful", "overly trusting", "sad"],
            },
        }
        
        return traits_map.get(zodiac_sign, {
            "keywords": [],
            "strengths": [],
            "challenges": [],
        })

