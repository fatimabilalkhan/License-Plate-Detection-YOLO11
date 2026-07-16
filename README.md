# 🚗 License Plate Detection using YOLO11

A real-time License Plate Detection system built using **YOLO11**, **Python**, **OpenCV**, and the **Ultralytics** framework. The model is trained on a custom dataset to accurately detect vehicle license plates in images.

---

## 📌 Project Overview

This project demonstrates how state-of-the-art object detection can be applied to identify license plates from vehicle images. The system can be integrated into intelligent transportation systems, smart parking solutions, automated toll collection, and traffic monitoring applications.

---

## ✨ Features

- Real-time license plate detection
- Custom YOLO11 model training
- Image inference using OpenCV
- High detection accuracy
- Easy deployment and customization

---

## 🛠 Tech Stack

- Python
- YOLO11 (Ultralytics)
- OpenCV
- NumPy

---

## 📂 Project Structure

```
License-Plate-Detection-YOLO11/
│
├── dataset/
│   ├── images/
│   ├── labels/
│   └── dataset.yaml
│
├── license_plate.py
├── main.py
├── .gitignore
└── README.md
```

---

## 🚀 Model Training

```python
model = YOLO("yolo11n.pt")

model.train(
    data="dataset/dataset.yaml",
    epochs=20,
    imgsz=320,
    batch=4
)
```

---

## ▶️ Run Detection

```python
python main.py
```

---

## 📊 Model Performance

| Metric | Value |
|---------|--------|
| Precision | 0.916 |
| Recall | 0.947 |
| mAP@50 | 0.967 |
| mAP@50-95 | 0.573 |

---

## 💼 Internship Project

This project was developed during my internship at **Smart TechOne** as part of my work in Computer Vision and Deep Learning.

---

## 🔮 Future Improvements

- OCR integration using EasyOCR/Tesseract
- Real-time webcam detection
- Video processing
- Vehicle tracking
- ANPR (Automatic Number Plate Recognition)

---

## 👩‍💻 Author

**Fatima Bilal Khan**

BS Robotics Student

Computer Vision | AI | Robotics | Deep Learning

LinkedIn:
https://www.linkedin.com/in/fatima-bilal-00966a3a2/

---

⭐ If you found this project useful, consider giving it a star!
