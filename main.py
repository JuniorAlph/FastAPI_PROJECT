from fastapi import FastAPI
from pydantic import  BaseModel

app = FastAPI()

class Message(BaseModel):
    text:str

@app.post('/chatbot')
async def chatbot_response(message:Message):
    response = f"Vous avez dit {message:text}"
    return {"Response": response}

if __name__ == "__main__":
    import  uvicorn
    uvicorn.run(app,host="O.0.0.0",port=8000)