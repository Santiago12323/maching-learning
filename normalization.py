import os
import pandas as pd


def generate_dataset_metadata(root_path, output_file="dataset_metadata.csv"):
    data = []

    mapping = {
        "limpia": 0,
        "basura": 1
    }

    subsets = ['train', 'val']

    for stage in subsets:
        img_dir = os.path.join(root_path, 'images', stage)

        if not os.path.exists(img_dir):
            continue

        for file in os.listdir(img_dir):
            if file.lower().endswith(('.png', '.jpg', '.jpeg')):
                tag = "basura" if "basura" in file.lower() else "limpia"

                data.append({
                    "filename": file,
                    "path": os.path.join("images", stage, file),
                    "subset": stage,
                    "label_str": tag,
                    "label_int": mapping.get(tag)
                })

    dataset_df = pd.DataFrame(data)
    dataset_df.to_csv(output_file, index=False)


if __name__ == "__main__":
    generate_dataset_metadata("dataset")