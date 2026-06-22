from pydantic import BaseModel

class PromptRequest(BaseModel):
    prompt:str=""

class TextRequest(BaseModel):
    text:str