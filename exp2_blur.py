import cv2
path = r"C:\projects\PL\HTML & CSS\thumbnails\thumbnail-2.webp"
image = cv2.imread(path)
cv2.imshow("original", image)
cv2.waitKey(0)
blur = cv2.GaussianBlur(image,(5,5),10)
cv2.imshow("blurred", blur)
cv2.waitKey(0)
cv2.destroyAllWindows()