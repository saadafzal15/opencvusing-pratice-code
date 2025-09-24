import cv2 as cv
import numpy as np

img=cv.imread('Photos/park.jpg')

#cv.imshow('simpleImg',img)

def TranslateImage(img,x,y):
    transmat=np.float32([[1,0,x],[0,1,y]])
    dimesions=(img.shape[1],img.shape[0])    
    
    return cv.warpAffine(img,transmat,dimesions)


def rotateImg(img,angle,rotpoint=None):
    (height,width)=img.shape[:2]
    print(height,width)
    if(rotpoint==None):
        rotpoint=(width//2,height//2)
    rotmat=cv.getRotationMatrix2D(rotpoint,angle,1.0)    
    dimension=(width,height)
    return cv.warpAffine(img,rotmat,dimension)    
        
#resize image    
resizeimage=cv.resize(img,(300,300),interpolation=cv.INTER_CUBIC)
#flip image
flipimage=cv.flip(img,-0)

traslateimage=TranslateImage(img,200,0)
rotate_image=rotateImg(img,20)
cv.imshow('traslateimg',traslateimage)
cv.imshow('rotate Image',rotate_image)
cv.imshow('resize',resizeimage)
cv.imshow('flip image',flipimage)






cv.waitKey(0);