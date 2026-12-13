from picamera2 import Picamera2
from ultralytics import YOLO
import cv2
import time
     
model = YOLO("yolo11n.pt")
     
camera = Picamera2()
     
config = camera.create_preview_configuration(
    main={
        "size": (640, 480),
        "format": "RGB888"
    }
)
     
camera.configure(config)
camera.start()
time.sleep(2)
    
while True:
    
     frame = camera.capture_array()
  
     results = model(
         frame,
         conf=0.5,
          verbose=False
    )

     annotated_frame = results[0].plot()

     person_count = sum(
         1
         for box in results[0].boxes
         if model.names[int(box.cls[0])] == "person"
     )

     chair_detected = any(
         model.names[int(box.cls[0])] == "chair"
         for box in results[0].boxes
     )

     if person_count == 1:
         count_text = "Wykryto: 1 osoba"
     elif 2 <= person_count <= 4:
         count_text = f"Wykryto: {person_count} osoby"
     else:
         count_text = f"Wykryto: {person_count} osob"

     print(count_text)
     cv2.putText(
         annotated_frame,
         count_text,
         (20, 40),
         cv2.FONT_HERSHEY_SIMPLEX,
         1,
         (0, 255, 0),
         2
     )

     if chair_detected:
         cv2.putText(
             annotated_frame,
             "Object detected",
             (20, 80),
             cv2.FONT_HERSHEY_SIMPLEX,
             1,
             (0, 0, 255),
             2
         )
     
     cv2.imshow(
        "YOLO - Raspberry Pi",
        annotated_frame
    )
     
     if cv2.waitKey(1) & 0xFF == ord("q"):
        break
   
camera.stop()
cv2.destroyAllWindows()
