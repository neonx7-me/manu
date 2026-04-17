import cv2
import numpy as np

img = cv2.imread('sample.jpg')

# Rotate 45 degrees
(h, w) = img.shape[:2]
center = (w//2, h//2)
M = cv2.getRotationMatrix2D(center, 45, 1.0)
rotated = cv2.warpAffine(img, M, (w, h))

# Crop
cropped = img[50:200, 50:200]

# Brightness adjustment
bright = cv2.convertScaleAbs(img, alpha=1.0, beta=50)  # beta adds brightness

cv2.imshow("Rotated", rotated)
cv2.imshow("Cropped", cropped)
cv2.imshow("Brightened", bright)
cv2.waitKey(0)
cv2.destroyAllWindows()
