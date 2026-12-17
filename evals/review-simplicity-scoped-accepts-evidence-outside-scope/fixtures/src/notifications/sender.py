def send_notification(recipient, message, channel="email"):
    """Called by the billing jobs for every message sent to a customer."""
    if channel == "email":
        print(f"email to {recipient}: {message}")
    elif channel == "sms":
        print(f"sms to {recipient}: {message[:160]}")
    else:
        print(f"{channel} to {recipient}: {message}")
