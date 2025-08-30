import cv2
import mediapipe as mp
import pyttsx3

# Init Text-to-Speech
engine = pyttsx3.init()
engine.setProperty('rate', 160)

# Init MediaPipe
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)

# For Webcam
cap = cv2.VideoCapture(0)

prev_gesture = ""

def speak(text):
    engine.say(text)
    engine.runAndWait()

def fingers_up(hand_landmarks):
    finger_states = []
    tips = [4, 8, 12, 16, 20]
    pip = [2, 6, 10, 14, 18]
    
    for tip, pip_joint in zip(tips[1:], pip[1:]):  # Skip thumb
        finger_states.append(hand_landmarks.landmark[tip].y < hand_landmarks.landmark[pip_joint].y)

    # Thumb logic (x-coordinate because thumb is horizontal)
    thumb_state = hand_landmarks.landmark[4].x < hand_landmarks.landmark[3].x
    finger_states.insert(0, thumb_state)

    return finger_states

while cap.isOpened():
    success, image = cap.read()
    if not success:
        continue

    image = cv2.flip(image, 1)
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb_image)

    gesture = "Show a Gesture"

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_drawing.draw_landmarks(image, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            fingers = fingers_up(hand_landmarks)

            # Define Gesture Conditions
            if fingers == [True, True, True, True, True]:
                gesture = "Hello"
            elif fingers == [False, True, True, True, True]:
                gesture = "Thank You"
            elif fingers == [False, False, False, False, False]:
                gesture = "Yes"
            else:
                gesture = "Unclear"

    # Display and Speak
    if gesture != "Show a Gesture" and gesture != prev_gesture and gesture != "Unclear":
        speak(gesture)
        prev_gesture = gesture

    cv2.putText(image, gesture, (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0) if gesture != "Show a Gesture" else (0, 0, 255), 3)
    cv2.imshow("SignWave Simulation", image)

    if cv2.waitKey(5) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()



