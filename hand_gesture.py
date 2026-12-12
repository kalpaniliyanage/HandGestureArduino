
import cv2
import mediapipe as mp
import serial
import time

# Connect to Arduino
arduino = serial.Serial('COM4', 9600)
time.sleep(2)

# Initialize MediaPipe
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# Open laptop camera
camera = cv2.VideoCapture(0)

last_fingers = -1

while camera.isOpened():

    success, frame = camera.read()

    if not success:
        break

    # Mirror camera image
    frame = cv2.flip(frame, 1)

    # Convert BGR to RGB
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Detect hand
    result = hands.process(rgb)

    fingers = 0

    if result.multi_hand_landmarks:

        for hand_index, hand_landmarks in enumerate(result.multi_hand_landmarks):

            # Draw hand landmarks
            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            landmarks = hand_landmarks.landmark

            # Get hand type
            hand_type = result.multi_handedness[hand_index].classification[0].label

            # Detect thumb
            thumb_tip = landmarks[4]
            thumb_ip = landmarks[3]

            if hand_type == "Right":
                if thumb_tip.x < thumb_ip.x:
                    fingers += 1
            else:
                if thumb_tip.x > thumb_ip.x:
                    fingers += 1

            # Detect other four fingers
            tips = [8, 12, 16, 20]
            pips = [6, 10, 14, 18]

            for tip, pip in zip(tips, pips):

                if landmarks[tip].y < landmarks[pip].y:
                    fingers += 1

    # Send finger count to Arduino
    led_command = min(fingers, 5)

    if led_command != last_fingers:

        arduino.write(str(led_command).encode())
        last_fingers = led_command

    # Display finger count
    cv2.putText(
        frame,
        "Fingers: " + str(fingers),
        (30, 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 0, 255),
        3
    )

    # Display project name
    cv2.putText(
        frame,
        "HAND GESTURE CONTROL",
        (30, 110),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2
    )

    # Show camera
    cv2.imshow(
        "Arduino Hand Gesture Project",
        frame
    )

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Turn off all LEDs
arduino.write(b'0')

camera.release()
arduino.close()
hands.close()

cv2.destroyAllWindows()
