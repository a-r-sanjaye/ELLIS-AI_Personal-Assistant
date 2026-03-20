def detect_intent(message):

    message = message.lower()

    if "open" in message:
        return "open"

    if "search" in message:
        return "search"

    if "job" in message or "hiring" in message:
        return "jobs"

    if "code" in message or "python" in message:
        return "coding"

    return "chat"