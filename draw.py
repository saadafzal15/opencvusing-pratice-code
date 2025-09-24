import numpy as np
import cv2 as cv

#img=cv.imread('Photos/cat.jpg')
#cv.imshow('cat',img)
blankimg=np.zeros((500,500,3),dtype='uint8')

cv.rectangle(blankimg,(5,5),(450,450),(0,0,255),thickness=1)

cv.circle(blankimg,(blankimg.shape[1]//2,blankimg.shape[0]//2),60,(0,0,255),thickness=-1)
cv.line(blankimg,(0,0),(100,100),(0,0,255),thickness=2)
cv.putText(blankimg,"My name is saad afzal ",(20,255),cv.FONT_HERSHEY_TRIPLEX,1.0,(255,255,255),thickness=2)
cv.imshow('circle',blankimg)


cv.waitKey(0)