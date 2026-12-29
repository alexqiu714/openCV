import cv2
import numpy as np

img=cv2.imread("tree.jpg",1)

rb=cv2.copyMakeBorder(img,400,400,400,400,cv2.BORDER_REFLECT)
cv2.imshow("awd",rb)

sb=cv2.copyMakeBorder(img,5,5,5,5,cv2.BORDER_CONSTANT,value=1)
cv2.imshow("qfw",sb)

cv2.waitKey(0)