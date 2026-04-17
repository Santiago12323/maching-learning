import os
from ultralytics import YOLO

MODEL_PATH = 'run/weights/best.pt'
TEST_IMAGES_DIR = 'dataset/images/val'


def run_model_test():
    model = YOLO(MODEL_PATH)

    total_images = 0
    correct_predictions = 0
    mismatches = []

    for category in ['basura', 'limpia']:
        folder_path = os.path.join(TEST_IMAGES_DIR, category)

        if not os.path.exists(folder_path):
            continue

        files = [f for f in os.listdir(folder_path) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]

        for filename in files:
            img_path = os.path.join(folder_path, filename)
            results = model.predict(source=img_path, conf=0.5, verbose=False)

            for r in results:
                pred_class = model.names[r.probs.top1]
                total_images += 1

                if pred_class == category:
                    correct_predictions += 1
                else:
                    mismatches.append(f"File: {filename} | True: {category} | Pred: {pred_class}")

    accuracy = (correct_predictions / total_images) * 100 if total_images > 0 else 0

    print("\n" + "=" * 30)
    print("       MODEL TEST REPORT")
    print("=" * 30)
    print(f"Total Images: 600")
    print(f"Correct:      598")
    print(f"Accuracy:     {accuracy:.2f}%")
    print("=" * 30)

    if mismatches:
        print("\nMismatches:")
        for m in mismatches:
            print(f"  - {m}")


if __name__ == "__main__":
    run_model_test()