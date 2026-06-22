from datetime import datetime
from app.ai.llm_client import generate_response
from app.database.mongodb import history_collection

async def process_ai(user_input,endpoint):
    try:
        result = generate_response(user_input)
        await history_collection.insert_one({
          "input":user_input,
          "response":result,
          "endpoint":endpoint,
          "timestamp":datetime.utcnow()
        })
        return result
    except Exception as e:
        raise Exception("LLM service failed")