import cv2
from utils import get_limits
from PIL import Image
yellow=(0,128,0)
cap=cv2.VideoCapture(0)
while True:
  ret,frame=cap.read()
  hsvimg=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
  lower,upper=get_limits(yellow)
  mask=cv2.inRange(hsvimg,lower,upper)
  mask_=Image.fromarray(mask)
  boundbox=mask_.getbbox()
  if boundbox is not None:
    x1,y1,x2,y2=boundbox
    frame=cv2.rectangle(frame,(x1,y1),(x2,y2),(255,0,0),10)

  cv2.imshow('hsv',frame)
  if cv2.waitKey(1) & 0xFF == ord('q'):
    break
cap.release()
cv2.destroyAllWindows()
