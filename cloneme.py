from PIL import Image
import os

folder = "/Users/siddharthjagadish/Desktop/Python With AI/CLONE"

person = Image.open(os.path.join(folder, "person.jpg"))
background = Image.open(os.path.join(folder, "beach.jpg"))
background = background.resize(person.size)

mask = Image.open(os.path.join(folder, "mask.png")).convert("L")

result = Image.composite(person, background, mask)

result.save(os.path.join(folder, "my_photo.png"))