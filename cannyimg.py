import cv2

img=cv2.imread("kadin.jpeg")
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

canny=cv2.Canny(gray,95,350)

cv2.imshow("canny",canny)
cv2.imshow("gray",gray)

cv2.waitKey(0)
cv2.destroyAllWindows()