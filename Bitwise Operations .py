import numpy as np
import cv2 as cv

# Load images
img1 = cv.imread('doituyenvn.jpg')      # background
img2 = cv.imread('logophenikaa.png')   # logo

assert img1 is not None, "file could not be read"
assert img2 is not None, "file could not be read"

# Background size
bg_h, bg_w, bg_c = img1.shape

# Logo size
rows, cols, channels = img2.shape

# Calculate center position
x = (bg_w - cols) // 2
y = (bg_h - rows) // 2

# Create ROI in center
roi = img1[y:y+rows, x:x+cols]

# Convert logo to grayscale
img2gray = cv.cvtColor(img2, cv.COLOR_BGR2GRAY)

# Create mask
ret, mask = cv.threshold(img2gray,240,255,cv.THRESH_BINARY_INV)

# Inverse mask
mask_inv = cv.bitwise_not(mask)

# Black-out area of logo in ROI
img1_bg = cv.bitwise_and(roi,roi,mask=mask_inv)

# Take only logo region
img2_fg = cv.bitwise_and(img2,img2,mask=mask)

# Add logo to ROI
dst = cv.add(img1_bg, img2_fg)

# Put result back into image
img1[y:y+rows, x:x+cols] = dst

# Show result
cv.imshow('Result', img1)

cv.waitKey(0)
cv.destroyAllWindows()