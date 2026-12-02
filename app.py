
from google.cloud import storage
import os

BUCKET_NAME = os.getenv("GCS_BUCKET_NAME")

def upload_file(file_path):
    client = storage.Client()
    bucket = client.bucket(BUCKET_NAME)
    blob = bucket.blob(os.path.basename(file_path))

    blob.upload_from_filename(file_path)
    print("File uploaded successfully!")

def list_files():
    client = storage.Client()
    bucket = client.bucket(BUCKET_NAME)

    print("Files in Cloud Storage:")
    for blob in bucket.list_blobs():
        print(blob.name)

def download_file(file_name):
    client = storage.Client()
    bucket = client.bucket(BUCKET_NAME)
    blob = bucket.blob(file_name)

    blob.download_to_filename("downloaded_" + file_name)
    print("File downloaded successfully!")

if __name__ == "__main__":
    if not BUCKET_NAME:
        print("Please set GCS_BUCKET_NAME environment variable.")
    else:
        print("GCP Cloud File Storage")
        print("1. Upload File")
        print("2. List Files")
        print("3. Download File")

        choice = input("Enter your choice: ")

        if choice == "1":
            path = input("Enter file path: ")
            upload_file(path)
        elif choice == "2":
            list_files()
        elif choice == "3":
            name = input("Enter file name: ")
            download_file(name)
        else:
            print("Invalid choice")
