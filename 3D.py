from transformers import pipeline
from PIL import Image

model = pipeline(
    "depth-estimation",
    model = "Intel/dpt-hybrid-midas"
)

img = Image.open("photo.jpg")

result = model(img)

depth = result["depth"]

depth.save("depth-map.png")

depth.show()

print("Depth map created successfully!")