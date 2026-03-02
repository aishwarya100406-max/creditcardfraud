import kagglehub
import shutil
import os

# Download latest version
print("Downloading dataset from Kaggle...")
path = kagglehub.dataset_download("mlg-ulb/creditcardfraud")

print(f"Path to dataset files: {path}")

# Create data directory if it doesn't exist
os.makedirs('data', exist_ok=True)

# Find and copy the creditcard.csv file
for root, dirs, files in os.walk(path):
    for file in files:
        if file == 'creditcard.csv':
            source = os.path.join(root, file)
            destination = 'data/creditcard.csv'
            shutil.copy2(source, destination)
            print(f"✓ Dataset copied to {destination}")
            break

print("Download complete!")
