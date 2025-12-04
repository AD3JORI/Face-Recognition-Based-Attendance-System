import cv2
import os
import argparse

def capture(name, photos=10):
    folder = f"dataset/{name}"
    os.makedirs(folder, exist_ok=True)
    cap = cv2.VideoCapture(0)
    count = 0
    print("Press SPACE to capture. Press q to quit.")
    while count < photos:
        ret, frame = cap.read()
        if not ret:
            break
        cv2.imshow("Enroll", frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord(' '):
            cv2.imwrite(f"{folder}/{name}_{count}.jpg", frame)
            print("Captured", count+1)
            count += 1
        elif key == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--name", help="Name of the person to enroll")
    p.add_argument("--photos", type=int, default=10, help="Number of photos to capture")
    args = p.parse_args()
    if not args.name:
            args.name = input("Enter the name of the person to enroll: ").strip()
    if not args.name:
            print("Name cannot be empty. Exiting...")
            return
    capture(args.name, args.photos)

if __name__ == "__main__":
    main()

