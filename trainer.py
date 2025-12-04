import cv2
import os
import numpy as np

def train():
    recognizer = cv2.face.LBPHFaceRecognizer_create()
    faces = []
    labels = []
    names = {}
    current_label = 0

    for person in os.listdir("dataset"):
        person_path = os.path.join("dataset", person)
        if not os.path.isdir(person_path):
            continue
        names[current_label] = person
        for img_name in os.listdir(person_path):
            path = os.path.join(person_path, img_name)
            img = cv2.imread(path, 0)
            if img is None:
                continue
            faces.append(img)
            labels.append(current_label)
        current_label += 1

    recognizer.train(faces, np.array(labels))
    recognizer.write("trainer.yml")
    with open("labels.txt","w") as f:
        for k,v in names.items():
            f.write(f"{k},{v}\n")
    print("Training complete.")

if __name__ == "__main__":
    train()
