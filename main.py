import cv2
from detector import Detector
from notifier import Notifier

# CONFIGURATION
# REPLACE WITH YOUR PHONE NUMBER (including country code, e.g., "+919876543210")
# IMPORTANT: The number must include the country code!
PHONE_NUMBER = "+91 7899318106" 

def main():
    # Initialize Detector
    detector = Detector()
    
    # Initialize Notifier
    notifier = Notifier(phone_number=PHONE_NUMBER)
    
    # Initialize Browser (blocking until QR code is scanned)
    notifier.initialize_browser()
    
    if not notifier.initialized:
        print("Failed to initialize WhatsApp. Exiting...")
        return
    
    # Initialize Camera
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        notifier.cleanup()
        return

    print("Safety Vision System Started...")
    print("Press 'q' to quit.")

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Error: Failed to capture frame.")
                break

            # Detect objects
            detections = detector.detect(frame)

            # Process detections
            for det in detections:
                class_name = det['class_name']
                conf = det['confidence']
                bbox = det['bbox']
                
                # Draw bounding box
                x1, y1, x2, y2 = bbox
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 2)
                cv2.putText(frame, f"{class_name} {conf:.2f}", (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
                
                # Send Alert
                notifier.send_alert(class_name)

            # Display frame
            cv2.imshow("Safety Vision - CCTV", frame)

            # Quit on 'q'
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
    
    finally:
        cap.release()
        cv2.destroyAllWindows()
        notifier.cleanup()
        print("Application closed.")

if __name__ == "__main__":
    main()
