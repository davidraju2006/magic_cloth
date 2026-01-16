import cv2
import numpy as np
import time

cap = cv2.VideoCapture(0)
time.sleep(2)

print("📌 Capturing background... Move away!")
time.sleep(3)

ret, background = cap.read()
if not ret:
    print("❌ Camera not working")
    cap.release()
    exit()

background = cv2.flip(background, 1)

print("✅ Background captured! Show BLUE cloak now.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # ✅ BLUE HSV range (works for most blue cloth)
    lower_blue = np.array([90, 80, 40])
    upper_blue = np.array([130, 255, 255])

    mask = cv2.inRange(hsv, lower_blue, upper_blue)

    # Remove noise
    mask = cv2.medianBlur(mask, 5)
    kernel = np.ones((3, 3), np.uint8)

    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=2)
    mask = cv2.morphologyEx(mask, cv2.MORPH_DILATE, kernel, iterations=2)

    mask_inv = cv2.bitwise_not(mask)

    cloak_area = cv2.bitwise_and(background, background, mask=mask)
    normal_area = cv2.bitwise_and(frame, frame, mask=mask_inv)

    final = cv2.add(cloak_area, normal_area)

    cv2.imshow("Invisible Cloak", final)
    cv2.imshow("Mask", mask)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
