# Hand Gesture Controlled LED System

A real-time hand gesture recognition project using Python, OpenCV, MediaPipe, and Arduino UNO.

## Project Description

This project detects the number of extended fingers using a webcam and controls five LEDs connected to an Arduino UNO.

The system recognizes hand gestures and switches on the corresponding number of LEDs.

## Technologies Used

- Python
- OpenCV
- MediaPipe
- Arduino UNO
- Arduino IDE
- PySerial

## Hardware Requirements

- Arduino UNO
- 5 LEDs
- 5 resistors (220Ω or 330Ω)
- Breadboard
- Jumper wires
- USB cable
- Computer with webcam

## LED Connections

| LED | Arduino Pin |
|---|---|
| LED 1 | 6 |
| LED 2 | 7 |
| LED 3 | 8 |
| LED 4 | 9 |
| LED 5 | 10 |

## Python Setup

Install the required libraries:

```bash
pip install mediapipe==0.10.21 opencv-python pyserial
```

## How to Run

1. Connect the Arduino UNO to the computer.
2. Upload the Arduino code.
3. Check the Arduino COM port.
4. Update the COM port in `hand_gesture.py` if necessary.
5. Run the Python program:

```bash
python hand_gesture.py
```

## How It Works

The webcam captures hand movements. MediaPipe detects hand landmarks, and Python calculates the number of extended fingers. The detected finger count is sent to the Arduino through serial communication to control the LEDs.

## Author

Kalpani M. Liyanage
