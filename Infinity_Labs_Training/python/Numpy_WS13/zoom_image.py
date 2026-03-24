import cv2


def crop_center(image):
    rows, cols = image.shape[:2]
    return image[int(rows/4):-int(rows/4), int(cols/4):-int(cols/4)]


file_name = "Ramat_Hagolan.jpeg"
ramat_hagolan = cv2.imread(file_name)
cv2.imshow("Ramat Hagolan :)",ramat_hagolan)
cv2.waitKey(0)
cv2.imshow("Ramat Hagolan :)",crop_center(ramat_hagolan))
cv2.waitKey(0)

# print(f"Image shape: {numpy_image.shape}")