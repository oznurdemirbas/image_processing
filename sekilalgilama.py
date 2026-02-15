import cv2
import numpy as np

img=cv2.imread("sekiller.avif")
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

ret,tresh=cv2.threshold(gray,220,255,cv2.THRESH_BINARY)
contour,h=cv2.findContours(tresh,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)

for i in contour:
    e=0.01*cv2.arcLength(i,True)
    approx=cv2.approxPolyDP(i,e,True)
    cv2.drawContours(img,[approx],0,(120,220,120),3)

    x=approx.ravel()[0]
    y=approx.ravel()[1]







cv2.imshow("img",img)
cv2.waitKey(0)
cv2.destroyAllWindows()








