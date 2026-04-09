import cv2

def capture_image(filename="customer_image.jpg"):
    cap = cv2.VideoCapture(0)
    while True:
        ret, frame = cap.read()
        cv2.imshow("Press 's' to snap", frame)
        if cv2.waitKey(1) & 0xFF == ord('s'):  # Snap
            cv2.imwrite(filename, frame)
            break
    cap.release()
    cv2.destroyAllWindows()
    return filename