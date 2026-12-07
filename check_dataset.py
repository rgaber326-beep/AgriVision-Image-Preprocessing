
from pathlib import Path
import csv
import json
from PIL import Image
from collections import Counter

# 1. تحديد أماكن الملفات
DATA_ROOT = Path(r"D:\AgriVision\Original_Dataset\archive\PlantVillage")
INFO_DIR = Path(r"D:\AgriVision\Dataset_Info")
RESULTS_DIR = Path(r"D:\AgriVision\Results")

# 2. إنشاء فولدر النتائج لو مش موجود
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

# 3. قراءة أسماء الفئات
with open(INFO_DIR / "class_mapping.json", "r", encoding="utf-8") as file:
    class_mapping = json.load(file)

print("Number of classes:", len(class_mapping))

# 4. فحص تقسيمات الداتا
split_files = ["train.csv", "val.csv", "test.csv"]

total_images = 0
missing_images = []
invalid_images = []
image_modes = Counter()
image_sizes = Counter()
all_paths = set()
duplicate_paths = []

for split_file in split_files:

    csv_path = INFO_DIR / split_file
    split_count = 0

    with open(csv_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            relative_path = row["path"]
            image_path = DATA_ROOT / relative_path

            split_count += 1
            total_images += 1

            if relative_path in all_paths:
                duplicate_paths.append(relative_path)
            all_paths.add(relative_path)

            if not image_path.is_file():
                missing_images.append(relative_path)
                continue

            try:
                with Image.open(image_path) as img:
                    image_sizes[img.size] += 1
                    image_modes[img.mode] += 1
                    img.verify()

            except Exception:
                invalid_images.append(relative_path)

    print(split_file, ":", split_count, "images")

# 5. عرض النتائج
print("\n========== DATASET REPORT ==========")

print("Total images in CSV files:", total_images)
print("Missing images:", len(missing_images))
print("Invalid images:", len(invalid_images))
print("Duplicate paths between splits:", len(duplicate_paths))

print("\nImage sizes:")
print(image_sizes)

print("\nImage color modes:")
print(image_modes)

# 6. حفظ تقرير الفحص
report_path = RESULTS_DIR / "dataset_check_report.txt"

with open(report_path, "w", encoding="utf-8") as file:
    file.write(f"Classes: {len(class_mapping)}\n")
    file.write(f"Total images: {total_images}\n")
    file.write(f"Missing images: {len(missing_images)}\n")
    file.write(f"Invalid images: {len(invalid_images)}\n")
    file.write(f"Duplicate paths: {len(duplicate_paths)}\n")
    file.write(f"Image sizes: {image_sizes}\n")
    file.write(f"Image modes: {image_modes}\n")

print("\nReport saved successfully!")
