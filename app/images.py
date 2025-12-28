from dotenv import load_dotenv
from imagekitio import ImageKit
import os

load_dotenv()

# Initialize with just the private key
imagekit = ImageKit(
    private_key=os.getenv("IMAGEKIT_PRIVATE_KEY")
)

# Store the URL endpoint separately
URL_ENDPOINT = os.getenv("IMAGEKIT_URL")
