import cv2
import numpy as np
import time 
import PoseEstimationModule as pem

cap=cv2.VideoCapture("curls.mp4")
detector=pem.PoseDetector()
pTime=0
count=0
direction=0

while True:
    success,img=cap.read()
    img=cv2.resize(img,(1280,720))
   # img=cv2.imread('test.jpg')
    img=detector.findPose(img,False)

    lmList=detector.findPosition(img,False)
    #print(lmList)
    if len(lmList)!=0:
        #Right Arm
        #detector.findAngle(img,12,14,16)
        #Left Arm
       angle= detector.findAngle(img,11,13,15)
       percentage=np.interp(angle,(210,310),(0,100))
       bar=np.interp(angle,(220,310),(650,100))
       #print(angle,percentage)

       #checking for the dumbell curls
       color=(255,255,255)
       if percentage==100:
           color=(0,0,255)
           if direction==0:
               count+=0.5
               direction=1
       if percentage==0:
           color=(0,0,255)
           if direction==1:
               count+=0.5
               direction=0

       print(count)
       cv2.rectangle(img,(1100,100),(1175,650),color,3)
       cv2.rectangle(img,(1100,int(bar)),(1175,650),color,cv2.FILLED)
       cv2.putText(img,f'{int(percentage)}%',(1100,75),cv2.FONT_HERSHEY_PLAIN,4,color,4)


        #Draw Curls Count
       cv2.rectangle(img,(0,450),(250,720),(255,255,255),cv2.FILLED)
       cv2.putText(img,f'{int(count)}',(45,670),cv2.FONT_HERSHEY_PLAIN,15,(255,255,0),25)

    cTime=time.time()
    fps=1/(cTime-pTime)
    pTime=cTime

    cv2.putText(img,f'FPS:{int(fps)}',(50,100),cv2.FONT_HERSHEY_PLAIN,5,(255,255,0),5)


    cv2.imshow("image",img)
    if cv2.waitKey(1) & 0xFF==ord('q'):
        break 

cap.release()
cv2.destroyAllWindows()