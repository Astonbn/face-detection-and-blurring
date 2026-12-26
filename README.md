
# Face Detection and Blurring

A real-time face detection and blurring application built using Python, OpenCV and MediaPipe.

The application accesses a webcam, detects human faces, applies Gaussian Blur to detected faces and displays bounding boxes around them.

## Features

- Real-time face detection.
- Webcam integration.
- Face detection using MediaPipe.
- Automatic face blurring.
- Green bounding boxes around detected faces.
- Real-time face counting.
- Privacy protection through facial anonymisation.

## Technologies Used

- Python 3.12
- OpenCV
- MediaPipe
- NumPy

## Project Structure

```text
face-detection-and-blurring/
│
├── face_detection.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Astonbn/face-detection-and-blurring.git
```

2. Navigate into the project:

```bash
cd face-detection-and-blurring
```

3. Create a virtual environment:

```bash
py -3.12 -m venv venv
```

4. Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

5. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the Application

```bash
python face_detection.py
```

Your webcam will open and start detecting and blurring faces.

Press Q to exit the application.

## How It Works

1. OpenCV captures video from the webcam.
2. The video frame is converted from BGR to RGB.
3. MediaPipe detects faces in the frame.
4. Bounding box coordinates identify each face.
5. Gaussian Blur is applied to detected face regions.
6. OpenCV displays the processed video.

## Learning Objectives

This project demonstrates practical applications of computer vision, image processing, real-time video analysis and facial privacy protection.

## Author

**Astone Banda**

GitHub: [@Astonbn](https://github.com/Astonbn)