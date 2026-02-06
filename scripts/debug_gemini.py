"""Debug Gemini image generation response."""

import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
client = genai.Client(api_key=api_key)

prompt = """Create a simple square infographic.
Background: cream color (#FFF8F0).
Center: A large number "100" in teal (#0D7377).
Style: Clean, minimal, modern."""

print("Sending request...")

response = client.models.generate_content(
    model="gemini-3-pro-image-preview",
    contents=prompt,
    config=types.GenerateContentConfig(
        response_modalities=["image", "text"],
    ),
)

print(f"\nResponse type: {type(response)}")
print(f"Candidates: {len(response.candidates)}")

for i, candidate in enumerate(response.candidates):
    print(f"\nCandidate {i}:")
    print(f"  Content type: {type(candidate.content)}")
    print(f"  Parts count: {len(candidate.content.parts)}")

    for j, part in enumerate(candidate.content.parts):
        print(f"\n  Part {j}:")
        print(f"    Type: {type(part)}")
        print(f"    Has text: {hasattr(part, 'text') and part.text is not None}")
        print(f"    Has inline_data: {hasattr(part, 'inline_data') and part.inline_data is not None}")

        if hasattr(part, 'text') and part.text:
            print(f"    Text: {part.text[:200]}...")

        if hasattr(part, 'inline_data') and part.inline_data:
            data = part.inline_data
            print(f"    inline_data type: {type(data)}")
            print(f"    mime_type: {getattr(data, 'mime_type', 'N/A')}")

            if hasattr(data, 'data'):
                raw_data = data.data
                print(f"    data type: {type(raw_data)}")
                print(f"    data length: {len(raw_data) if raw_data else 0}")

                if raw_data:
                    # Check first bytes
                    if isinstance(raw_data, bytes):
                        print(f"    first 20 bytes (hex): {raw_data[:20].hex()}")
                        # PNG magic: 89504e47
                        if raw_data[:4] == b'\x89PNG':
                            print("    [OK] Data starts with PNG magic bytes!")
                        else:
                            print("    [WARN] Data does NOT start with PNG magic bytes")
                    elif isinstance(raw_data, str):
                        print(f"    first 50 chars: {raw_data[:50]}")
                        print("    [INFO] Data is a string - might be base64")
