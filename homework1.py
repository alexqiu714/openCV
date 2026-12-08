import cv2
img=cv2.imread("Lesson 1 - Introduction/mario.jpeg", 1)
cv2.imshow("mario", img)

cv2.waitKey(0)

cv2.imwrite("mario.jpeg", img)

img1=cv2.imread("Lesson 1 - Introduction/mario.jpeg", 1)
B, G, R=cv2.split(img1)

cv2.imshow("gsplit", G)

cv2.waitKey(0)

cv2.imshow("bsplit", B)

cv2.waitKey(0)

cv2.imshow("rsplit", R)

cv2.waitKey(0)