import cv2
import numpy as np


img = cv2.imread("ID_Kiran.jpg",0)   # Replace with your image path
#cv2.imshow("Original Image", img)
#resized = cv2.resize(img, (300, 300))
#gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#cv2.imshow("Gray",gray)
#cv2.imshow("resized", resized)
#cv2.line(img, (50, 50), (350, 50), (255, 0, 0), 2)
#cv2.rectangle(img, (50, 100), (350, 200), (0, 255, 0), 2)
#cv2.circle(img, (460, 650), 30, (0, 0, 255), -1)

#img = np.zeros((300, 500, 3), dtype=np.uint8)
_, thresh = cv2.threshold(img, 150, 255, cv2.THRESH_BINARY)

'''cv2.putText(img, "OpenCV Practice",
            (50, 150),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (255, 255, 255),
            2)

cv2.imshow("Text Image", img)'''

#edges = cv2.Canny(img, 100, 200)


#cv2.imshow("Edges", edges)
cv2.imshow("threshold",thresh)
#cv2.imshow("Shapes", img)
cv2.waitKey(0)
cv2.destroyAllWindows()