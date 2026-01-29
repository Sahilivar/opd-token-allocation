from models import Slot, Token
from logic import add_token, add_emergency, cancel_token

slot = Slot("S1", "D1", capacity=3)

print("\n--- Adding tokens ---")
add_token(slot, Token("T1", "P1", "ONLINE"))
add_token(slot, Token("T2", "P2", "PAID"))
add_token(slot, Token("T3", "P3", "WALK_IN"))

for t in slot.tokens:
    print(t.to_dict())

print("\n--- Emergency arrives ---")
add_emergency(slot, Token("T4", "P4", "EMERGENCY"))

for t in slot.tokens:
    print(t.to_dict())

print("\n--- Cancellation ---")
cancel_token(slot, "T1")

for t in slot.tokens:
    print(t.to_dict())
