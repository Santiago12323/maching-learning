from ultralytics import YOLO
from google.colab.patches import cv2_imshow
import cv2

model = YOLO('best.pt')
image_path = 'basura7.jpg'

results = model.predict(source=image_path, conf=0.5)

for r in results:
    res_plotted = r.plot()
    cv2_imshow(res_plotted)

    class_name = model.names[r.probs.top1]
    confidence = r.probs.top1conf.item() * 100
    print(f"Prediction: {class_name.upper()} ({confidence:.2f}%)")