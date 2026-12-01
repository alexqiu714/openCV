import cv2
img=cv2.imread("Lesson 1 - Introduction/pika.png", 1)
cv2.imshow("pikachu", img)

cv2.waitKey(0)

img=cv2.imread("Lesson 1 - Introduction/pika.png", 0)
cv2.imshow("pikachu", img)

cv2.waitKey(0)

cv2.imwrite("pikabw.png", img)

img1=cv2.imread("Lesson 1 - Introduction/pika.png", 1)
B, G, R=cv2.split(img1)

cv2.imshow("bluesplit", G)

cv2.waitKey(0)