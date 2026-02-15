import cv2
import numpy as np

img=cv2.imread("logo.png")
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
gray=np.float32(gray)

corners=cv2.goodFeaturesToTrack(gray,30,0.01,20)
corners=np.int32(corners)

for corner in corners:
    x,y=corner.ravel()
    cv2.circle(img,(x,y),2,(80,80,200),-1)

cv2.imshow("img",img)
cv2.waitKey(0)
cv2.destroyAllWindows()