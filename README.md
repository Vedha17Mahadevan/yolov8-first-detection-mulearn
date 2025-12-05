# YOLOv8 – First Object Detection Model

A simple YOLOv8 object detection script using a pre-trained model.  It includes detection results and requirements for quick setup.

---

## 📌 Project Overview

This repository contains my first **YOLOv8 object detection project**, created as part of the **µLearn AI Quickstart Task**.

The project:

- Loads a pre-trained **YOLOv8n** model from the `ultralytics` library  
- Runs detection on a sample image (`https://ultralytics.com/images/bus.jpg`)  
- Saves the output image with bounding boxes as **`results.jpg`**  
- (Optional) Supports **live webcam detection** using OpenCV

---

## 📁 Repository Contents

```text
your-repo-name/
│── detect.py          # Main YOLOv8 inference script
│── requirements.txt   # Python dependencies
│── results.jpg        # Output image with detected objects
│── README.md          # Project documentation (this file)
```

## 🛠 Requirements

- Python 3.8+
- `ultralytics`
- `opencv-python` (required only for webcam detection)

**Dependencies listed in `requirements.txt`:**
- `ultralytics`
- `opencv-python`
> If you are not using the webcam version, you may remove `opencv-python`.

---

## 🚀 Setup & Installation

### 1. Create and activate a virtual environment

```bash
python -m venv venv
```
- For Windows:
  ```bash
  venv\Scripts\activate
  ```
- For MAC:
  ```bash
  source venv/bin/activate
  ```

### 2. Create and activate a virtual environment

```bash
python -m pip install -r requirements.txt
```

### 3. Running YOLOv8 Detection

```bash
python detect.py
```
- This will: Load the YOLOv8n model -> Perform detection on the bus image -> Save output as results.jpg
- You will find results.jpg in the root of your repository.

### 🎥 Optional: Live Webcam Detection

If you want to use your laptop’s webcam:

1. Ensure `opencv-python` is installed  
2. Use the webcam detection script (e.g., `detect_webcam.py`)  
3. Run the script:

```bash
python detect_webcam.py
```

Press q to quit the webcam window.

## 🧠 YOLOv8 Used

This project uses **YOLOv8n (nano version)**, which is:

- Lightweight  
- Fast  
- Perfect for beginners and low-end hardware  

**Model Reference:**  
https://docs.ultralytics.com/

## ✔️ Final Output

- The detection result (`results.jpg`) includes bounding boxes for detected objects.  
- You can replace the sample image with any file path to test custom images.
