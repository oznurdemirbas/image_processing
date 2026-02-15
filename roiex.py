import cv2

img=cv2.imread("vosvos.jpeg")
print(img.shape)

roi=img[150:200,100:220]
cv2.imshow("roi",roi)
cv2.imshow("img",img)

cv2.waitKey(0)
cv2.destroyAllWindows()

#roi işlemi resmin bir bütününü degıl de bır kısmını alarak işlem yapmak demektir
#hedef bolgeye odaklanırız

