import requests
import os
import sys

def download_image(url):
    """
    Downloads an image from a given URL and saves it to a local directory.
    
    This function handles network requests, directory creation, and file saving,
    with robust error handling to prevent the script from crashing.
    
    Args:
        url (str): The URL of the image to download.
    """
    
    # Define the directory where images will be saved.
    # The 'exist_ok=True' argument ensures no error is raised if the directory already exists.
    directory = "Fetched_Images"
    try:
        os.makedirs(directory, exist_ok=True)
    except OSError as e:
        print(f"Error creating directory {directory}: {e}")
        return

    try:
        # Use requests.get to fetch the image content. 'stream=True' is more memory-efficient
        # for potentially large files, as it downloads content in chunks.
        print(f"Attempting to download image from: {url}")
        response = requests.get(url, stream=True)
        
        # Raise an HTTPError for bad responses (4xx or 5xx status codes).
        response.raise_for_status()

        # Extract the filename from the URL.
        filename = os.path.basename(url)
        # Check if the URL ends in a common image extension; if not, generate a generic name.
        if not any(filename.lower().endswith(ext) for ext in ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg']):
            filename = 'downloaded_image.jpg'
            print("Could not determine filename from URL. Saving as 'downloaded_image.jpg'.")

        # Construct the full path to save the file.
        filepath = os.path.join(directory, filename)

        # Open the file in binary write mode ('wb').
        with open(filepath, 'wb') as file:
            # Write the content in chunks.
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    file.write(chunk)
        
        print(f"\nSuccess! Image saved to: {filepath}")

    except requests.exceptions.HTTPError as e:
        print(f"\nHTTP Error: {e}")
        print("The server responded with an error (e.g., 404 Not Found).")
    except requests.exceptions.RequestException as e:
        print(f"\nConnection Error: {e}")
        print("Could not connect to the URL. Please check your internet connection and the URL.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

# Main part of the script
if __name__ == "__main__":
    image_url = input("Please enter the URL of the image to download: ").strip()
    
    if image_url:
        download_image(image_url)
    else:
        print("No URL provided. Exiting.")
        sys.exit(1)