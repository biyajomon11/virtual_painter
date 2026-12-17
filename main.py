
import cv2
import HandTrackingModule as htm
import numpy as np

# Initialize hand detector
detector = htm.HandDetector()

# Start webcam
vd = cv2.VideoCapture(0)

# Default drawing colour
draw_color = (0, 0, 255)

# Create black canvas
img_canvas = np.zeros((720, 1280, 3), np.uint8)  #unint8 - to hold 8 bit

# Previous coordinates
xp, yp = 0, 0

# Eraser and clear status
eraser = False
clear_triggered = False

while True:

    success, frame = vd.read()

    if not success:
        print("Camera is not detected")
        break

    # Resize and flip frame
    frame = cv2.resize(frame, (1280, 720))
    frame = cv2.flip(frame, 1)

    # Draw toolbar
    cv2.rectangle(frame,pt1= (30, 10), pt2=(200, 100), color=(0, 0, 255), thickness=-1)
    cv2.rectangle(frame, pt1=(230, 10), pt2=(400, 100), color=(200, 50, 0), thickness=-1)
    cv2.rectangle(frame, pt1=(430, 10), pt2=(600, 100), color=(0, 255, 0), thickness=-1)
    cv2.rectangle(frame, pt1=(630, 10), pt2=(800, 100), color=(255, 255, 0), thickness=-1)
    cv2.rectangle(frame, pt1=(830, 10), pt2=(1000, 100), color=(255, 255, 255), thickness=-1)
    cv2.rectangle(frame, pt1=(1030, 10), pt2=(1250, 100), color=(200, 200, 200), thickness=-1)

    # Toolbar labels
    cv2.putText(frame, text='Eraser', org=(870, 60),
               fontFace=cv2.FONT_HERSHEY_COMPLEX, fontScale=0.7, color=(0, 0, 0), thickness=2)

    cv2.putText(frame, text='Clear', org=(1080, 60),
               fontFace= cv2.FONT_HERSHEY_COMPLEX, fontScale=0.7, color=(0, 0, 0), thickness=2)

    # Detect hands
    hands, frame = detector.findHands(frame)

    if hands:

        # Get hand landmarks
        lmList = hands[0]['lmList']

        # Index fingertip
        x1, y1 = lmList[8][0], lmList[8][1]

        # Middle fingertip
        x2, y2 = lmList[12][0], lmList[12][1]

        # Detect raised fingers
        fingers = detector.fingersUp(hands[0])

        # Selection mode: index + middle finger
        if fingers[1] and fingers[2]:

            xp, yp = 0, 0

            # Reset clear trigger when finger leaves Clear button
            if not (1030 < x1 < 1250 and 10 < y1 < 100):
                clear_triggered = False

            if 10 < y1 < 100:

                # Red
                if 30 < x1 < 200:
                    draw_color = (0, 0, 255)
                    eraser = False

                # Blue
                elif 230 < x1 < 400:
                    draw_color = (200, 50, 0)
                    eraser = False

                # Green
                elif 430 < x1 < 600:
                    draw_color = (0, 255, 0)
                    eraser = False

                # Cyan
                elif 630 < x1 < 800:
                    draw_color = (255, 255, 0)
                    eraser = False

                # Eraser
                elif 830 < x1 < 1000:
                    eraser = True

                # Clear Canvas
                elif 1030 < x1 < 1250:

                    if not clear_triggered:
                        img_canvas = np.zeros(
                            (720, 1280, 3), np.uint8
                        )
                        clear_triggered = True

                    eraser = False

            # Selection indicator
            selection_color = (0, 0, 0) if eraser else draw_color

            cv2.rectangle(
                frame, (x1, y1), (x2, y2),
                selection_color, cv2.FILLED
            )

        # Drawing mode: index finger only
        elif fingers[1] and not fingers[2]:

            # Choose brush or eraser
            if eraser:
                color = (0, 0, 0)
                thickness = 30
            else:
                color = draw_color
                thickness = 5

            # Show fingertip
            cv2.circle(frame, (x1, y1), 15, color, cv2.FILLED)

            # Initialize starting point
            if xp == 0 and yp == 0:
                xp, yp = x1, y1

            # Draw on webcam frame
            cv2.line(
                frame, (xp, yp), (x1, y1),
                color, thickness
            )

            # Draw on canvas
            cv2.line(img_canvas, (xp, yp), (x1, y1),color, thickness)

            # Update coordinates
            xp, yp = x1, y1

        else:
            xp, yp = 0, 0

    else:
        xp, yp = 0, 0

    # Combine canvas with webcam frame
    img_gray = cv2.cvtColor(img_canvas, cv2.COLOR_BGR2GRAY)

    ret, img_inv = cv2.threshold(
        img_gray, 50, 255, cv2.THRESH_BINARY_INV
    )

    img_inv = cv2.cvtColor(img_inv, cv2.COLOR_GRAY2BGR)

    frame = cv2.bitwise_and(frame, img_inv)
    frame = cv2.bitwise_or(frame, img_canvas)

    # Display output
    cv2.imshow('Virtual Painter', frame)

    # Press ESC to exit
    if cv2.waitKey(1) & 0xFF == 27:
        break

# Release resources
vd.release()
cv2.destroyAllWindows()
