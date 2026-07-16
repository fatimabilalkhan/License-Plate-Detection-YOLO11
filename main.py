from ultralytics import YOLO

if __name__ == "__main__":
    model = YOLO (r"C:\Users\dell\Desktop\Test\runs\detect\license_plate-11\weights\best.pt")

    results = model.predict(source = r"C:\Users\dell\Desktop\Test\Recording 2026-07-15 155122.mp4", save = True, show = True)