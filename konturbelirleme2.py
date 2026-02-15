import cv2

img=cv2.imread("geo.jpeg")
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

ret,thresh=cv2.threshold(gray,150,255,cv2.THRESH_BINARY)

c,h=cv2.findContours(thresh,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)

cv2.drawContours(img,c,-1,(0,0,255),2)
cv2.imshow("konturlar", img)
cv2.waitKey(0)
cv2.destroyAllWindows()