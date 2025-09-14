#!/usr/bin/env python3
"""
Image Downloader with Ubuntu Principles
A script that fetches images from URLs and saves them to a directory
with proper error handling and respect for community resources.
"""

import os
import requests
import hashlib
from urllib.parse import urlparse
from pathlib import Path
import mimetypes
import time

def create_directory(directory_name):
    """
    Create directory if it doesn't exist
    """
    try:
        os.makedirs(directory_name, exist_ok=True)
        print(f"Directory '{directory_name}' is ready.")
        return True
    except OSError as e:
        print(f"Error creating directory: {e}")
        return False

def is_valid_image_url(url):
    """
    Validate if the URL points to a likely image file
    """
    # Check if URL has a valid image extension
    image_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp']
    parsed_url = urlparse(url)
    path = parsed_url.path.lower()
    
    if any(path.endswith(ext) for ext in image_extensions):
        return True
    
    # If no extension, we'll check the content type later
    return True  # We'll verify content type during download

def get_filename_from_url(url, content_type=None):
    """
    Extract filename from URL or generate one based on content type
    """
    parsed_url = urlparse(url)
    path = parsed_url.path
    
    # Try to get filename from URL path
    if '/' in path:
        filename = path.split('/')[-1]
        if filename and '.' in filename:
            return filename
    
    # Generate a filename based on content type or default
    if content_type:
        extension = mimetypes.guess_extension(content_type)
        if extension:
            return f"image{extension}"
    
    # Fallback to hashed filename with jpg extension
    return f"image_{hashlib.md5(url.encode()).hexdigest()[:8]}.jpg"

def calculate_file_hash(content):
    """
    Calculate MD5 hash of file content for duplicate detection
    """
    return hashlib.md5(content).hexdigest()

def is_duplicate_image(directory, content):
    """
    Check if image with same content already exists in directory
    """
    content_hash = calculate_file_hash(content)
    
    for file in os.listdir(directory):
        file_path = os.path.join(directory, file)
        if os.path.isfile(file_path):
            with open(file_path, 'rb') as f:
                existing_hash = calculate_file_hash(f.read())
                if existing_hash == content_hash:
                    return True, file
    
    return False, None

def download_image(url, directory="Fetched_Images"):
    """
    Download an image from a URL and save it to the specified directory
    """
    # Validate URL
    if not url.startswith(('http://', 'https://')):
        print("Error: URL must start with http:// or https://")
        return False
    
    # Check if URL might point to an image
    if not is_valid_image_url(url):
        print("Warning: URL doesn't appear to point to an image file")
        # We'll continue anyway and check content type later
    
    # Create directory if it doesn't exist
    if not create_directory(directory):
        return False
    
    headers = {
        'User-Agent': 'UbuntuImageDownloader/1.0 (Community Image Fetcher)'
    }
    
    try:
        print(f"Fetching image from: {url}")
        
        # Make request with timeout and headers
        response = requests.get(url, headers=headers, timeout=10, stream=True)
        
        # Check for HTTP errors
        response.raise_for_status()
        
        # Check content type to ensure it's an image
        content_type = response.headers.get('content-type', '').lower()
        if not content_type.startswith('image/'):
            print(f"Error: URL does not point to an image (Content-Type: {content_type})")
            return False
        
        # Get image content
        image_content = response.content
        
        # Check for duplicates
        is_duplicate, existing_file = is_duplicate_image(directory, image_content)
        if is_duplicate:
            print(f"Image already exists as: {existing_file} (duplicate content)")
            return True
        
        # Generate appropriate filename
        filename = get_filename_from_url(url, content_type)
        filepath = os.path.join(directory, filename)
        
        # Ensure filename is unique
        counter = 1
        base_name, extension = os.path.splitext(filename)
        while os.path.exists(filepath):
            filename = f"{base_name}_{counter}{extension}"
            filepath = os.path.join(directory, filename)
            counter += 1
        
        # Save the image
        with open(filepath, 'wb') as f:
            f.write(image_content)
        
        print(f"Image successfully saved as: {filename}")
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"Error downloading image: {e}")
        return False
    except IOError as e:
        print(f"Error saving image: {e}")
        return False

def download_multiple_images(urls, directory="Fetched_Images"):
    """
    Download multiple images from a list of URLs
    """
    success_count = 0
    total_count = len(urls)
    
    for i, url in enumerate(urls, 1):
        print(f"\nProcessing image {i} of {total_count}")
        if download_image(url.strip(), directory):
            success_count += 1
        # Be respectful to servers - add a small delay between requests
        time.sleep(1)
    
    print(f"\nDownload completed. {success_count} of {total_count} images downloaded successfully.")
    return success_count

def main():
    """
    Main function to run the image downloader
    """
    print("=" * 50)
    print("Ubuntu Image Downloader")
    print("Community • Respect • Sharing • Practicality")
    print("=" * 50)
    
    while True:
        print("\nOptions:")
        print("1. Download a single image")
        print("2. Download multiple images")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            url = input("Enter the image URL: ").strip()
            if url:
                download_image(url)
            else:
                print("No URL provided.")
        
        elif choice == '2':
            print("Enter image URLs (one per line). Enter a blank line to finish:")
            urls = []
            while True:
                url = input().strip()
                if not url:
                    break
                urls.append(url)
            
            if urls:
                download_multiple_images(urls)
            else:
                print("No URLs provided.")
        
        elif choice == '3':
            print("Thank you for using Ubuntu Image Downloader!")
            break
        
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
    https://i.pinimg.com/736x/df/ab/70/dfab70b0383914b20f04456a7513a007.jpg