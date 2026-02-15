import cv2

img=cv2.imread("meyve.png")
rgb=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
lab=cv2.cvtColor(img,cv2.COLOR_BGR2LAB)

cv2.imshow("img",img)
cv2.imshow("gray",gray)
cv2.imshow("hsv",hsv)
cv2.imshow("lab",lab)
cv2.imshow("rgb",rgb)

cv2.waitKey(0)
cv2.destroyAllWindows()
