from fastapi import FastAPI
from models import Slot, Token
from logic import add_token, cancel_token, add_emergency

app = FastAPI(title="OPD Token Allocation System")

# In-memory slot (demo purpose)
slot = Slot(slot_id="S1", doctor_id="D1", capacity=5)


@app.post("/token")
def create_token(patient_id: str, source: str):
    token = Token(
        token_id=f"T{patient_id}",
        patient_id=patient_id,
        source=source
    )
    add_token(slot, token)
    return token.to_dict()


@app.post("/token/{token_id}/cancel")
def cancel(token_id: str):
    cancel_token(slot, token_id)
    return {"message": "Token cancelled successfully"}


@app.post("/token/emergency")
def emergency_token(patient_id: str):
    token = Token(
        token_id=f"E{patient_id}",
        patient_id=patient_id,
        source="EMERGENCY"
    )
    add_emergency(slot, token)
    return token.to_dict()


@app.get("/slot/status")
def slot_status():
    return [t.to_dict() for t in slot.tokens]
