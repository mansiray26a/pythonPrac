import cv2
import numpy as np

# Open webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Webcam not detected!")
    exit()

print("Press Q to quit")
print("Press S to save a frame")

while True:
    ret, frame = cap.read()

    if not ret:
        break

    # Mirror webcam
    frame = cv2.flip(frame, 1)

    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Resize for dot matrix effect
    small = cv2.resize(gray, (120, 70))

    # Create black canvas
    output = np.zeros((700, 1200, 3), dtype=np.uint8)

    # Draw white LED dots
    for y in range(70):
        for x in range(120):

            brightness = small[y, x]

            radius = int(1 + brightness / 35)

            if radius > 1:
                cv2.circle(
                    output,
                    (x * 10 + 5, y * 10 + 5),
                    radius,
                    (255, 255, 255),
                    -1
                )

    cv2.imshow("MY DIGITAL EYES", output)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):
        break

    if key == ord('s'):
        cv2.imwrite("my_digital_eyes.png", output)

cap.release()
cv2.destroyAllWindows()