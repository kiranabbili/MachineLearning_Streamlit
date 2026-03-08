import cv2
import numpy as np

# -------------------------------
# LOAD CAMERA CALIBRATION
# -------------------------------
CALIB_FILE = "AKK/camera_calibration.npz"

try:
    calib = np.load(CALIB_FILE)
    camera_matrix = calib["camera_matrix"]
    dist_coeffs = calib["dist_coeffs"]
except FileNotFoundError:
    print(f"ERROR: Calibration file not found: {CALIB_FILE}")
    exit()
except KeyError:
    print("ERROR: Invalid calibration file keys")
    exit()

print("Camera Matrix:\n", camera_matrix)
print("Distortion Coeffs:\n", dist_coeffs)

# -------------------------------
# CAMERA INITIALIZATION
# -------------------------------
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("ERROR: Camera not accessible")
    exit()

# -------------------------------
# MAIN LOOP
# -------------------------------
while True:
    ret, frame = cap.read()
    if not ret:
        print("ERROR: Failed to grab frame")
        break

    h, w = frame.shape[:2]

    new_camera_mtx, roi = cv2.getOptimalNewCameraMatrix(
        camera_matrix, dist_coeffs, (w, h), 1, (w, h)
    )

    undistorted = cv2.undistort(
        frame, camera_matrix, dist_coeffs, None, new_camera_mtx
    )

    cv2.imshow("Undistorted Feed", undistorted)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
