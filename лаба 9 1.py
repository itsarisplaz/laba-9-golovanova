from PIL import Image
img = Image.open("кот1.jpg")
img.show()
print(img.size)
print(img.format)
print(img.mode)