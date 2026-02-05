from __future__ import annotations

from typing import Any

from openai import OpenAI
import base64


class OpenAIClient:
    def __init__(self, api_key: str | None = None):
        self.client = OpenAI(api_key=api_key)

    def responses_json_schema(
        self,
        model: str,
        messages: list[dict[str, str]],
        json_schema: dict[str, Any],
        *,
        temperature: float | None = None,
        max_output_tokens: int | None = None,
    ) -> Any:
        schema_payload = json_schema
        if "title" in json_schema:
            schema_payload = {"name": json_schema["title"], "schema": json_schema}

        response = self.client.responses.create(
            model=model,
            input=messages,
            temperature=temperature,
            max_output_tokens=max_output_tokens,
            response_format={
                "type": "json_schema",
                "json_schema": schema_payload,
            },
        )
        # SDK returns output text in output_text; structured JSON is in output[0].content[0].text or response.output_parsed
        if hasattr(response, "output_parsed") and response.output_parsed is not None:
            return response.output_parsed, response
        # Fallback: attempt to parse
        return response.output_text, response

    def generate_image(
        self,
        *,
        model: str,
        prompt: str,
        size: str = "1024x1024",
    ) -> tuple[bytes, Any]:
        response = self.client.images.generate(
            model=model,
            prompt=prompt,
            size=size,
        )
        if not response.data or not response.data[0].b64_json:
            raise RuntimeError("Image generation returned no data.")
        image_bytes = base64.b64decode(response.data[0].b64_json)
        return image_bytes, response
