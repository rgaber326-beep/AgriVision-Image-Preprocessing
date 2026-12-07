# AgriVision – Image Preprocessing

## Project Overview
AgriVision is an AI-powered plant disease detection project. This repository contains the image preprocessing component of the project.

## My Contribution
I was responsible for preparing and validating the image dataset before the Data Augmentation stage.

## Dataset Information
- Total images: 20,624
- Number of classes: 15
- Training images: 14,436
- Validation images: 3,094
- Testing images: 3,094

## Preprocessing Steps
- Loaded images using Python and Pillow.
- Converted all images to RGB format.
- Ensured that all images have a size of 256 × 256 pixels.
- Preserved the original dataset split: Train, Validation, and Test.
- Saved the processed images in a separate directory without modifying the original images.

## Validation Results
The processed dataset was checked successfully:

- Expected images: 20,624
- Found images: 20,624
- Missing images: 0
- Invalid images: 0
- RGB images: 20,624
- Image size: 256 × 256
- Total errors: 0

## Repository Contents
- `preprocessing.py` – Image preprocessing script.
- `check_dataset.py` – Original dataset validation script.
- `check_processed_dataset.py` – Processed dataset validation script.
- `dataset_check_report.txt` – Original dataset inspection report.
- `preprocessing_report.txt` – Preprocessing execution report.
- `processed_dataset_report.txt` – Final validation report.

## Tools and Libraries
- Python
- Pillow (PIL)
- Pandas

## Dataset Availability
The processed image dataset is shared separately through Google Drive because of its large size.

## Notes
Data Augmentation, normalization, and model training are not included in this preprocessing component.
