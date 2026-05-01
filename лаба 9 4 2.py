from PIL import Image, ImageDraw, ImageFont
import os

os.makedirs("wm", exist_ok=True)

for i in range(1, 6):
    img = Image.open(f"{i}.jpg")
    draw = ImageDraw.Draw(img)
    font = ImageFont.load_default()
    draw.text((10, 10), "Watermark", font=font, fill=(255, 255, 255, 128))
    img.save(f"wm/{i}.jpg")