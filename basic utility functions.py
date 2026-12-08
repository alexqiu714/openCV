import cv2
import numpy as np

img=cv2.imread("dump truck.jpg",1)
#cv2.imshow("dumptruck",img)

img1=cv2.imread("excavator.jpg",1)
#cv2.imshow("excavator",img1)

sum=cv2.addWeighted(img,0.5,img1,0,0)
#cv2.imshow("df",sum)

diff=cv2.subtract(img,img1)
#cv2.imshow("diff",diff)

m=cv2.multiply(img,img1)
#cv2.imshow("multi",m)

d=cv2.divide(img,img1)
#cv2.imshow("div",d)

er=cv2.resize(img,(700,700))
#cv2.imshow("ex",er)

kernel = np.ones((5,5), np.uint8)

image=cv2.erode(img,kernel)
#cv2.imshow("e",image)

borderImage=cv2.copyMakeBorder(img,5,5,5,5,cv2.BORDER_CONSTANT,value=1)
cv2.imshow("qed",borderImage)

rb=cv2.copyMakeBorder(img,500,500,500,500,cv2.BORDER_REFLECT)
cv2.imshow("wed",rb)

gaussian=cv2.GaussianBlur(img1,(9,9),0)
cv2.imshow("ewf",gaussian)

gaussian1=cv2.GaussianBlur(img,(9,9),0)
cv2.imshow("ewf",gaussian1)

median=cv2.medianBlur(img,5)
cv2.imshow("wg",median)

b=cv2.bilateralFilter(img,9,75,75)
cv2.imshow("wge",b)

cv2.waitKey(0)

cv2.destroyAllWindows()