import cv2 as cv
 

#change existing video 
def rescaleframe(frame,scale=0.20):
    width=int(frame.shape[1]*scale)
    height=int(frame.shape[0]*scale)
    dimension=(width,height)
    return cv.resize(frame,dimension,interpolation=cv.INTER_AREA)

#for live video changing resolution 

def changes_resolution(width,height):
    capture.set(3,width)
    capture.set(3,height)
    
cv.waitKey(0)
img=cv.imread('Photos/cat_large.jpg')
cv.imshow('cat',img)
imageresize=rescaleframe(img)
cv.imshow('image',imageresize)

capture=cv.VideoCapture('Videos/dog.mp4')

while True:
    isTrue,frame=capture.read()
    frame_resized=rescaleframe(frame)
    cv.imshow('Video',frame)
    cv.imshow('video',frame_resized)
    if cv.waitKey(50) & 0xFF==ord('d'):
        break   

capture.release()
cv.destroyAllWindows()
cv.waitKey(0)
    