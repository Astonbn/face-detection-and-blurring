
import cv2
import mediapipe as mp

# Initialise MediaPipe face detection
mp_face_detection = mp.solutions.face_detection

face_detection = mp_face_detection.FaceDetection(
    model_selection=0,
    min_detection_confidence=0.5
)

# Start webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not access webcam.")
    exit()

print("Face detection started!")
print("Press Q to quit.")

while True:
    success, frame = cap.read()

    if not success:
        print("Could not read webcam frame.")
        break

    # Convert BGR to RGB for MediaPipe
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Detect faces
    results = face_detection.process(rgb_frame)

    face_count = 0

    if results.detections:
        for detection in results.detections:

            # Get face bounding box
            bbox = detection.location_data.relative_bounding_box

            height, width, _ = frame.shape

            x = max(0, int(bbox.xmin * width))
            y = max(0, int(bbox.ymin * height))

            w = int(bbox.width * width)
            h = int(bbox.height * height)

            # Keep coordinates within image boundaries
            x2 = min(width, x + w)
            y2 = min(height, y + h)

            if x2 <= x or y2 <= y:
                continue

            # Extract face region
            face = frame[y:y2, x:x2]

            # Apply Gaussian Blur
            blurred_face = cv2.GaussianBlur(
                face,
                (99, 99),
                30
            )

            # Replace original face with blurred face
            frame[y:y2, x:x2] = blurred_face

            face_count += 1

            # Draw rectangle
            cv2.rectangle(
                frame,
                (x, y),
                (x2, y2),
                (0, 255, 0),
                2
            )

    # Display number of detected faces
    cv2.putText(
        frame,
        f"Faces detected: {face_count}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    # Display output
    cv2.imshow("Face Detection and Blurring", frame)

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
face_detection.close()
cv2.destroyAllWindows()
