from __future__ import annotations

from typing import Any

from openai import OpenAI
import base64


def _make_strict(schema: dict[str, Any]) -> dict[str, Any]:
    """Recursively enforce OpenAI strict mode: additionalProperties=false, all props required, clean $ref."""
    if not isinstance(schema, dict):
        return schema
    schema = dict(schema)
    # $ref cannot have sibling keywords in strict mode — strip them
    if "$ref" in schema:
        return {"$ref": schema["$ref"]}
    if schema.get("type") == "object" and "properties" in schema:
        schema["additionalProperties"] = False
        existing_required = set(schema.get("required", []))
        new_props = {}
        for k, v in schema["properties"].items():
            v = _make_strict(v)
            # Wrap non-required props as nullable so all can be listed in required
            if k not in existing_required:
                if "anyOf" not in v and "oneOf" not in v and "$ref" not in v:
                    v = {"anyOf": [v, {"type": "null"}]}
                elif "$ref" in v:
                    v = {"anyOf": [v, {"type": "null"}]}
            new_props[k] = v
        schema["properties"] = new_props
        schema["required"] = list(schema["properties"].keys())
    if "items" in schema:
        schema["items"] = _make_strict(schema["items"])
    for key in ("anyOf", "oneOf", "allOf"):
        if key in schema:
            schema[key] = [_make_strict(s) for s in schema[key]]
    if "$defs" in schema:
        schema["$defs"] = {k: _make_strict(v) for k, v in schema["$defs"].items()}
    if "definitions" in schema:
        schema["definitions"] = {k: _make_strict(v) for k, v in schema["definitions"].items()}
    return schema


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
        name = json_schema.get("title", "response")
        strict_schema = _make_strict(json_schema)

        kwargs: dict[str, Any] = {
            "model": model,
            "input": messages,
            "text": {
                "format": {
                    "type": "json_schema",
                    "name": name,
                    "schema": strict_schema,
                    "strict": True,
                },
            },
        }
        if temperature is not None:
            kwargs["temperature"] = temperature
        if max_output_tokens is not None:
            kwargs["max_output_tokens"] = max_output_tokens

        try:
            response = self.client.responses.create(**kwargs)
        except Exception as e:
            if "temperature" in str(e) and "not supported" in str(e):
                kwargs.pop("temperature", None)
                response = self.client.responses.create(**kwargs)
            else:
                raise
        # Extract text from response output items
        if hasattr(response, "output_parsed") and response.output_parsed is not None:
            return response.output_parsed, response
        if hasattr(response, "output_text") and response.output_text:
            return response.output_text, response
        # Walk output items to find text content
        for item in getattr(response, "output", []) or []:
            for content in getattr(item, "content", None) or []:
                if hasattr(content, "text") and content.text:
                    return content.text, response
        raise RuntimeError(f"No text output found in response: {response}")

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
