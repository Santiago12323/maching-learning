from ultralytics import YOLO

def iniciar_entrenamiento():
    model = YOLO('yolov8n.pt')

    model.train(
        data='data.yaml',
        epochs=100,
        imgsz=640,
        batch=16,
        patience=20,
        optimizer='auto',
        device='cpu',
        name='modelo_basura_v1'
    )

if __name__ == "__main__":
    iniciar_entrenamiento()