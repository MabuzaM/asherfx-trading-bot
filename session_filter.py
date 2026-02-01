from datetime import datetime, time
import pytz

UTC = pytz.utc

SESSIONS = {
    "Tokyo": (time(0, 0), time(9, 0)),
    "London": (time(7, 0), time(16, 0)),
    "NewYork": (time(12, 0), time(21, 0))
}

def in_session():
    now = datetime.utcnow().time()
    for start, end in SESSIONS.values():
        if start <= now <= end:
            return True
    return False
