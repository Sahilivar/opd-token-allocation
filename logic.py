PRIORITY_MAP = {
    "EMERGENCY": 1,
    "PAID": 2,
    "FOLLOW_UP": 3,
    "ONLINE": 4,
    "WALK_IN": 5
}


def allocate_tokens(slot):
    slot.tokens.sort(
        key=lambda t: (PRIORITY_MAP[t.source], t.created_at)
    )

    for index, token in enumerate(slot.tokens):
        if index < slot.capacity:
            token.status = "CONFIRMED"
            token.position = index + 1
        else:
            token.status = "WAITLISTED"
            token.position = None


def add_token(slot, token):
    slot.tokens.append(token)
    allocate_tokens(slot)


def cancel_token(slot, token_id):
    slot.tokens = [
        t for t in slot.tokens if t.token_id != token_id
    ]
    allocate_tokens(slot)


def add_emergency(slot, token):
    token.source = "EMERGENCY"
    slot.tokens.append(token)
    allocate_tokens(slot)
