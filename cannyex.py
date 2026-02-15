import cv2

cap=cv2.VideoCapture(0)

while True:
    ret,frame=cap.read()
    frame=cv2.flip(frame,1)
    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    canny=cv2.Canny(gray,150,300)


    if cv2.waitKey(30) & 0xff==ord("q"):
        break

    cv2.imshow("canny",canny)

cap.release()
cv2.destroyAllWindows()






