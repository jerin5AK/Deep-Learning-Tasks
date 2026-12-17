
from contextlib import asynccontextmanager
from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator


class TicketRequest(BaseModel):
    text: str = Field(min_length=1)

    @field_validator("text")
    @classmethod
    def validate_text(cls, value):
        value = value.strip()
        if not value:
            raise ValueError("Text cannot be empty")
        return value


class TicketClassifier:

    def predict(self, text):
        text = text.lower()

        if "charged twice" in text or "payment" in text or "bill" in text or "refund" in text:
            return {
                "category": "Billing",
                "priority": "High",
                "confidence": 0.93
            }

        elif "password" in text or "login" in text or "account" in text:
            return {
                "category": "Technical Support",
                "priority": "Medium",
                "confidence": 0.91
            }

        elif "cancel" in text:
            return {
                "category": "Cancellation",
                "priority": "Medium",
                "confidence": 0.90
            }

        else:
            return {
                "category": "General",
                "priority": "Low",
                "confidence": 0.85
            }


def load_model():
    return TicketClassifier()


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.model = load_model()
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/predict")
def predict(request: TicketRequest):
    return app.state.model.predict(request.text)


@app.post("/predict-batch")
def predict_batch(requests: list[TicketRequest]):
    return [
        app.state.model.predict(request.text)
        for request in requests
    ]
