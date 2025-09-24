import cv2 as cv
#for image read 
#img=cv.imread('Photos/cat_large.jpg')
#cv.imshow('cat',img)

capture=cv.VideoCapture('Videos/dog.mp4')
while True:
    isTrue,frame=capture.read()
    cv.imshow('Video',frame)
    if cv.waitKey(50) & 0xFF==ord('d'):
        break   

capture.release()
cv.destroyAllWindows()
cv.waitKey(0)