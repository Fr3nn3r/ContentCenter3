"""Generate LinkedIn posts from extracted video ideas."""
import os
from pathlib import Path
from dotenv import load_dotenv
load_dotenv(Path(__file__).parent / ".env")

from openai import OpenAI

VOICE_GUIDE = """
## Fred's Voice Rules

**Sentence structure:**
- 3-7 words per line. Max 10.
- One thought per line break.
- Parallel structure for lists

**Tone:**
- Vulnerability is strength
- Self-accountability
- Contrarian but grounded in experience
- Builder, not advisor ("I built this" not "you should do this")
- Specific numbers, not vague claims

**Never:**
- Hedge ("I think maybe", "perhaps")
- Corporate jargon
- Emojis except signature 🦉 💚
- Long paragraphs

**Always:**
- End with 🦉 💚
- Ground wisdom in personal story
- Include a reframe or twist
- Close with action-oriented line
"""

IDEAS = """
## Key Ideas from the InsurTech Podcast (2026 Predictions):

1. **Consolidation is accelerating** - Large insurers acquiring startups (Travelers bought Corvus for $435M, Zurich invested $60M in Cowbell, AXA acquired Prima). Startups merging with each other for profitable growth.

2. **AI is becoming central** - Prediction that a French InsurTech will raise >€10M with an AI-first value proposition. Solo founders leveraging AI could reach 10,000 policies.

3. **Data is the differentiator** - Companies like SkyBlue transforming data into actionable climate risk insights. Ability to leverage data for emerging risks (climate, cyber) is crucial.

4. **Prevention 2.0** - Moving beyond marketing to actual ROI-driven prevention strategies, especially in climate risk.

5. **Cross-disciplinary expertise** - Startups combining data science with industry knowledge are leading innovation.
"""

def generate_post(client, format_name: str, format_instructions: str, idea_focus: str) -> str:
    prompt = f"""You are ghostwriting a LinkedIn post for Fred Brunner, a Swiss tech entrepreneur and builder.

{VOICE_GUIDE}

## FORMAT: {format_name}
{format_instructions}

## SOURCE MATERIAL
{IDEAS}

## FOCUS FOR THIS POST
{idea_focus}

Write ONE complete LinkedIn post. Output ONLY the post text, nothing else. End with 🦉 💚"""

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You write short, punchy LinkedIn posts. One thought per line. No hedging. End with 🦉 💚"},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
    )
    return response.choices[0].message.content

def main():
    client = OpenAI()

    posts = []

    # Post 1: Contrarian about consolidation
    print("Generating Post 1: Contrarian (Consolidation)...")
    post1 = generate_post(
        client,
        "CONTRARIAN",
        """Challenge a common belief with a bold claim backed by experience.
Structure: Bold statement → Evidence → Reframe → Action line""",
        "Focus on the consolidation trend. Challenge the belief that startups need to stay independent to succeed. Use the $435M Corvus acquisition as evidence."
    )
    posts.append(("Contrarian - Consolidation", post1))

    # Post 2: Story/Lesson about AI solo founder
    print("Generating Post 2: Story Lesson (AI Solo Founder)...")
    post2 = generate_post(
        client,
        "STORY → LESSON",
        """Drop into a scene with tension, reveal a turning point, deliver the lesson.
Structure: Scene → Tension → Turning point → Universal wisdom""",
        "Focus on the prediction that a solo founder with AI could reach 10,000 policies. Create a narrative about what this means for the future of building companies."
    )
    posts.append(("Story Lesson - AI Solo Founder", post2))

    # Post 3: Listicle with predictions
    print("Generating Post 3: Listicle (2026 Predictions)...")
    post3 = generate_post(
        client,
        "LISTICLE",
        """5-7 items with parallel structure. Each item 1-2 lines max.
Structure: Hook with number → Parallel list items → Closing question/invitation""",
        "Create a list of 5 predictions for InsurTech/AI in 2026. Make them specific and actionable. Use odd numbers."
    )
    posts.append(("Listicle - 2026 Predictions", post3))

    # Post 4: Observation about data
    print("Generating Post 4: Observation (Data as Differentiator)...")
    post4 = generate_post(
        client,
        "OBSERVATION",
        """Share an insight noticed in the market. Simple structure: observation → implication → action.
Structure: What I'm seeing → Why it matters → What to do about it""",
        "Focus on data being the differentiator. SkyBlue turning climate data into actionable insights. The shift from 'having data' to 'making data useful'."
    )
    posts.append(("Observation - Data Differentiator", post4))

    # Post 5: Framework about Prevention 2.0
    print("Generating Post 5: Framework (Prevention 2.0)...")
    post5 = generate_post(
        client,
        "FRAMEWORK",
        """Present a mental model or framework for thinking about something.
Structure: Problem → Old way → New way → How to apply it""",
        "Focus on Prevention 2.0 - the shift from prevention as marketing to prevention with measurable ROI. Frame it as a fundamental shift in how insurance thinks about risk."
    )
    posts.append(("Framework - Prevention 2.0", post5))

    # Save to file
    output_path = Path("data/creations/linkedin_posts_output.md")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("# Generated LinkedIn Posts\n\n")
        f.write(f"Source: InsurTech Podcast 2026 Predictions\n\n")
        for i, (title, post) in enumerate(posts, 1):
            f.write(f"---\n\n## Post {i}: {title}\n\n")
            f.write(post)
            f.write("\n\n")

    print(f"\nPosts saved to: {output_path}")

if __name__ == "__main__":
    main()
