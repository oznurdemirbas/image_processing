import cv2

img=cv2.imread("ucgen.jpg")
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

ret,thresh=cv2.threshold(gray,155,255,cv2.THRESH_BINARY)
m=cv2.moments(thresh)
print(m)

x=int(m['m10']/m['m00'])
y=int(m['m01']/m['m00'])

cv2.circle(img,(x,y),5,(120,65,190),-1)

cv2.imshow("ucgen",img)
cv2.waitKey(0)
cv2.destroyAllWindows()
