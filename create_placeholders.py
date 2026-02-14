#!/usr/bin/env python3
"""
Create placeholder avatar sprites.
"""

from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

# Create sprites directory if it doesn't exist
sprites_dir = Path("assets/sprites")
sprites_dir.mkdir(parents=True, exist_ok=True)

# Sprite definitions: (state_name, background_color, text)
sprites = [
    ("idle", (100, 150, 200), "IDLE\n😊"),
    ("listening", (150, 200, 150), "LISTENING\n👂"),
    ("thinking", (200, 180, 100), "THINKING\n🤔"),
    ("speaking", (200, 150, 180), "SPEAKING\n🗣️"),
    ("happy", (150, 200, 200), "HAPPY\n😄"),
    ("confused", (180, 150, 150), "CONFUSED\n😕"),
]

# Image size
width, height = 300, 400

for state_name, bg_color, text in sprites:
    # Create image
    img = Image.new("RGBA", (width, height), (*bg_color, 255))
    draw = ImageDraw.Draw(img)

    # Draw a simple anime-style head shape
    # Head (circle)
    head_size = 180
    head_x = width // 2
    head_y = height // 2 - 20
    draw.ellipse(
        [head_x - head_size//2, head_y - head_size//2,
         head_x + head_size//2, head_y + head_size//2],
        fill=(255, 220, 200),  # Skin tone
        outline=(200, 160, 140),
        width=3
    )

    # Eyes
    eye_y = head_y - 20
    draw.ellipse([head_x - 50, eye_y - 15, head_x - 30, eye_y + 15], fill=(50, 50, 80))
    draw.ellipse([head_x + 30, eye_y - 15, head_x + 50, eye_y + 15], fill=(50, 50, 80))

    # Mouth (varies by state)
    mouth_y = head_y + 30
    if "happy" in state_name.lower() or "speaking" in state_name.lower():
        draw.arc([head_x - 40, mouth_y - 20, head_x + 40, mouth_y + 20], 0, 180, fill=(200, 100, 100), width=3)
    elif "confused" in state_name.lower():
        draw.line([head_x - 40, mouth_y, head_x + 40, mouth_y], fill=(200, 100, 100), width=3)
    else:
        draw.arc([head_x - 30, mouth_y - 15, head_x + 30, mouth_y + 15], 0, 180, fill=(200, 100, 100), width=2)

    # Hair (simple)
    draw.ellipse(
        [head_x - head_size//2 - 10, head_y - head_size//2 - 30,
         head_x + head_size//2 + 10, head_y + 20],
        fill=(80, 50, 30),  # Hair color
        outline=(60, 40, 20),
        width=2
    )

    # Add text label at bottom
    try:
        font = ImageFont.truetype("/usr/share/fonts/TTF/DejaVuSans-Bold.ttf", 24)
    except:
        font = ImageFont.load_default()

    # Get text bounding box for centering
    bbox = draw.textbbox((0, 0), state_name.upper(), font=font)
    text_width = bbox[2] - bbox[0]
    text_x = (width - text_width) // 2

    draw.text((text_x, height - 60), state_name.upper(), fill=(255, 255, 255), font=font)

    # Save
    output_path = sprites_dir / f"{state_name}.png"
    img.save(output_path)
    print(f"Created: {output_path}")

print("\n✅ All placeholder sprites created!")
print(f"📁 Location: {sprites_dir.absolute()}")
