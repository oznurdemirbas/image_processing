import cv2

img=cv2.imread("meyve.png")


gaussian1=cv2.GaussianBlur(img,(3,3),0)
gaussian2=cv2.GaussianBlur(img,(3,3),5)
gaussian3=cv2.GaussianBlur(img,(7,7),0)
bltf=cv2.bilateralFilter(img,5,50,50)



cv2.imshow("img",img)
cv2.imshow("gaussian",gaussian1)
cv2.imshow("gaussian2",gaussian2)
cv2.imshow("gaussian3",gaussian3)
cv2.imshow("bltf",bltf)

cv2.waitKey(0)
cv2.destroyAllWindows()

#ORTADAKİ PİKSELE DAHA FAZLA AGIRLIK VERİR
#DAHA DOĞAL BULANIKLIK
#GÜRÜLTÜ AZALTMADA COK İYİ
