import cv2

img=cv2.imread("meyve.png")
blur=cv2.blur(img,(4,4))
blur2=cv2.blur(img,(9,9))

cv2.imshow("img",img)
cv2.imshow("blur",blur)
cv2.imshow("blur2",blur2)


cv2.waitKey(0)
cv2.destroyAllWindows()

#KOMŞU PİKSELLERİM ORTALAMASI ALINIR
#GÖRÜNTÜ YUMAŞAR
#KENARLAR DA BOZULUR