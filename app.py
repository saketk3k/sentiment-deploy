from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline

# Initialize the app
app = FastAPI(title="Sentiment Analysis Service", version="1.0.0")

# Input Schema
class SentimentRequest(BaseModel):
    text: str

# Load model (Global load to keep API fast)
# Using a small, efficient model for POC purposes
sentiment_pipeline = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")

@app.get("/")
def health_check():
    return {"status": "healthy", "service": "SentimentDeploy"}

@app.post("/analyze")
def analyze_sentiment(request: SentimentRequest):
    """
    Analyzes the sentiment of the input text using a pre-trained Hugging Face model.
    """
    result = sentiment_pipeline(request.text)[0]
    return {
        "text": request.text,
        "sentiment": result['label'],
        "confidence": round(result['score'], 4)
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
