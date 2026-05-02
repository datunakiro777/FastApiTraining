from dotenv import load_dotenv
from imagekitio import ImageKit
import os

load_dotenv()

# Fetch your environment variables
private_key = os.getenv("IMAGEKIT_PRIVATE_KEY")
url_endpoint = os.getenv("IMAGEKIT_URL")

# The public_key is no longer needed for the Python SDK, so we can skip loading it here.
# public_key = os.getenv("IMAGEKIT_PUBLIC_KEY") 

# Initialize ImageKit strictly with the private_key
imagekit = ImageKit(
    private_key=private_key
)