import uuid
from datetime import datetime, timedelta

ACCESS_LIFETIME_MINUTES = 15
REFRESH_LIFETIME_DAYS = 30


def generate_access_token():
    return uuid.uuid4().hex


def generate_refresh_token():
    return uuid.uuid4().hex


def access_expiry():
    return datetime.utcnow() + timedelta(minutes=ACCESS_LIFETIME_MINUTES)


def refresh_expiry():
    return datetime.utcnow() + timedelta(days=REFRESH_LIFETIME_DAYS)