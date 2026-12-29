import cv2

img=cv2.imread("Lesson 3 - drawing on images/tree1.jpg")
l=cv2.line(img,(0,0),(461,612),(0,0,0), 10)
cv2.imshow("sai",l)

r=cv2.rectangle(img,(200,350),(300,500),(0,0,0), 5)
cv2.imshow("eqd",r)

c=cv2.circle(img,(225, 230),(210),(255,79,50), 5)
cv2.imshow("fwe",c)

t=cv2.putText(img,"Tree",(180, 580),(cv2.FONT_HERSHEY_TRIPLEX),2,(100,255,200),5,cv2.LINE_AA)
cv2.imshow("ascf",t)

cv2.waitKey(0)