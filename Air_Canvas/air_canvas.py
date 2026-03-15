import cv2
import numpy as np
import mediapipe as mp
from datetime import datetime

# Initialize MediaPipe
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

canvas = None
prev_x, prev_y = 0, 0
brush_size = 5
color = (255, 0, 0)
mode = "DRAW"   # DRAW or ERASE

# Smoothing factor
alpha = 0.2
smooth_x, smooth_y = 0, 0

while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)

    if canvas is None:
        canvas = np.zeros_like(frame)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    # ----------- TOOLBAR -----------
    cv2.rectangle(frame, (0, 0), (640, 70), (50, 50, 50), -1)

    tools = ["BLUE", "GREEN", "RED", "ERASE", "CLEAR", "SAVE"]
    for i, tool in enumerate(tools):
        x1 = 10 + i * 105
        x2 = x1 + 100

        if tool == "BLUE":
            cv2.rectangle(frame, (x1, 10), (x2, 60), (255, 0, 0), -1)
        elif tool == "GREEN":
            cv2.rectangle(frame, (x1, 10), (x2, 60), (0, 255, 0), -1)
        elif tool == "RED":
            cv2.rectangle(frame, (x1, 10), (x2, 60), (0, 0, 255), -1)
        else:
            cv2.rectangle(frame, (x1, 10), (x2, 60), (0, 0, 0), -1)
            cv2.putText(frame, tool, (x1 + 5, 45),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                        (255, 255, 255), 2)

    # ----------- HAND DETECTION -----------
    if result.multi_hand_landmarks:
        hand = result.multi_hand_landmarks[0]
        mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

        # Index fingertip
        x = int(hand.landmark[8].x * frame.shape[1])
        y = int(hand.landmark[8].y * frame.shape[0])

        # Thumb tip
        x_t = int(hand.landmark[4].x * frame.shape[1])
        y_t = int(hand.landmark[4].y * frame.shape[0])

        # Distance → pinch detection
        dist = np.hypot(x - x_t, y - y_t)

        # ----------- SMOOTHING -----------
        smooth_x = int(alpha * x + (1 - alpha) * smooth_x)
        smooth_y = int(alpha * y + (1 - alpha) * smooth_y)

        # ----------- TOOL SELECTION -----------
        if y <= 70:
            prev_x, prev_y = 0, 0

            tool_index = smooth_x // 105

            if tool_index == 0:
                color, mode = (255, 0, 0), "DRAW"
            elif tool_index == 1:
                color, mode = (0, 255, 0), "DRAW"
            elif tool_index == 2:
                color, mode = (0, 0, 255), "DRAW"
            elif tool_index == 3:
                mode = "ERASE"
            elif tool_index == 4:
                canvas = np.zeros_like(frame)
            elif tool_index == 5:
                filename = f"drawing_{datetime.now().strftime('%H%M%S')}.png"
                cv2.imwrite(filename, canvas)

        # ----------- PINCH = DRAW -----------
        elif dist < 40:
            cv2.circle(frame, (smooth_x, smooth_y), 8, color, -1)

            if prev_x == 0 and prev_y == 0:
                prev_x, prev_y = smooth_x, smooth_y

            draw_color = (0, 0, 0) if mode == "ERASE" else color
            size = 25 if mode == "ERASE" else brush_size

            cv2.line(canvas,
                     (prev_x, prev_y),
                     (smooth_x, smooth_y),
                     draw_color,
                     size)

            prev_x, prev_y = smooth_x, smooth_y

        else:
            prev_x, prev_y = 0, 0

    # ----------- MERGE CANVAS -----------
    gray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
    _, inv = cv2.threshold(gray, 20, 255, cv2.THRESH_BINARY_INV)
    inv = cv2.cvtColor(inv, cv2.COLOR_GRAY2BGR)

    frame = cv2.bitwise_and(frame, inv)
    frame = cv2.bitwise_or(frame, canvas)

    # ----------- STATUS TEXT -----------
    cv2.putText(frame, f"MODE: {mode}", (10, 470),
                cv2.FONT_HERSHEY_SIMPLEX, 1,
                (255, 255, 255), 2)

    cv2.imshow("Smart Air Canvas", frame)

    key = cv2.waitKey(1)

    if key == 27:  # ESC
        break
    elif key == ord('+'):
        brush_size += 1
    elif key == ord('-'):
        brush_size = max(1, brush_size - 1)

cap.release()
cv2.destroyAllWindows()