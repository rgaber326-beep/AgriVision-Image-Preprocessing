
from pathlib import Path
import pandas as pd
from PIL import Image
from collections import Counter

# مسارات المشروع
PROJECT_ROOT = Path(r"D:\AgriVision")
OUTPUT_ROOT = PROJECT_ROOT / "Processed_Dataset"
INFO_ROOT = PROJECT_ROOT / "Dataset_Info"

csv_files = ["train.csv", "val.csv", "test.csv"]

total_expected = 0
total_found = 0
missing_images = 0
invalid_images = 0

image_sizes = Counter()
color_modes = Counter()
errors = []

for file_name in csv_files:

    df = pd.read_csv(INFO_ROOT / file_name)
    split_name = Path(file_name).stem

    print(f"\nChecking {split_name}...")

    for _, row in df.iterrows():

        image_path = OUTPUT_ROOT / split_name / row["path"]
        total_expected += 1

        if not image_path.exists():
            missing_images += 1
            errors.append(f"Missing: {image_path}")
            continue

        total_found += 1

        try:
            with Image.open(image_path) as img:
                img.verify()

            # نفتح الصورة مرة ثانية لفحص المقاس والألوان
            with Image.open(image_path) as img:
                image_sizes[img.size] += 1
                color_modes[img.mode] += 1

                if img.size != (256, 256):
                    errors.append(f"Wrong size: {image_path}")

                if img.mode != "RGB":
                    errors.append(f"Wrong color mode: {image_path}")

        except Exception as e:
            invalid_images += 1
            errors.append(f"Invalid: {image_path} - {e}")

    print(f"Finished checking {split_name}")

print("\n========== PROCESSED DATASET REPORT ==========")
print("Expected images:", total_expected)
print("Found images:", total_found)
print("Missing images:", missing_images)
print("Invalid images:", invalid_images)
print("Image sizes:", image_sizes)
print("Color modes:", color_modes)
print("Total errors:", len(errors))

# حفظ التقرير
report_path = PROJECT_ROOT / "Results" / "processed_dataset_report.txt"

with open(report_path, "w", encoding="utf-8") as report:
    report.write("PROCESSED DATASET REPORT\n")
    report.write(f"Expected images: {total_expected}\n")
    report.write(f"Found images: {total_found}\n")
    report.write(f"Missing images: {missing_images}\n")
    report.write(f"Invalid images: {invalid_images}\n")
    report.write(f"Image sizes: {image_sizes}\n")
    report.write(f"Color modes: {color_modes}\n")
    report.write(f"Total errors: {len(errors)}\n")

    for error in errors:
        report.write(error + "\n")

print("\nReport saved at:", report_path)
