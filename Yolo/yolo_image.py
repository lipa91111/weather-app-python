from ultralytics import YOLO 
     
model = YOLO("yolo11n.pt") 
      
results = model("bicycle.jpg") 
     
results[0].show() 
     
results[0].save(filename="result.jpg") 