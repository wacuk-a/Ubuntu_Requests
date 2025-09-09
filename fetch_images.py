import requests
import os
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    """Extract filename from URL or generate one."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        filename = "downloaded_image.jpg"
    return filename

def is_duplicate(filepath, content):
    """Check if a file with the same content already exists."""
    if not os.path.exists(filepath):
        return False
    # Compare hash of existing file with new content
    with open(filepath, "rb") as f:
        existing_hash = hashlib.md5(f.read()).hexdigest()
    new_hash = hashlib.md5(content).hexdigest()
    return existing_hash == new_hash

def fetch_images(urls):
    print("Welcome to the Ubuntu Image Fetcher")
    print("A mindful tool for collecting images from the web\n")

    os.makedirs("Fetched_Images", exist_ok=True)

    for url in urls:
        url = url.strip()
        if not url:
            continue

        print(f"→ Fetching: {url}")
        try:
            response = requests.get(url, timeout=10, stream=True)
            response.raise_for_status()

            # Precaution 1: Check content type
            content_type = response.headers.get("Content-Type", "")
            if "image" not in content_type:
                print(f"✗ Skipped (not an image): {url}")
                continue

            # Precaution 2: Check content length (avoid very large files)
            content_length = response.headers.get("Content-Length")
            if content_length and int(content_length) > 10 * 1024 * 1024:  # 10 MB
                print(f"✗ Skipped (file too large): {url}")
                continue

            # Save image
            filename = get_filename_from_url(url)
            filepath = os.path.join("Fetched_Images", filename)
            content = response.content

            if is_duplicate(filepath, content):
                print(f"⟳ Skipped duplicate: {filename}")
                continue

            with open(filepath, "wb") as f:
                f.write(content)

            print(f"✓ Saved: {filepath}")

        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error: {e}")
        except Exception as e:
            print(f"✗ Unexpected error: {e}")

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    # Accept multiple URLs separated by spaces
    urls_input = input("Please enter one or more image URLs (separated by spaces):\n")
    urls = urls_input.split()
    fetch_images(urls)
