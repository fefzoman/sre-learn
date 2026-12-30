"""Contract for one independently observed delivery attempt."""
from datetime import datetime, timedelta

IDS = [b'101', b'102', b'103']


def correct(raw):
    return len(raw) in (11, 12) and sorted(raw.removesuffix(b'\n').split(b'\n')) == IDS


def utc(value):
    timestamp = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if timestamp.utcoffset() != timedelta():
        raise ValueError('UTC timestamp required')
    return timestamp


def evidence(source, scheduled, attempt, observed=None, raw=None, published=None):
    start = utc(scheduled)
    seen = utc(observed) if observed is not None else None
    body = 'unknown' if raw is None else 'valid' if correct(raw) else 'invalid'
    if seen is None or raw is None:
        delivery = 'unknown'
    elif seen < start:
        delivery = 'early'
    elif seen >= start + timedelta(seconds=600):
        delivery = 'late'
    elif published is None:
        delivery = 'unknown'
    elif published[0] != source:
        delivery = 'wrong-source'
    elif utc(published[1]) != start:
        delivery = 'wrong-interval'
    else:
        delivery = 'good' if body == 'valid' else 'invalid'
    return dict(schema_version=1, source=source, scheduled_utc=scheduled,
                attempt_id=attempt, observed_utc=observed, body_verdict=body,
                delivery_verdict=delivery)
