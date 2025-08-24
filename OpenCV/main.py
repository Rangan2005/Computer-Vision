import cv2
import numpy as np

img = cv2.imread("fruits.jpg")

# print(type(img)) # It is a numpy array
# img.shape  # It is a coloured image so it has 3 channels RGB

# gray_img = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY) # conveting RGB image to grayscale image
# cv2 has BGR insted of RGB

# img[:,:,0] = 0   # Blue channel is removed from the image


# resized_img = cv2.resize(img, (256,256))  # Resizing an image

# img_flip = cv2.flip(img, 0)  # Flipping an image 0 is for flipping vertically(up-down) and 1 is for flipping horizontally(left-right) and -1 is for both

# img_crop = img[100:300,200:500]  # Cropping an image first(100:300) is height then is width

# cv2.imwrite('fruits_small.png', img_crop)  # saving an image

# Drawing shapes
# pt1 and pt2 are the two diagonal points of a rectangle
cv2.rectangle(img, pt1=(100,100), pt2=(200,200), color=(255,0,0), thickness=3)

cv2.imshow("window", img)

# To make the window wait. 0 ensures it waits infinitely long until it is closed manually
cv2.waitKey(0) 