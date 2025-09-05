#!/usr/bin/env python3
"""
Image Fetcher - A utility to download images from URLs
Part of Ubuntu_Requests repository
"""

import os
import requests
from urllib.parse import urlparse, unquote
from pathlib import Path
import mimetypes
from datetime import datetime

def create_directory(directory_name):
    """Create directory if it doesn't exist"""
    try:
        os.makedirs(directory_name, exist_ok=True)
        print(f"✓ Directory '{directory_name}' is ready")
        return True
    except OSError as e:
        print(f"✗ Error creating directory: {e}")
        return False

def extract_filename_from_url(url):
    """Extract filename from URL or generate one if not available"""
    parsed_url = urlparse(url)
    
    # Get the path component and unquote it (handle URL encoding)
    path = unquote(parsed_url.path)
    
    # Extract filename from path
    filename = os.path.basename(path)
    
    # If no filename or filename doesn't have an extension, generate one
    if not filename or '.' not in filename:
        # Try to get content type from URL or generate default name
        content_type, _ = mimetypes.guess_type(url)
        if content_type and content_type.startswith('image/'):
            extension = content_type.split('/')[1]
            filename = f"image_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{extension}"
        else:
            filename = f"image_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
    
    return filename

def download_image(url, save_directory):
    """Download image from URL and save to specified directory"""
    try:
        print(f"🔄 Connecting to: {url}")
        
        # Set headers to mimic a real browser
        headers = {
            'User-Agent': 'Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:109.0) Gecko/20100101 Firefox/119.0'
        }
        
        # Make the request with timeout and headers
        response = requests.get(url, headers=headers, timeout=30)
        
        # Check for HTTP errors
        response.raise_for_status()
        
        # Check if content is actually an image
        content_type = response.headers.get('content-type', '')
        if not content_type.startswith('image/'):
            print("⚠️  Warning: The URL doesn't seem to point to an image file")
            # Continue anyway, as some image URLs might not have proper content-type
        
        # Extract or generate filename
        filename = extract_filename_from_url(url)
        filepath = os.path.join(save_directory, filename)
        
        # Ensure we don't overwrite existing files
        counter = 1
        base_name, extension = os.path.splitext(filename)
        while os.path.exists(filepath):
            filename = f"{base_name}_{counter}{extension}"
            filepath = os.path.join(save_directory, filename)
            counter += 1
        
        # Save the image in binary mode
        with open(filepath, 'wb') as file:
            file.write(response.content)
        
        file_size = len(response.content) / 1024  # Convert to KB
        print(f"✅ Successfully downloaded: {filename}")
        print(f"📁 Saved to: {filepath}")
        print(f"📊 File size: {file_size:.2f} KB")
        
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Error downloading image: {e}")
        return False
    except IOError as e:
        print(f"❌ Error saving file: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def main():
    """Main function to run the image downloader"""
    print("=" * 50)
    print("🌐 Image Fetcher - Cedric Abbey Python PLP - Tool")
    print("=" * 50)
    print("This tool helps you download images from the web")
    print("and organizes them for easy sharing and access.")
    print("=" * 50)
    
    # Define directory name
    directory_name = "Fetched_Images"
    
    # Create directory
    if not create_directory(directory_name):
        return
    
    # Get URL from user
    try:
        url = input("🔗 Please enter the image URL: ").strip()
        
        if not url:
            print("❌ No URL provided. Exiting.")
            return
        
        # Validate URL format (basic check)
        if not url.startswith(('http://', 'https://')):
            print("❌ Invalid URL format. Please include http:// or https://")
            return
        
        # Download the image
        success = download_image(url, directory_name)
        
        if success:
            print("\n🎉 Download completed successfully!")
            print("🤝 Thank you for using Ubuntu Community tools!")
        else:
            print("\n😞 Download failed. Please check the URL and try again.")
            
    except KeyboardInterrupt:
        print("\n\n⏹️  Operation cancelled by user.")
    except Exception as e:
        print(f"\n❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    # Initialize mimetypes
    mimetypes.init()
    
    # Run the main function
    main()