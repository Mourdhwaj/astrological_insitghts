"""
Astrological Logic Module
Simplified rule base for generating daily astrological insights.
"""

from datetime import datetime
from typing import Dict, List
from zodiac_calculator import ZodiacCalculator


class AstrologicalLogic:
    """Simplified astrological rule base for daily predictions."""
    
    # Daily themes based on day of week (simplified)
    DAY_THEMES = {
        0: "new beginnings and fresh starts",  # Monday
        1: "action and movement",  # Tuesday
        2: "communication and learning",  # Wednesday
        3: "emotions and intuition",  # Thursday
        4: "expansion and growth",  # Friday
        5: "rest and reflection",  # Saturday
        6: "creativity and expression",  # Sunday
    }
    
    # Element-based daily guidance
    ELEMENT_GUIDANCE = {
        "Fire": {
            "energy": "high",
            "focus": "action, leadership, creativity",
            "advice": "Channel your passion into productive activities",
        },
        "Earth": {
            "energy": "grounded",
            "focus": "practical matters, stability, material goals",
            "advice": "Stay grounded and focus on tangible results",
        },
        "Air": {
            "energy": "intellectual",
            "focus": "communication, ideas, social connections",
            "advice": "Engage in meaningful conversations and learning",
        },
        "Water": {
            "energy": "emotional",
            "focus": "feelings, intuition, relationships",
            "advice": "Trust your intuition and nurture relationships",
        },
    }
    
    @staticmethod
    def get_daily_context() -> Dict:
        """
        Get daily context for astrological predictions.
        
        Returns:
            Dictionary with current day information
        """
        today = datetime.now()
        day_of_week = today.weekday()
        day_name = today.strftime("%A")
        month = today.month
        day = today.day
        
        return {
            "day_of_week": day_of_week,
            "day_name": day_name,
            "month": month,
            "day": day,
            "theme": AstrologicalLogic.DAY_THEMES.get(day_of_week, "general activities"),
        }
    
    @staticmethod
    def generate_base_insight(zodiac_info: Dict, user_name: str = None) -> Dict:
        """
        Generate base astrological insight using simplified rules.
        
        Args:
            zodiac_info: Dictionary with zodiac sign information
            user_name: Optional user name for personalization
            
        Returns:
            Dictionary with base insight components
        """
        zodiac_sign = zodiac_info["sign"]
        element = zodiac_info["element"]
        traits = ZodiacCalculator.get_zodiac_traits(zodiac_sign)
        daily_context = AstrologicalLogic.get_daily_context()
        element_guidance = AstrologicalLogic.ELEMENT_GUIDANCE.get(element, {})
        
        # Select a strength and challenge based on day
        day_index = daily_context["day_of_week"]
        strength = traits["strengths"][day_index % len(traits["strengths"])]
        challenge = traits["challenges"][day_index % len(traits["challenges"])]
        
        # Generate base insight structure
        base_insight = {
            "zodiac_sign": zodiac_sign,
            "element": element,
            "daily_theme": daily_context["theme"],
            "strength_focus": strength,
            "challenge_awareness": challenge,
            "element_energy": element_guidance.get("energy", "balanced"),
            "element_focus": element_guidance.get("focus", "general activities"),
            "element_advice": element_guidance.get("advice", "Stay balanced and mindful"),
            "keywords": traits["keywords"],
            "user_name": user_name,
        }
        
        return base_insight
    
    @staticmethod
    def get_insight_template(zodiac_sign: str, element: str) -> str:
        """
        Get a template for insight generation (for LLM prompt).
        
        Args:
            zodiac_sign: Zodiac sign name
            element: Element (Fire, Earth, Air, Water)
            
        Returns:
            Template string for LLM prompt
        """
        traits = ZodiacCalculator.get_zodiac_traits(zodiac_sign)
        daily_context = AstrologicalLogic.get_daily_context()
        
        template = f"""
Today's Astrological Insight for {zodiac_sign} ({element} sign):

Zodiac Traits: {', '.join(traits['keywords'])}
Daily Theme: {daily_context['theme']}
Strengths to Leverage: {', '.join(traits['strengths'])}
Challenges to Be Aware Of: {', '.join(traits['challenges'])}

Generate a personalized, natural-language daily insight that:
1. Acknowledges the user's zodiac sign characteristics
2. Relates to today's theme: {daily_context['theme']}
3. Provides practical, encouraging guidance
4. Is warm, personal, and inspiring
5. Is 2-3 sentences long

Format: A natural, conversational insight without bullet points or lists.
"""
        return template.strip()

