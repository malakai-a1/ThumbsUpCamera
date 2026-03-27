import cv2
import mediapipe as mp
import time
import os
from datetime import datetime

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

def is_thumbs_up(hand_landmarks):
    lm = hand_landmarks.landmark

    thumb_up = lm[4].y < lm[3].y < lm[2].y

    fingers_curled = all(
        lm[tip].y > lm[tip-2].y
        for tip in [8, 12, 16, 20]
    )

    return thumb_up and fingers_curled

def save_photo(frame, save_dir="~/Pictures"):
    save_dir = os.path.expanduser(save_dir)
    os.makedirs(save_dir, exist_ok=True)
    filename = f"thumbs_up_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
    path = os.path.join(save_dir, filename)
    cv2.imwrite(path, frame)
    print(f"Photo saved: {path}")
    return path

cap = cv2.VideoCapture(0)
hold_start = None
HOLD_DURATION = 1.0  # seconds
cooldown_until = 0

with mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7) as hands:
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb)

        now = time.time()
        detected = False

        if results.multi_hand_landmarks and now > cooldown_until:
            for hand_lm in results.multi_hand_landmarks:
                mp_draw.draw_landmarks(frame, hand_lm, mp_hands.HAND_CONNECTIONS)

                if is_thumbs_up(hand_lm):
                    detected = True
                    if hold_start is None:
                        hold_start = now

                    elapsed = now - hold_start
                    remaining = HOLD_DURATION - elapsed

                    bar_w = int((elapsed / HOLD_DURATION) * 200)
                    cv2.rectangle(frame, (20, 20), (220, 45), (50, 50, 50), -1)
                    cv2.rectangle(frame, (20, 20), (20 + bar_w, 45), (0, 200, 100), -1)
                    cv2.putText(frame, f"Hold... {remaining:.1f}s", (25, 38),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)

                    if elapsed >= HOLD_DURATION:
                        save_photo(frame)
                        cv2.putText(frame, "Saved!", (220, 38),
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 150), 2)
                        hold_start = None
                        cooldown_until = now + 2.0

        if not detected:
            hold_start = None

        cv2.imshow("Thumbs Up Camera", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()
