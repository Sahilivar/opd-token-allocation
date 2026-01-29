from datetime import datetime

class Token:
    def __init__(self, token_id, patient_id, source):
        self.token_id = token_id
        self.patient_id = patient_id
        self.source = source
        self.created_at = datetime.now()
        self.status = "WAITLISTED"
        self.position = None

    def to_dict(self):
        return {
            "token_id": self.token_id,
            "patient_id": self.patient_id,
            "source": self.source,
            "status": self.status,
            "position": self.position
        }


class Slot:
    def __init__(self, slot_id, doctor_id, capacity):
        self.slot_id = slot_id
        self.doctor_id = doctor_id
        self.capacity = capacity
        self.tokens = []
