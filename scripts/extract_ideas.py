"""Script to extract ideas from a YouTube video."""
import os
import sys
from pathlib import Path

# Load environment before other imports
from dotenv import load_dotenv
load_dotenv(Path(__file__).parent / ".env")

from content_engine.io.youtube import fetch_transcript

def main():
    rapid_key = os.getenv('RAPIDAPI_KEY')
    if not rapid_key:
        print("ERROR: RAPIDAPI_KEY not found in environment")
        sys.exit(1)

    # Fetch transcript
    url = 'https://www.youtube.com/watch?v=BdZiv5wNMP8'
    print(f"Fetching transcript for: {url}")
    response = fetch_transcript(url, rapid_key)

    # Extract text from the content array
    content = response.get('content', [])
    full_text = ' '.join([seg['text'] for seg in content if isinstance(seg, dict) and 'text' in seg])

    print(f"Transcript length: {len(full_text)} characters")
    print(f"Language: {response.get('lang')}")

    # Save transcript to file
    Path('data/raw').mkdir(parents=True, exist_ok=True)
    with open('data/raw/video_transcript.txt', 'w', encoding='utf-8') as f:
        f.write(full_text)
    print("Transcript saved to data/raw/video_transcript.txt")

    # Now use OpenAI to extract ideas
    from openai import OpenAI
    client = OpenAI()

    extraction_prompt = """Analyze this French podcast/video transcript and extract the key ideas and insights discussed.

The transcript is from what appears to be a tech/startup discussion podcast. Please:
1. Identify the main topics discussed
2. Extract the key predictions/insights shared by the speakers
3. Note any specific companies, startups, or technologies mentioned
4. Summarize the main takeaways

Please respond in English with a structured analysis.

TRANSCRIPT:
""" + full_text[:40000]  # Using first 40k chars to stay within limits

    print("\nExtracting ideas using GPT-4o...")
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are an expert analyst who extracts key ideas from podcast transcripts. Respond in English."},
            {"role": "user", "content": extraction_prompt}
        ],
        temperature=0.3,
    )
    result = response.choices[0].message.content

    print("\n" + "="*60)
    print("EXTRACTED IDEAS:")
    print("="*60 + "\n")
    print(result)

if __name__ == "__main__":
    main()
