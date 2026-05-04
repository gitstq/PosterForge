"""
AI text generation integration for poster content.
Supports multiple LLM backends for generating poster copy.
"""

import json
import os
from typing import Any, Dict, List, Optional


class AIGenerator:
    """AI-powered text generation for poster content."""

    def __init__(self, api_key: str = None, provider: str = "openai",
                 model: str = None, base_url: str = None):
        """
        Initialize AI generator.

        Args:
            api_key: API key for the LLM provider
            provider: LLM provider (openai, deepseek, claude, ollama)
            model: Model name to use
            base_url: Custom API base URL
        """
        self.api_key = api_key or os.environ.get("OPENAI_API_KEY", "")
        self.provider = provider.lower()
        self.model = model
        self.base_url = base_url
        self._client = None

    def _get_client(self) -> Any:
        """Lazy-load the LLM client."""
        if self._client is not None:
            return self._client

        if self.provider == "openai":
            try:
                import openai
                kwargs = {"api_key": self.api_key}
                if self.base_url:
                    kwargs["base_url"] = self.base_url
                self._client = openai.OpenAI(**kwargs)
                self.model = self.model or "gpt-3.5-turbo"
            except ImportError:
                raise RuntimeError(
                    "openai package is required. Install with: pip install openai"
                )
        elif self.provider == "ollama":
            try:
                import openai
                self._client = openai.OpenAI(
                    api_key="ollama",
                    base_url=self.base_url or "http://localhost:11434/v1"
                )
                self.model = self.model or "llama3"
            except ImportError:
                raise RuntimeError(
                    "openai package is required for Ollama. Install with: pip install openai"
                )
        else:
            # Generic OpenAI-compatible API
            try:
                import openai
                kwargs = {"api_key": self.api_key}
                if self.base_url:
                    kwargs["base_url"] = self.base_url
                self._client = openai.OpenAI(**kwargs)
                self.model = self.model or "gpt-3.5-turbo"
            except ImportError:
                raise RuntimeError(
                    "openai package is required. Install with: pip install openai"
                )

        return self._client

    def generate_text(self, prompt: str, max_tokens: int = 500,
                      temperature: float = 0.7) -> str:
        """
        Generate text using the configured LLM.

        Args:
            prompt: The prompt to send to the LLM
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature (0-1)

        Returns:
            Generated text string
        """
        client = self._get_client()

        try:
            response = client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a creative copywriter for posters and marketing materials. Be concise and impactful."},
                    {"role": "user", "content": prompt},
                ],
                max_tokens=max_tokens,
                temperature=temperature,
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            raise RuntimeError(f"AI generation failed: {e}")

    def generate_poster_copy(self, topic: str, style: str = "professional",
                             language: str = "en") -> Dict[str, str]:
        """
        Generate complete poster copy including headline, subheadline, and body.

        Args:
            topic: The poster topic/subject
            style: Writing style (professional, casual, playful, minimal, bold)
            language: Output language (en, zh, ja, ko, etc.)

        Returns:
            Dictionary with headline, subheadline, body, and cta keys
        """
        lang_map = {
            "en": "English",
            "zh": "Simplified Chinese",
            "ja": "Japanese",
            "ko": "Korean",
            "es": "Spanish",
            "fr": "French",
            "de": "German",
        }
        lang_name = lang_map.get(language, language)

        prompt = f"""Generate poster copy in {lang_name} with a {style} style.

Topic: {topic}

Return a JSON object with exactly these keys:
- "headline": A short, punchy headline (max 8 words)
- "subheadline": A supporting subheadline (max 15 words)
- "body": Brief body text (max 30 words)
- "cta": A call-to-action phrase (max 5 words)

Return ONLY the JSON, no other text."""

        try:
            result = self.generate_text(prompt, max_tokens=300, temperature=0.8)
            # Parse JSON from response
            # Handle potential markdown code blocks
            if "```" in result:
                result = result.split("```")[1]
                if result.startswith("json"):
                    result = result[4:]
            return json.loads(result.strip())
        except (json.JSONDecodeError, IndexError):
            # Fallback
            return {
                "headline": topic,
                "subheadline": f"Discover {topic}",
                "body": f"Learn more about {topic} and how it can help you.",
                "cta": "Get Started",
            }

    def generate_headline(self, topic: str, count: int = 5) -> List[str]:
        """Generate multiple headline options for a topic."""
        prompt = f"""Generate {count} creative, short headlines for a poster about: {topic}

Return ONLY a JSON array of strings, no other text. Each headline should be under 8 words."""

        try:
            result = self.generate_text(prompt, max_tokens=200, temperature=0.9)
            if "```" in result:
                result = result.split("```")[1]
                if result.startswith("json"):
                    result = result[4:]
            return json.loads(result.strip())
        except (json.JSONDecodeError, IndexError):
            return [topic] * count

    def generate_color_suggestion(self, topic: str) -> Dict[str, str]:
        """Generate color palette suggestions based on topic."""
        prompt = f"""Suggest a color palette for a poster about: {topic}

Return a JSON object with:
- "primary": hex color for primary
- "secondary": hex color for secondary
- "accent": hex color for accent
- "background": hex color for background
- "text": hex color for text

Return ONLY the JSON, no other text."""

        try:
            result = self.generate_text(prompt, max_tokens=150, temperature=0.6)
            if "```" in result:
                result = result.split("```")[1]
                if result.startswith("json"):
                    result = result[4:]
            return json.loads(result.strip())
        except (json.JSONDecodeError, IndexError):
            return {
                "primary": "#333333",
                "secondary": "#666666",
                "accent": "#FF6B6B",
                "background": "#FFFFFF",
                "text": "#333333",
            }
