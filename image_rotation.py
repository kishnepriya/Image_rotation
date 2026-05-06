import cv2
import numpy as np

#Reading image
image = cv2.imread('img.jpeg')

image_sized = cv2.resize(image, (640, 640))
width, height = image_sized.shape[:2]

matrix = cv2.getRotationMatrix2D((width/2, height/2), 10, 1)

translate_image = cv2.warpAffine(image_sized, matrix, (width, height))

cv2.imshow("Rotate", translate_image)

if (cv2.waitKey()==ord('q')):
    cv2.destroyAllWindows()