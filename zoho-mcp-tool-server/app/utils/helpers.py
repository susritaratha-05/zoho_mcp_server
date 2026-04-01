from datetime import datetime

def normalize_date(date_str: str) -> str:
    
    formats = [
        "%d-%b-%Y", "%d %B %Y", "%B %d %Y",
        "%B %d, %Y", "%Y-%m-%d", "%d/%m/%Y"
    ]

    for fmt in formats:
        try:
            return datetime.strptime(date_str, fmt).strftime("%d-%b-%Y")
        except:
            continue

    raise ValueError(f"Invalid date: {date_str}")



def is_weekend(date_str: str) -> bool:
    return datetime.strptime(date_str, "%d-%b-%Y").weekday() >= 5