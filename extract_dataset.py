import zipfile
import os

# Extract the archive
zip_path = "archive.zip"
extract_to = "data"

print("Extracting dataset...")
os.makedirs(extract_to, exist_ok=True)

with zipfile.ZipFile(zip_path, 'r') as zip_ref:
    zip_ref.extractall(extract_to)

print(f"✓ Dataset extracted to {extract_to}/ folder")

# List extracted files
files = os.listdir(extract_to)
print(f"\nExtracted files: {files}")
