from fastapi import FastAPI
from pydantic import BaseModel
from google.cloud import discoveryengine_v1

app = FastAPI()

#-------------------------------------Request models-----------------------------------------
class ChatRequest(BaseModel):
    conversation_id: str
    query: str


PROJECT_ID = "plexai-489709"
LOCATION = "global"
SEARCH_APP_ID = "plexai_1773050412568"
DATA_STORE_ID = "plex-store_1773050457240"
client = discoveryengine_v1.ConversationalSearchServiceClient()

#-------------------------------------Serving config------------------------------------------
serving_config = (
    f"projects/{PROJECT_ID}/locations/{LOCATION}/collections/default_collection/"
    f"dataStores/{DATA_STORE_ID}/servingConfigs/default_serving_config"
)

#-------------------------------------Endpoints-----------------------------------------------

@app.post("/conversation")
def create_conversation():

    parent = (
    f"projects/{PROJECT_ID}/locations/{LOCATION}/collections/default_collection/"
    f"dataStores/{DATA_STORE_ID}"
)

    response = client.create_conversation(
        request={
            "parent": parent,
            "conversation": {}
        }
    )

    return {
        "conversation_id": response.name
    }


@app.post("/chat")
def chat(request: ChatRequest):
    response = client.converse_conversation(
        request={
            "name": request.conversation_id,
            "serving_config": serving_config,
            "query": {
                "input": request.query
            }
        }
    )

    answer = "No response generated"

    if response.reply and response.reply.summary:
        answer = response.reply.summary.summary_text

    return {"answer": answer}