
from pathlib import Path
import pandas as pd
from PIL import Image

# مسارات المشروع
PROJECT_ROOT = Path(r"D:\AgriVision")
DATA_ROOT = PROJECT_ROOT / "Original_Dataset" / "archive" / "PlantVillage"
INFO_ROOT = PROJECT_ROOT / "Dataset_Info"
OUTPUT_ROOT = PROJECT_ROOT / "Processed_Dataset"

# تقسيمات الداتا
csv_files = ["train.csv", "val.csv", "test.csv"]

total_processed = 0
errors = []

for file_name in csv_files:

    # قراءة ملف التقسيم
    df = pd.read_csv(INFO_ROOT / file_name)

    # اسم التقسيم: train أو val أو test
    split_name = Path(file_name).stem

    print(f"\nStarting {split_name}...")

    for index, row in df.iterrows():

        try:
            # مسار الصورة الأصلية
            source_path = DATA_ROOT / row["path"]

            # مسار حفظ الصورة المعالجة
            output_path = OUTPUT_ROOT / split_name / row["path"]

            # إنشاء الفولدر إذا لم يكن موجودًا
            output_path.parent.mkdir(parents=True, exist_ok=True)

            # فتح الصورة وتحويلها إلى RGB
            with Image.open(source_path) as img:
                img = img.convert("RGB")

                # التأكد من المقاس
                if img.size != (256, 256):
                    img = img.resize((256, 256))

                # حفظ الصورة
                img.save(output_path)

            total_processed += 1

            # عرض التقدم كل 1000 صورة
            if total_processed % 1000 == 0:
                print(f"Processed: {total_processed}")

        except Exception as e:
            errors.append((str(row["path"]), str(e)))

    print(f"Finished {split_name}: {len(df)} images")

# التقرير النهائي
print("\n========== PREPROCESSING REPORT ==========")
print("Total processed:", total_processed)
print("Total errors:", len(errors))

if errors:
    print("\nFirst errors:")
    for path, error in errors[:10]:
        print(path, ":", error)

# حفظ تقرير المعالجة
report_path = PROJECT_ROOT / "Results" / "preprocessing_report.txt"

with open(report_path, "w", encoding="utf-8") as report:
    report.write("PREPROCESSING REPORT\n")
    report.write(f"Total processed: {total_processed}\n")
    report.write(f"Total errors: {len(errors)}\n")

    for path, error in errors:
        report.write(f"{path} : {error}\n")

print("\nReport saved at:", report_path)
