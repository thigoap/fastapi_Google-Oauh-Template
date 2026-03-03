import os
from dotenv import load_dotenv


load_dotenv()

CLIENT_ID = os.environ.get('CLIENT_ID', None)
CLIENT_SECRET = os.environ.get('CLIENT_SECRET', None)
GOOGLE_REDIRECT_URI_ENDPOINT = os.environ.get('GOOGLE_REDIRECT_URI_ENDPOINT', None)

SESSION_SECRET_KEY = os.environ.get('SESSION_SECRET_KEY', None)