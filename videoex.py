import cv2
cap=cv2.VideoCapture(0)

while True:
    ret,frame=cap.read()
    frame=cv2.flip(frame,1)

    if cv2.waitKey(1) & 0xFF==ord('q'):
        break

    if ret==True:
        cv2.imshow("webcam",frame)


