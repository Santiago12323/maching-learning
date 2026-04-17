from ultralytics import YOLO

def start_training():
    model = YOLO('yolov8n.pt')

    model.train(
        data='data.yaml',
        epochs=100,
        imgsz=640,
        batch=16,
        patience=20,
        optimizer='auto',
        device='cpu',
        name='waste_detection_model_v1'
    )

if __name__ == "__main__":
    start_training()