from fastapi import APIRouter,HTTPException
from app.models.schemas import PromptRequest,TextRequest
from app.services.ai_service import process_ai
from app.database.mongodb import history_collection
from fastapi import APIRouter, Query

router=APIRouter()

@router.post("/prompt")
async def prompt(request:PromptRequest):
    if not request.prompt.strip() :
        raise HTTPException(400,"Prompt cannot be empty")

    response=await process_ai(request.prompt,"prompt")
    return {"status":"success","response":response}

@router.post("/summarize")
async def summarize(request:TextRequest):
    prompt=f"""
    Summarize this text:
    {request.text}
    """
    response=await process_ai(prompt,"summarize")

    return {"summary":response}

@router.post("/classify")
async def classify(request:TextRequest):
    prompt=f"""
    Classify this text into:

    Technology
    Sports
    Education
    Health
    Business

    Text:
    {request.text}
    """
    response=await process_ai(prompt,"classify")
    return {"category":response}

@router.get("/history")
async def history(endpoint: str | None = Query(default=None)):
    data = []
    if endpoint:
        cursor = history_collection.find({"endpoint": endpoint})
    else:
        cursor = history_collection.find()

    async for item in cursor:
        item["_id"] = str(item["_id"])
        data.append(item)

    return data