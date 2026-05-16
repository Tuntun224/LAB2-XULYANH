import numpy as np
import cv2 as cv

img1 = cv.imread("anhchuoivang.jpg")
img2 = cv.imread("sieunhannhen.jpg")
img2 = cv.resize(img2, (img1.shape[1], img1.shape[0]))

dst =cv.addWeighted(img1,0.3,img2,0.7,0)      
#dst = img1*a + img2*b + c ( a,b: 0-1, c: 0-100)
# a,b: độ ảnh hưởng của mỗi ảnh, c: độ sáng cộng thêm toàn ảnh

cv.imshow("dst",dst)
cv.waitKey(0)
cv.destroyAllWindows()
