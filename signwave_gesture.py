import cv2
import mediapipe as mp
import pyttsx3

# Initialize
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.8, min_tracking_confidence=0.8)
mp_draw = mp.solutions.drawing_utils
engine = pyttsx3.init()

# Text-to-speech
def speak(text):
    print(f"Speaking: {text}")
    engine.say(text)
    engine.runAndWait()

# Detect which fingers are up
def get_finger_status(hand_landmarks):
    finger_tips = [8, 12, 16, 20]  # Index, Middle, Ring, Pinky
    finger_status = []
    
    # Thumb
    thumb_tip = hand_landmarks.landmark[4]
    thumb_ip = hand_landmarks.landmark[3]
    finger_status.append(thumb_tip.x < thumb_ip.x)

    # Other fingers
    for tip in finger_tips:
        fingertip_y = hand_landmarks.landmark[tip].y
        fingerpip_y = hand_landmarks.landmark[tip - 2].y
        finger_status.append(fingertip_y < fingerpip_y)

    return finger_status  # [Thumb, Index, Middle, Ring, Pinky]

# Gesture recognition
def recognize_gesture(fingers):
    if fingers == [False, True, True, True, True]:
        return "Hello"
    elif fingers == [False, False, False, False, False]:
        return "Yes"
    elif fingers == [True, False, False, False, False]:
        return "Stop"
    elif fingers == [False, True, True, False, False]:
        return "Good Morning"
    elif fingers == [True, False, False, False, True]:
        return "How are you?"
    return None

# Webcam
cap = cv2.VideoCapture(0)
prev_gesture = ""

while cap.isOpened():
    success, image = cap.read()
    if not success:
        continue

    image = cv2.flip(image, 1)
    rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(image, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            fingers = get_finger_status(hand_landmarks)
            gesture = recognize_gesture(fingers)

            if gesture and gesture != prev_gesture:
                speak(gesture)
                prev_gesture = gesture

            if gesture:
                cv2.putText(image, f"Gesture: {gesture}", (10, 50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)

    cv2.imshow("SignWave Simulation", image)
    if cv2.waitKey(5) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()






