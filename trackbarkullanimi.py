import cv2
import numpy as np

def fonks(x):
    pass
tuval=np.zeros((512,512,3),np.uint8)
cv2.namedWindow("tuval")
cv2.createTrackbar("r","tuval",0,255,fonks)
cv2.createTrackbar("g","tuval",0,255,fonks)
cv2.createTrackbar("b","tuval",0,255,fonks)
switch="0: OFF, 1: ON"

cv2.createTrackbar("switch","tuval",0,1,fonks)

while True:
    cv2.imshow("tuval",tuval)
    if cv2.waitKey(1) & 0xff == ord("q"):
        break
    r=cv2.getTrackbarPos("r","tuval")
    g=cv2.getTrackbarPos("g","tuval")
    b=cv2.getTrackbarPos("b","tuval")
    s=cv2.getTrackbarPos("switch","tuval")

    if s==0:
        tuval[:]=[0,0,0]
    if s==1:
        tuval[:]=[b,g,r]


cv2.waitKey(0)
cv2.destroyAllWindows()