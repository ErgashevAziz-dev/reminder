import re
from datetime import datetime, timedelta

MONTHS = {
    "yanvar": 1, "fevral": 2, "mart": 3, "aprel": 4,
    "may": 5, "iyun": 6, "iyul": 7, "avgust": 8,
    "sentabr": 9, "oktabr": 10, "noyabr": 11, "dekabr": 12
}

def parse_datetime(text):
    text = text.lower()
    now = datetime.now()

    hour_match = re.search(r"soat\s*(\d{1,2})", text)
    if not hour_match:
        return None

    hour = int(hour_match.group(1))

    if "bugun" in text:
        meeting = now.replace(hour=hour, minute=0, second=0)

    elif "ertaga" in text:
        meeting = (now + timedelta(days=1)).replace(hour=hour, minute=0, second=0)

    else:
        date_match = re.search(
            r"(\d{1,2})\s*(yanvar|fevral|mart|aprel|may|iyun|iyul|avgust|sentabr|oktabr|noyabr|dekabr)",
            text
        )
        if not date_match:
            return None

        day = int(date_match.group(1))
        month = MONTHS[date_match.group(2)]
        meeting = datetime(now.year, month, day, hour)

    if meeting <= now:
        return None

    return meeting
