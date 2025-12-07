"""
Caching Module
Simple caching logic for astrological insights to simulate personalization.
"""

from datetime import datetime, timedelta
from typing import Dict, Optional
import hashlib
import json


class InsightCache:
    """Simple in-memory cache for astrological insights."""
    
    def __init__(self, ttl_hours: int = 24):
        """
        Initialize cache.
        
        Args:
            ttl_hours: Time to live in hours (default: 24 for daily insights)
        """
        self.cache: Dict[str, Dict] = {}
        self.ttl_hours = ttl_hours
    
    def _generate_key(self, zodiac_sign: str, user_name: Optional[str] = None, date: Optional[str] = None) -> str:
        """
        Generate cache key from input parameters.
        
        Args:
            zodiac_sign: Zodiac sign
            user_name: Optional user name
            date: Optional date string (YYYY-MM-DD)
            
        Returns:
            Cache key string
        """
        if not date:
            date = datetime.now().strftime("%Y-%m-%d")
        
        key_data = {
            "zodiac": zodiac_sign,
            "name": user_name or "",
            "date": date,
        }
        key_string = json.dumps(key_data, sort_keys=True)
        return hashlib.md5(key_string.encode()).hexdigest()
    
    def get(
        self,
        zodiac_sign: str,
        user_name: Optional[str] = None,
        date: Optional[str] = None
    ) -> Optional[Dict]:
        """
        Get cached insight if available and not expired.
        
        Args:
            zodiac_sign: Zodiac sign
            user_name: Optional user name
            date: Optional date string
            
        Returns:
            Cached insight dictionary or None
        """
        key = self._generate_key(zodiac_sign, user_name, date)
        
        if key in self.cache:
            cached_item = self.cache[key]
            cached_time = cached_item.get("timestamp")
            
            if cached_time:
                cache_datetime = datetime.fromisoformat(cached_time)
                if datetime.now() - cache_datetime < timedelta(hours=self.ttl_hours):
                    return cached_item.get("data")
                else:
                    # Expired, remove from cache
                    del self.cache[key]
        
        return None
    
    def set(
        self,
        zodiac_sign: str,
        insight_data: Dict,
        user_name: Optional[str] = None,
        date: Optional[str] = None
    ):
        """
        Store insight in cache.
        
        Args:
            zodiac_sign: Zodiac sign
            insight_data: Insight data to cache
            user_name: Optional user name
            date: Optional date string
        """
        key = self._generate_key(zodiac_sign, user_name, date)
        
        self.cache[key] = {
            "data": insight_data,
            "timestamp": datetime.now().isoformat(),
        }
    
    def clear(self):
        """Clear all cached items."""
        self.cache.clear()
    
    def get_stats(self) -> Dict:
        """
        Get cache statistics.
        
        Returns:
            Dictionary with cache statistics
        """
        total_items = len(self.cache)
        expired_items = 0
        
        now = datetime.now()
        for item in self.cache.values():
            timestamp = item.get("timestamp")
            if timestamp:
                cache_datetime = datetime.fromisoformat(timestamp)
                if now - cache_datetime >= timedelta(hours=self.ttl_hours):
                    expired_items += 1
        
        return {
            "total_items": total_items,
            "expired_items": expired_items,
            "active_items": total_items - expired_items,
            "ttl_hours": self.ttl_hours,
        }

