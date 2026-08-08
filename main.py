from fastapi import FastAPI
from pydantic import BaseModel
from engine import classify_log

app = FastAPI()

class LogInput(BaseModel):
    message: str

@app.post("/classify")
async def get_classification(data: LogInput):
    result = classify_log(data.message)
    return {"log": data.message, "category": result}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)