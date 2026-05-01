from PIL import Image
image_path = "кот2.jpg"
img = Image.open(image_path)
w, h = img.size
small = img.resize((w // 3, h // 3))
small.save("small.jpg")
mirror_h = img.transpose(Image.FLIP_LEFT_RIGHT)
mirror_h.save("mirror_horizontal.jpg")
mirror_v = img.transpose(Image.FLIP_TOP_BOTTOM)
mirror_v.save("mirror_vertical.jpg")