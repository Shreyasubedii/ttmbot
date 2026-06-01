from pydantic import BaseModel

class ChatRequest(BaseModel):
    session_id: str
    query: str

# This defines a simple pydantic model which is used to structure and validate incoming request data for your fastapi end points 
#  python library used for data validation, parsing etc. 
