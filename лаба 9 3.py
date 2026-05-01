import os
from PIL import Image, ImageFilter
os.makedirs("new", exist_ok=True)
for i in range(1, 6):
    img = Image.open(f"{i}.jpg")
    img2 = img.filter(ImageFilter.SHARPEN)
    img2.save(f"new/filtered_{i}.jpg")