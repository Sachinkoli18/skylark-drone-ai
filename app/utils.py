from datetime import datetime

def dates_overlap(start1, end1, start2, end2):
    s1 = datetime.fromisoformat(start1)
    e1 = datetime.fromisoformat(end1)
    s2 = datetime.fromisoformat(start2)
    e2 = datetime.fromisoformat(end2)
    return s1 <= e2 and s2 <= e1
