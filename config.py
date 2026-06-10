from dotenv import load_dotenv
import os

load_dotenv()

OCEAN_KEY = os.getenv("OCEAN_API_KEY")
PROSPEO_KEY = os.getenv("PROSPEO_API_KEY")
EAZYREACH_KEY = os.getenv("EAZYREACH_API_KEY")
BREVO_KEY = os.getenv("BREVO_API_KEY")