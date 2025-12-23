import random
from datetime import datetime, timedelta

def generate_otp():
    otp = str(random.randint(100000, 999999))
    expiry_time = datetime.now() + timedelta(minutes=5)
    return otp, expiry_time
