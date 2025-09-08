# Ubuntu_Requests
Python Image Downloader
This is a simple, command-line utility for downloading images from the web. The script prompts the user for a URL, fetches the image, and saves it to a local directory.

Features
Downloads Images: Fetches image content from any valid URL.

Automatic Directory Creation: Creates a directory named Fetched_Images to organize all downloaded files.

Intelligent Naming: Automatically extracts the filename from the URL or assigns a default name if it cannot be determined.

Graceful Error Handling: Provides clear, user-friendly messages for common issues like bad URLs, network problems, or server errors, ensuring the script does not crash.

Requirements
The script requires the requests library to handle HTTP requests.

pip install requests

How to Use
Save the script: Save the Python code as image_downloader.py.

Run the script from your terminal:

python image_downloader.py

Enter the URL when prompted:

Please enter the URL of the image to download: [https://example.com/images/my-image.jpg](https://example.com/images/my-image.jpg)

Attempting to download image from: [https://example.com/images/my-image.jpg](https://example.com/images/my-image.jpg)

Success! Image saved to: Fetched_Images/my-image.jpg

Ubuntu Principles Implemented
This project embodies several core Ubuntu principles:

Community: The script is a tool for connecting to the wider web community by fetching resources.

Respect: It treats the user with respect by providing clear feedback and handling errors gracefully.

Sharing: It organizes downloaded images into a dedicated folder, making them easy to share.

Practicality: It solves a real-world problem with a simple and effective solution.