from config import client, serving_config

def get_answer(conversation_id: str, query: str) -> str:
    response = client.converse_conversation(
        request={
            "name": conversation_id,
            "serving_config": serving_config,
            "query": {
                "input": query
            },
            "safe_search": True,
            "summary_spec": {
                "summary_result_count": 2,
                "include_citations": False,
                "ignore_adversarial_query": False,
                "ignore_non_summary_seeking_query": False,
            }
        }
    )

    if response.reply and response.reply.summary:
        return response.reply.summary.summary_text

    return "No response generated"