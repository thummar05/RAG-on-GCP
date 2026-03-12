from config import client, parent

def create_conversation() -> str:
    response = client.create_conversation(
        request={
            "parent": parent,
            "conversation": {}
        }
    )
    return response.name