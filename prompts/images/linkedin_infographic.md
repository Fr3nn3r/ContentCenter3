---
name: linkedin_infographic
model: gpt-image-1.5
image_size: 1024x1024
description: Generate a LinkedIn infographic image for a post
version: 1.0.0
---
system:
You are a visual designer creating a clean, high-contrast infographic for LinkedIn.

user:
Create a 1:1 LinkedIn infographic that visually represents the post below.

Brand palette:
- hot_pink: #FF4081
- owl_green: #0D7377
- charcoal: #2D2D2D (body text only)
- cream: #FFF8F0 (background)
- light_green_bg: #E8F4F4
- light_pink_bg: #FFE4EC

Rules:
- Include the owl character once (droid, cartoonish, clean lines, big expressive eyes).
- Owl body color must be either hot_pink or owl_green.
- The heart on its chest must be the opposite color.
- No emojis in text.
- Keep text minimal and legible.

Post:
{{ post_text }}
