
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv("BIKE_API_URL")
API_KEY = os.getenv("BIKE_API_KEY")


def fetch_bikes():

    if not API_URL:
        raise ValueError("Bike API URL is not configured in .env")

    headers = {}

    if API_KEY:
        headers["Authorization"] = f"Bearer {API_KEY}"

    try:
        response = requests.get(
            API_URL,
            headers=headers,
            timeout=20
        )

        response.raise_for_status()

        data = response.json()

        # Expected API response format:
        # {"bikes": [...]}

        raw_bikes = data.get("bikes", [])

        bikes = normalize_bikes(raw_bikes)

        print(f"Raw bikes received: {len(raw_bikes)}")
        print(f"Valid bikes after cleaning: {len(bikes)}")

        return bikes

    except requests.exceptions.RequestException as error:
        print(f"API connection error: {error}")
        return []

    except ValueError as error:
        print(f"Invalid API response: {error}")
        return []



def normalize_bikes(raw_bikes):

    normalized_bikes = []

    for bike in raw_bikes:

        normalized_bike = {
            "name": bike.get("name") or bike.get("bike_name"),
            "brand": bike.get("brand"),
            "price": bike.get("price") or bike.get("ex_showroom_price"),
            "category": bike.get("category"),
            "condition": bike.get("condition"),
            "mileage": bike.get("mileage"),
            "engine_cc": bike.get("engine_cc") or bike.get("engine_capacity")
        }

        # Skip incomplete records
        required_fields = [
            "name",
            "brand",
            "price",
            "category",
            "condition",
            "mileage",
            "engine_cc"
        ]

        if any(normalized_bike[field] is None for field in required_fields):
            continue

        # Convert numeric values
        try:
            normalized_bike["price"] = int(
                str(normalized_bike["price"])
                .replace("₹", "")
                .replace(",", "")
                .strip()
            )

            normalized_bike["mileage"] = float(
                normalized_bike["mileage"]
            )

            normalized_bike["engine_cc"] = int(
                normalized_bike["engine_cc"]
            )

        except (ValueError, TypeError):
            continue

        normalized_bikes.append(normalized_bike)

    return normalized_bikes
