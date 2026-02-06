"""Gemini API client for image generation."""
from __future__ import annotations

import os
from typing import Any

from google import genai
from google.genai import types


class GeminiClient:
    """Client for Google Gemini API image generation."""

    def __init__(self, api_key: str | None = None):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY or GOOGLE_API_KEY is required in environment.")
        self.client = genai.Client(api_key=self.api_key)

    def generate_image(
        self,
        *,
        model: str = "gemini-3-pro-image-preview",
        prompt: str,
        aspect_ratio: str = "1:1",
    ) -> tuple[bytes, dict[str, Any]]:
        """Generate an image using Gemini.

        Args:
            model: The Gemini model to use for image generation.
            prompt: The text prompt describing the image to generate.
            aspect_ratio: Image aspect ratio (e.g., "1:1", "16:9", "9:16").

        Returns:
            Tuple of (image_bytes, response_metadata).

        Raises:
            RuntimeError: If image generation fails or returns no image.
        """
        response = self.client.models.generate_content(
            model=model,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_modalities=["TEXT", "IMAGE"],
                image_config=types.ImageConfig(
                    aspect_ratio=aspect_ratio,
                ),
            ),
        )

        # Extract image from response
        image_bytes = None
        response_text = None

        for part in response.parts:
            if part.text is not None:
                response_text = part.text
            elif part.inline_data is not None:
                # Get raw bytes directly from inline_data
                image_bytes = part.inline_data.data

        if image_bytes is None:
            raise RuntimeError("Gemini image generation returned no image data.")

        # Build response metadata for logging
        metadata = {
            "model": model,
            "aspect_ratio": aspect_ratio,
            "response_text": response_text,
        }

        return image_bytes, metadata
