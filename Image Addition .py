import numpy as np
import cv2 as cv

x = np.uint8([250])
y = np.uint8([10])

print(x+y)
print(cv.add(x,y))

img1 = cv.imread("anhchuoivang.jpg")
img2 = cv.imread("sieunhannhen.jpg")
assert img1 is not None, "Khong tim that anh 1"
assert img2 is not None, "Khong tim that anh 2"
assert img1.shape != img2.shape, "Hai anh khong cung kich thuoc, doi size"
img2 = cv.resize(img2, (img1.shape[1], img1.shape[0]))
assert img1.shape == img2.shape, "Hai anh cùng kich thuoc sau khi resize"

cv2anh = cv.add(img1,img2)
np2anh = img1 + img2
cv.imshow("cv2anh", cv2anh)
cv.imshow("np2anh", np2anh)
cv.waitKey(0)   
cv.destroyAllWindows()


