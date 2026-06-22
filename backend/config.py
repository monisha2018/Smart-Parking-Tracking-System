import os
from dotenv import load_dotenv

# Load .env file from the project root (one level up from /backend/)
dotenv_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env')
load_dotenv(dotenv_path)

class Config:
    # Flask secret key - used for session security (change this to any random string)
    SECRET_KEY = os.getenv('SECRET_KEY', 'smartpark-secret-key-2024')

    # Pricing Configuration (in Indian Rupees)
    PRICE_PER_HOUR_CAR  = 50    # ₹50 per hour for cars
    PRICE_PER_HOUR_BIKE = 20    # ₹20 per hour for bikes
    VIP_MULTIPLIER      = 1.5   # VIP slots cost 1.5x normal price
