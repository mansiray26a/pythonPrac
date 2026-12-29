import cv2
import numpy as np
import os

# Load your eye photograph
image = cv2.imread("eyes.jpg")

if image is None:
    print("Error: Put eyes.jpg in the project folder!")
    exit()

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Resize
COLS = 120
ROWS = 60
SPACING = 10

gray = cv2.resize(gray, (COLS, ROWS))

WIDTH = COLS * SPACING
HEIGHT = ROWS * SPACING

# Create video
video = cv2.VideoWriter(
    "blinking_eyes.mp4",
    cv2.VideoWriter_fourcc(*"mp4v"),
    24,
    (WIDTH, HEIGHT)
)

def make_frame(openness):

    h = max(1, int(ROWS * openness))

    resized = cv2.resize(gray, (COLS, h))

    canvas = np.zeros((ROWS, COLS), dtype=np.uint8)

    start = (ROWS - h) // 2
    canvas[start:start+h, :] = resized

    output = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)

    for y in range(ROWS):
        for x in range(COLS):

            brightness = canvas[y, x]

            if brightness > 35:

                radius = 3

                cv2.circle(
                    output,
                    (x * SPACING + 5, y * SPACING + 5),
                    radius,
                    (255, 255, 255),
                    -1
                )

    return output


# Animation
def blink():

    # Eyes open
    for _ in range(20):
        video.write(make_frame(1.0))

    # Closing
    for i in range(12):
        value = 1 - (i + 1) / 12
        video.write(make_frame(max(0.04, value)))

    # Closed
    for _ in range(5):
        video.write(make_frame(0.04))

    # Opening
    for i in range(12):
        value = (i + 1) / 12
        video.write(make_frame(value))

    # Open again
    for _ in range(20):
        video.write(make_frame(1.0))


# Repeat animation
for _ in range(3):
    blink()

video.release()

print("Your blinking eye video is ready!")
print("Saved as blinking_eyes.mp4")