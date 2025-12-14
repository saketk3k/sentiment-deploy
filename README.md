# SentimentDeploy

A production-ready microservice that serves a Hugging Face Transformer model using FastAPI and Docker. This POC demonstrates how to operationalize AI models.

## Tech Stack
- **Framework**: FastAPI
- **Model**: Hugging Face Transformers (DistilBERT)
- **Containerization**: Docker
- **Language**: Python 3.9

## Running Locally

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the server:
   ```bash
   python app.py
   ```
3. Test the API:
   - Open browser: `http://localhost:8000/docs` (Swagger UI)
   - Or Curl:
     ```bash
     curl -X POST "http://localhost:8000/analyze" -H "Content-Type: application/json" -d "{\"text\": \"DevOps is amazing when it works!\"}"
     ```

## Docker Deployment

1. Build image:
   ```bash
   docker build -t sentiment-deploy .
   ```
2. Run container:
   ```bash
   docker run -p 8000:8000 sentiment-deploy
   ```
