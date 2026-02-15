import cv2

img=cv2.imread("medianblr.jpeg")
medianblur=cv2.medianBlur(img,5)
medianblur2=cv2.medianBlur(img,9)

cv2.imshow("img",img)
cv2.imshow("medianblur",medianblur)
cv2.imshow("medianblur2",medianblur2)

cv2.waitKey(0)
cv2.destroyAllWindows()

#KENARLARI DAHA İYİ KORUR
#SİYAH BEYAZ NOKTALARI TEMİZLER
