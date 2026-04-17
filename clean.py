import json
import os

FOLDER = 'train'
JSON_PATH = os.path.join(FOLDER, '_annotations.coco.json')

def rename_dataset():
    if not os.path.exists(JSON_PATH):
        print(f"Error: JSON file not found at {JSON_PATH}")
        return

    with open(JSON_PATH, 'r') as f:
        data = json.load(f)

    annotated_image_ids = {ann['image_id'] for ann in data.get('annotations', [])}

    waste_count = 0
    clean_count = 0
    error_count = 0

    print("Starting renaming process...")

    for img in data['images']:
        img_id = img['id']
        original_name = img['file_name']
        old_path = os.path.join(FOLDER, original_name)

        if img_id in annotated_image_ids:
            prefix = "basura"
            waste_count += 1
        else:
            prefix = "limpia"
            clean_count += 1

        new_name = f"{prefix}_{original_name}"
        new_path = os.path.join(FOLDER, new_name)

        try:
            if os.path.exists(old_path):
                os.rename(old_path, new_path)
            else:
                print(f"⚠️ Image not found: {original_name}")
                error_count += 1
        except Exception as e:
            print(f"❌ Error renaming {original_name}: {e}")
            error_count += 1

    print("\n--- FINAL SUMMARY ---")
    print(f"✅ Images labeled as WASTE (basura): {waste_count}")
    print(f"✅ Images labeled as CLEAN (limpia): {clean_count}")
    if error_count > 0:
        print(f"⚠️ Errors or files not found: {error_count}")
    print("----------------------")

if __name__ == "__main__":
    rename_dataset()