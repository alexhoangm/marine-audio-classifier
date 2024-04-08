# Define the URL where Label Studio is accessible and the API key for your user account
LABEL_STUDIO_URL = 'http://127.0.0.1:8080/labelstudio'
API_KEY = '9a56b2cd10346b78cd1d88b105393c0095825a14'

# Import the SDK and the client module
from label_studio_sdk import Client

# Connect to the Label Studio API and check the connection
ls = Client(url=LABEL_STUDIO_URL, api_key=API_KEY)
ls.check_connection()