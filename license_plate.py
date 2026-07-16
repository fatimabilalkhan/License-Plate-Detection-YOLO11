from ultralytics import YOLO

if __name__ == "__main__":

    model = YOLO("yolo11n.pt")


    model.train(
        data=r"C:\Users\dell\Desktop\Test\dataset\dataset.yaml",
        epochs=20,
        imgsz=320,
        batch=4,
        device="cpu",
        name="license_plate"
    )
