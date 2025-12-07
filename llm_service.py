"""
LLM Service Module
LangChain integration for generating personalized astrological insights using Groq.
"""

import os
from typing import Dict, Optional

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

try:
    from langchain_groq import ChatGroq
    from langchain_core.messages import HumanMessage, SystemMessage
    GROQ_AVAILABLE = True
except ImportError:
    try:
        # Fallback: try alternative import paths
        from langchain.chat_models import ChatGroq
        from langchain.schema import HumanMessage, SystemMessage
        GROQ_AVAILABLE = True
    except ImportError:
        ChatGroq = None
        HumanMessage = None
        SystemMessage = None
        GROQ_AVAILABLE = False

from astrological_logic import AstrologicalLogic


class LLMService:
    """Service for generating insights using LangChain and Groq LLMs."""
    
    def __init__(self, api_key: Optional[str] = None, model_name: str = "openai/gpt-oss-120b"):
        """
        Initialize LLM service with Groq.
        
        Args:
            api_key: Groq API key (if None, reads from environment)
            model_name: Model to use (default: openai/gpt-oss-120b)
                       Options: openai/gpt-oss-120b, llama-3.3-70b-versatile, mixtral-8x7b-32768, gemma2-9b-it
        """
        self.api_key = api_key or os.getenv("GROQ_API_KEY")
        self.model_name = model_name
        
        # Initialize LLM (will use mock if no API key or Groq not available)
        if self.api_key and GROQ_AVAILABLE and ChatGroq is not None:
            try:
                self.llm = ChatGroq(
                    groq_api_key=self.api_key,
                    model_name=model_name,
                    temperature=0.7,
                )
                self.use_mock = False
                print(f"✓ Initialized Groq LLM with model: {model_name}")
            except Exception as e:
                print(f"Warning: Could not initialize Groq. Using mock LLM. Error: {e}")
                self.use_mock = True
        else:
            if not self.api_key:
                print("Warning: No GROQ_API_KEY found. Using mock LLM.")
                print("Note: Get a free API key from https://console.groq.com/")
            elif not GROQ_AVAILABLE:
                print("Warning: langchain-groq not installed. Using mock LLM.")
                print("Note: Install with: pip install langchain-groq")
            else:
                print("Warning: ChatGroq not available. Using mock LLM.")
            self.use_mock = True
    
    def generate_insight(
        self,
        zodiac_info: Dict,
        user_name: Optional[str] = None,
        language: str = "en"
    ) -> str:
        """
        Generate personalized astrological insight using LLM.
        
        Args:
            zodiac_info: Dictionary with zodiac sign information
            user_name: Optional user name for personalization
            language: Language code (en, hi)
            
        Returns:
            Generated insight text
        """
        # Get base insight structure
        base_insight = AstrologicalLogic.generate_base_insight(zodiac_info, user_name)
        
        # Get prompt template
        prompt_template = AstrologicalLogic.get_insight_template(
            zodiac_info["sign"],
            zodiac_info["element"]
        )
        
        # Add user name if provided
        if user_name:
            prompt_template = f"User's name: {user_name}\n\n{prompt_template}"
        
        # Add language instruction
        if language == "hi":
            prompt_template += "\n\nGenerate the insight in Hindi (Devanagari script)."
        
        # Generate insight
        if self.use_mock:
            insight = self._generate_mock_insight(base_insight, user_name, language)
        else:
            insight = self._generate_llm_insight(prompt_template, language)
        
        return insight
    
    def _generate_llm_insight(self, prompt: str, language: str) -> str:
        """
        Generate insight using actual LLM.
        
        Args:
            prompt: Prompt text
            language: Language code
            
        Returns:
            Generated insight
        """
        try:
            if SystemMessage is None or HumanMessage is None:
                raise ImportError("LangChain messages not available")
                
            messages = [
                SystemMessage(content="You are a wise and warm astrological advisor. Generate personalized, encouraging daily insights."),
                HumanMessage(content=prompt)
            ]
            
            # Use invoke() method for LangChain ChatModels (ChatGroq)
            # In LangChain, ChatModels use invoke() method, not direct calling
            response = self.llm.invoke(messages)
            
            # Handle different response formats
            # ChatGroq returns AIMessage with content attribute
            if hasattr(response, 'content'):
                insight = response.content.strip()
            elif hasattr(response, 'text'):
                insight = response.text.strip()
            elif isinstance(response, str):
                insight = response.strip()
            else:
                # Fallback: convert to string
                insight = str(response).strip()
            
            return insight
        except Exception as e:
            print(f"Error generating LLM insight: {e}")
            # Fallback to mock
            return self._generate_mock_insight({}, None, language)
    
    def _generate_mock_insight(
        self,
        base_insight: Dict,
        user_name: Optional[str],
        language: str
    ) -> str:
        """
        Generate mock insight when LLM is not available.
        
        Args:
            base_insight: Base insight dictionary
            user_name: Optional user name
            language: Language code
            
        Returns:
            Mock insight text
        """
        zodiac_sign = base_insight.get("zodiac_sign", "your sign")
        strength = base_insight.get("strength_focus", "your strengths")
        theme = base_insight.get("daily_theme", "today's opportunities")
        advice = base_insight.get("element_advice", "Stay balanced and mindful")
        
        if language == "hi":
            # Simple Hindi mock (can be enhanced with translation)
            name_part = f"{user_name}, " if user_name else ""
            insight = (
                f"{name_part}आज {zodiac_sign} राशि के रूप में, आपकी {strength} प्रकृति "
                f"आपको {theme} में मदद करेगी। {advice}।"
            )
        else:
            name_part = f"{user_name}, " if user_name else ""
            insight = (
                f"{name_part}Today, as a {zodiac_sign}, your {strength} nature will help you "
                f"navigate {theme}. {advice}."
            )
        
        return insight
    
    def translate_insight(self, insight: str, target_language: str) -> str:
        """
        Translate insight to target language (stub for future implementation).
        
        Args:
            insight: Original insight text
            target_language: Target language code
            
        Returns:
            Translated insight
        """
        # This is a stub - can be enhanced with IndicTrans2, NLLB, or LLM translation
        if target_language == "hi":
            # Simple placeholder - in production, use proper translation service
            return f"[Hindi Translation] {insight}"
        return insight

