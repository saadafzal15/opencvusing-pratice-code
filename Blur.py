import cv2 as cv
img=cv.imread('Photos/park.jpg')
cv.imshow('img',img)
#converting to gray scale 
imggray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)

#blur image 
blurimg=cv.GaussianBlur(img,(7,7),cv.BORDER_DEFAULT)

#image cascade

cannyimage=cv.Canny(blurimg,200,200)

#Dilated Image 
dilatedimage=cv.dilate(cannyimage,(7,7),iterations=3  )

#eroding image

erodingImage=cv.dilate(dilatedimage,(7,7),iterations=1  )

#resizeimage 

#resizeimage=cv.resize(img,(300,300),interpolation=cv.INTER_CUBIC)

#Crop Image 

cropImage=img[0:300,100:400]


cv.imshow('cropimage',cropImage)

#cv.imshow('resizedimage',resizeimage)
#cv.imshow('imggray',imggray)
#cv.imshow('blur',blurimg)
#cv.imshow('canny',cannyimage)
#cv.imshow('dilatedimage',dilatedimage)
#cv.imshow('erodingImage',erodingImage)





cv.waitKey(0)