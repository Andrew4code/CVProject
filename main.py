import cv2
from fer import FER
import time

# 1. Initializam detectorul
print("Initializare detector emotii... (asteapta putin)")
try:
    emotion_detector = FER(mtcnn=True) 
    print("Detector initializat cu succes!")
except Exception as e:
    print(f"EROARE la initializarea FER: {e}")
    exit()

# 2. Pornim camera
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Nu pot deschide camera!")
    exit()

print("Am pornit video. Apasa 'q' pentru a iesi.")

while True:
    # Citim cadrul
    ret, frame = cap.read()
    if not ret:
        print("Eroare la citirea imaginii din camera.")
        break

    try:
        # Detectam emotiile
        analysis = emotion_detector.detect_emotions(frame)

        # Trecem prin fiecare fata detectata
        for face in analysis:
            # Extragem coordonatele
            (x, y, w, h) = face["box"]
            emotions = face["emotions"]
            dominant_emotion = max(emotions, key=emotions.get)
            score = emotions[dominant_emotion]
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            text = f"{dominant_emotion}: {score:.2f}"
            cv2.putText(frame, text, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

    except Exception as e:
        print(f"Eroare in timpul detectiei: {e}")
    cv2.imshow("Detector Emotii", frame)

    # Iesire cu tasta 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()