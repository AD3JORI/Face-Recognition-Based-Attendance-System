import cv2
import sys
from datetime import datetime, timezone, timedelta
from utils import mark_attendance  # only import what you use

sys.path.append('/path/to/your/module')

def nigeria_time():
    """Return current Nigerian time (WAT, UTC+1)."""
    return datetime.now(timezone(timedelta(hours=1)))

def load_labels():
    """Load labels from labels.txt into a dictionary."""
    labels = {}
    try:
        with open("labels.txt") as f:
            for line in f:
                k, v = line.strip().split(",")
                labels[int(k)] = v
    except FileNotFoundError:
        print("[WARNING] labels.txt not found.")
    return labels

def main():
    labels = load_labels()
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.read("trainer.yml")

    cap = cv2.VideoCapture(0)
    print("Press q to quit.")
    last_logged = {}

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = cv2.CascadeClassifier(
            cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        ).detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            roi = gray[y:y+h, x:x+w]
            id_, conf = recognizer.predict(roi)
            name = labels.get(id_, "Unknown")

            if conf < 70:
                now = nigeria_time()
                prev = last_logged.get(name)
                if not prev or (now - prev).total_seconds() > 3600:
                    mark_attendance(name, now.isoformat(timespec='seconds'))
                    last_logged[name] = now

            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            cv2.putText(frame, name, (x, y-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

        cv2.imshow("LBPH Attendance", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
