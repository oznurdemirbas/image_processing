import cv2
import numpy as np

tuval=np.zeros((600,600,3),np.uint8)+120

cv2.rectangle(tuval,(100,100),(300,300),(123,45,89),-1)
cv2.circle(tuval,(300,300),50,(180,90,60),-1)
cv2.line(tuval,(250,250),(450,450),(45,190,200),15)
cv2.putText(tuval,"open cv ile tuval",(100,100),cv2.FONT_HERSHEY_SIMPLEX,1,(10,90,190),2)
print(tuval)
cv2.imshow("tuval",tuval)
cv2.waitKey(0)
cv2.destroyAllWindows()
