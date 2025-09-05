import os
import requests
from urllib.parse import urlparse

def print_intro():
    print("Ubuntu Image Fetcher Initialized")
    print("Ready to retrieve an image from the internet.\n")

def get_image_url():
    return input("Please provide the direct link to the image: ").strip()

def create_directory(path):
    os.makedirs(path, exist_ok=True)
    return path

def extract_filename(url):
    parsed = urlparse(url)
    filename = os.path.basename(parsed.path)

    # If URL path ends with slash or no filename, generate name
    if not filename or '.' not in filename:
        filename = parsed.path.strip('/').split('/')[-1]  # last segment
        if not filename:
            filename = "downloaded_image"
    return filename

def fetch_image(url):
    try:
        print("\nDownload started...")
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print("Warning: The URL does not lead to an image resource.")
            return None
        return response.content

    except requests.exceptions.RequestException:
        print("Error: Unable to establish a connection to the server.")
        return None

def save_image(data, directory, filename):
    print(f"File named: {filename}")
    print(f"Saving to folder: {directory}\n")
    filepath = os.path.join(directory, filename)
    with open(filepath, 'wb') as f:
        f.write(data)
    print("Download complete.")
    print(f"Image successfully stored at: {filepath}\n")
    print("Thank you for contributing to the global image collection.")

def main():
    print_intro()
    url = get_image_url()
    if not url:
        print("No URL entered. Exiting.")
        return

    data = fetch_image(url)
    if data is None:
        return

    folder = create_directory("Fetched_Images")
    filename = extract_filename(url)
    save_image(data, folder, filename)

if __name__ == "__main__":
    main()
