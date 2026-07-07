from dotenv import load_dotenv
import os

# Load variables from .env
load_dotenv()

# LinkedIn Credentials
LINKEDIN_EMAIL = os.getenv("LINKEDIN_EMAIL")
LINKEDIN_PASSWORD = os.getenv("LINKEDIN_PASSWORD")