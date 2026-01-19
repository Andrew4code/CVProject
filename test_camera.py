import cv2

# Încercăm indexul 0 (camera principală)
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("EROARE: Nu pot deschide camera! Verifică dacă e conectată.")
else:
    print("Camera s-a deschis! Încerc să citesc o imagine...")
    ret, frame = cap.read()
    
    if not ret:
        print("EROARE: Camera e deschisă, dar nu trimite imagini (ecran negru).")
    else:
        print("SUCCES: Am citit imaginea! Apasă orice tastă pe fereastră ca să ieși.")
        cv2.imshow("Test Camera", frame)
        cv2.waitKey(0)

cap.release()
cv2.destroyAllWindows()