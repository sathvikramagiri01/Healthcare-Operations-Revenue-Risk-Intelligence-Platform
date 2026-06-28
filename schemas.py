from pydantic import BaseModel

class PredictionRequest(BaseModel):
    age: int
    gender: str
    city: str
    insurance_provider: str
    chronic_flag: int
    department: str
    visit_type: str
    billed_amount: float
    approved_amount: float | None = None
    payment_days: float | None = None