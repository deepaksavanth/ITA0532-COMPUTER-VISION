import cv2
path = r"C:\Users\thand\OneDrive\Pictures\dog.jpg"
image = cv2.imread(path)
cv2.imshow("original", image)
cv2.waitKey(0)
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
cv2.imshow("grayscale", gray_image)
cv2.waitKey(0)
canny_edges = cv2.Canny(gray_image, 100, 200)
cv2.imshow("canny_edges", canny_edges)
cv2.waitKey(0)
cv2.destroyAllWindows()