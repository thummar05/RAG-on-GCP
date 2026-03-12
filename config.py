import os
from dotenv import load_dotenv
from google.cloud import discoveryengine_v1

load_dotenv()

PROJECT_ID = os.getenv("PROJECT_ID")
LOCATION = os.getenv("LOCATION")
SEARCH_APP_ID = os.getenv("SEARCH_APP_ID")
DATA_STORE_ID = os.getenv("DATA_STORE_ID")

client = discoveryengine_v1.ConversationalSearchServiceClient()

serving_config = (
    f"projects/{PROJECT_ID}/locations/{LOCATION}/collections/default_collection/"
    f"dataStores/{DATA_STORE_ID}/servingConfigs/default_serving_config"
)

parent = (
    f"projects/{PROJECT_ID}/locations/{LOCATION}/collections/default_collection/"
    f"dataStores/{DATA_STORE_ID}"
)