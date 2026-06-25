import cv2

# Read input video
cap = cv2.VideoCapture("football.mp4")

# Get video properties
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = int(cap.get(cv2.CAP_PROP_FPS))

# Create output video
fourcc = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter('output_video.avi', fourcc, fps, (width, height))

while cap.isOpened():
    ret, frame = cap.read()

    if not ret:
        break

    # Add text
    cv2.putText(
        frame,
        "OpenCV Assignment",
        (50, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    # Add rectangle
    cv2.rectangle(
        frame,
        (100, 100),
        (300, 250),
        (255, 0, 0),
        3
    )

    # Save frame to output video
    out.write(frame)

    # Display video
    cv2.imshow("Modified Video", frame)

    if cv2.waitKey(25) & 0xFF == ord('q'):
        break

cap.release()
out.release()
cv2.destroyAllWindows()

print("Video saved as output_video.avi")