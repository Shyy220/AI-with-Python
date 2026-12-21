import cv2
import torch
import numpy as np
import matplotlib.pyplot as plt

from segement_anything import sam_model_registry
from segment_anything import SamPredictor

image = cv2.imread("dog.jpg")
image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

sam = sam_model_registry["vit_b"](
    checkpoint = "sam_vit_b_01ec64.pth"
)

predictor = SamPredictor(sam)

predictor.set_image(image)

points = np.array([[250, 200]])

labels = np.array([1])

masks, scores, _ = predictor.predict(
    point_coords=points,
    point_labels=labels,
    multimask_output=True
)

best_mask = masks[np.argmax(scores)]

alpha = (best_mask * 255).astype(np.uint8)

result = np.dstack((image, alpha))

cv2.imwrite(
    "dog_sticker.png",
    cv2.cvtColor(result, cv2.COLOR_RGBA2BGRA)
)

print("Sticker created successfully!")

plt.imshow(result)
plt.axis("off")
plt.show()