from PIL import Image, ImageDraw, ImageFont

img = Image.open("кот2.jpg")
draw = ImageDraw.Draw(img)
font = ImageFont.load_default()
draw.text((10, 10), "Watermark", font=font, fill=(255, 255, 255, 128))
img.save("wm.jpg")