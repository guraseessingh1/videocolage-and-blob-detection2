import cv2

image = cv2.imread("assets/ghost.png")
cv2.imshow("Ghost image image",image)

gussaian_image = cv2.GaussianBlur(image,(9,9),0)
cv2.imshow("Gussian image",gussaian_image)

median_image = cv2.medianBlur(image,11)
cv2.imshow("median image",median_image)

pixel_diameter = 10
sigmacolor = 90
sigmaspace = 95
bilateral_image = cv2.bilateralFilter(image,pixel_diameter,sigmacolor,sigmaspace) 
cv2.imshow("bilateral image",bilateral_image)

cv2.imwrite("assets/bordered_scenery.png",image)


cv2.waitKey(0)
cv2.destroyAllWindows()