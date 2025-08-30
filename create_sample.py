import pandas as pd
import os
import shutil

# --- CONFIG ---
CSV_PATH = r"D:\VISUAL_PRODUCT_MATCHER\fashion_images\styles.csv"  # updated CSV name
IMG_DIR = r"D:\VISUAL_PRODUCT_MATCHER\fashion_images\images"      # folder with all images
SAMPLE_DIR = r"D:\VISUAL_PRODUCT_MATCHER\sample_dataset"
SAMPLE_IMG_DIR = os.path.join(SAMPLE_DIR, "images")
NUM_SAMPLES = 60  # number of images to sample

# --- CREATE FOLDERS ---
os.makedirs(SAMPLE_IMG_DIR, exist_ok=True)

# --- LOAD CSV ---
df = pd.read_csv(CSV_PATH, on_bad_lines='skip')

# --- SELECT RANDOM 60 ROWS ---
df_sample = df.sample(n=NUM_SAMPLES, random_state=42)

# --- COPY IMAGES ---
for idx, row in df_sample.iterrows():
    img_name = f"{row['id']}.jpg"  # assuming image filenames match the 'id' column
    src_path = os.path.join(IMG_DIR, img_name)
    dst_path = os.path.join(SAMPLE_IMG_DIR, img_name)

    if os.path.exists(src_path):
        shutil.copy(src_path, dst_path)
    else:
        print(f"⚠ WARNING: Image not found -> {img_name}")

# --- SAVE METADATA ---
df_sample.to_csv(os.path.join(SAMPLE_DIR, "metadata.csv"), index=False)

print(f"✅ Sample dataset created with {NUM_SAMPLES} images in '{SAMPLE_DIR}'")
