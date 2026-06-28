from fastapi import FastAPI
from schemas import PredictionRequest
from utils import preprocess_input, risk_model, claim_model, log_prediction

app = FastAPI(title="Healthcare Risk & Claim API")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict/risk")
def predict_risk(request: PredictionRequest):
    data = request.model_dump()

    X = preprocess_input(data, risk_model)
    pred = risk_model.predict(X)[0]

    log_prediction(data, int(pred), "risk")

    return {"risk_prediction": int(pred)}

@app.post("/predict/claim")
def predict_claim(request: PredictionRequest):
    data = request.model_dump()

    X = preprocess_input(data, claim_model)
    pred = claim_model.predict(X)[0]

    log_prediction(data, str(pred), "claim")

    return {"claim_prediction": str(pred)}