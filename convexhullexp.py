import cv2
import numpy as np

img=cv2.imread("yildizz.jpeg")
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

ret,tresh=cv2.threshold(gray,150,255,cv2.THRESH_BINARY)
contours,h=cv2.findContours(tresh,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)

hulls=[]

for c in contours:
    hulls.append(cv2.convexHull(c,False))

z=np.zeros((tresh.shape[0],tresh.shape[1],3),np.uint8)

for i in range(len(contours)):
    cv2.drawContours(z,contours,i,(0,0,255),3,8)
    cv2.drawContours(z,hulls,i,(250,90,120),1,8)


cv2.imshow("contours",z)
cv2.waitKey(0)
cv2.destroyAllWindows()