import cv2

img=cv2.imread("kadin.jpeg")
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (1,1), 0)

sobelx = cv2.Sobel(gray, cv2.CV_64F, 1,0,3)
sobelx2= cv2.Sobel(gray, cv2.CV_64F, 1,0,5)

sobely= cv2.Sobel(gray, cv2.CV_64F, 0,1,3)
sobel = cv2.magnitude(sobelx, sobely)
sobel = cv2.convertScaleAbs(sobel)


lap = cv2.Laplacian(blur, cv2.CV_64F)
lap = cv2.convertScaleAbs(lap)

cv2.imshow("img",img)
cv2.imshow("sobelx",sobelx)
cv2.imshow("sobelx2",sobelx2)
cv2.imshow("sobely",sobely)
cv2.imshow("sobel",sobel)
cv2.imshow("lap",lap)

cv2.waitKey(0)
cv2.destroyAllWindows()

# SOBEL===1.TÜREV ALIR VE YÖNLÜDÜR,X VE Y YONLERİNDE KENAR ARAR KONTROLLÜ


#LAPLACİAN =İKİNCİ TUREV ALIR VE YÖNSÜZDÜR
#HER YONDEKİ KENARI AYNI ANDA YAKALAR
#GÜRÜLTÜYE COK HASSAS
#HER YONDE KENAR ARAR
#DAHA GÜRÜLTÜLÜ DAHA KARANLIK DAHA SERT
#KUCUK DEGISIMLER BİLE KENAR SAYILIR

