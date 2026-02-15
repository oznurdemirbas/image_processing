import cv2

img=cv2.imread("meyve.png")
grayscale=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
imggray=cv2.imread("meyve.png",0)
print(img[100][100])
print(grayscale[100][100])
print(imggray[100][100])
cv2.imshow("rgb img",img)
cv2.imshow("grayscale",grayscale)
cv2.imshow("imggray",imggray)
cv2.waitKey(0)
cv2.destroyAllWindows()

print(img[200,200,1])