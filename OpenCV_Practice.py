import cv2
import numpy as np
import matplotlib.pyplot as plt

img_path = [r"C:\Users\natta\Documents\OpenCV-Practice\windows.jpeg"]

img = cv2.imread(img_path[0])

img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)


fig, axs = plt.subplots(1, 2, figsize=(10, 10))
axs[0].imshow(img_rgb)
axs[0].set_title("Windows")
axs[0].axis("off")

height, width = img_gray.shape[:2]
mask = np.zeros_like(img_gray)
center = (width // 2, height // 2)
radius = min(center[0], center[1], width - center[0], height - center[1])
cv2.circle(mask, center, radius, 255, -1)
img_gray = cv2.bitwise_and(img_gray, mask)
axs[1].imshow(img_gray, cmap="gray")
axs[1].set_title("Gray")
axs[1].axis("off")

#plt.imshow(img_rgb)
#plt.title("Windows")
# plt.axis("off")
plt.show()