#basic function and code
import cv2
a=cv2.imread('messi.jpg')
cv2.imshow('aaa',a)

b=cv2.resize(a,(100,100))
cv2.imshow('hehe',b)
cv2.waitKey(0)