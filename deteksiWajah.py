import cv2
import numpy as np

# Warna Pena (Hijau)
lower_color = np.array([35, 100, 100])
upper_color = np.array([85, 255, 255])

points = []
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

while True:
    ret, frame = cap.read()
    if not ret: break

    frame = cv2.flip(frame, 1)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    mask = cv2.inRange(hsv, lower_color, upper_color)
    mask = cv2.medianBlur(mask, 5)

    contours, _ = cv2.findContours(mask.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    if len(contours) > 0:
        c = max(contours, key=cv2.contourArea)
        ((x, y), radius) = cv2.minEnclosingCircle(c)

        if radius > 15:
            # Ambil titik tengah
            M = cv2.moments(c)
            center = (int(M["m10"] / M["m00"]), int(M["m01"] / M["m00"]))

            # Gambar kursor kuning di ujung pena
            cv2.circle(frame, center, 10, (0, 255, 255), -1)
            points.append(center)

    # Gambar garisnya (Warna Kuning stabil)
    for i in range(1, len(points)):
        cv2.line(frame, points[i - 1], points[i], (0, 255, 255), 5)

    cv2.imshow("Virtual Paint Simple", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('c'):  # Hapus layar
        points = []
    elif key == ord('q'):  # Keluar
        break

cap.release()
cv2.destroyAllWindows()