from supabase import create_client, Client
from geopy.distance import geodesic
import os
from dotenv import load_dotenv

load_dotenv()

class HotelService:
    def __init__(self):
        self.url = os.getenv("SUPABASE_URL")
        self.key = os.getenv("SUPABASE_KEY")
        self.table = os.getenv("SUPABASE_TABLE")
        self.supabase: Client = create_client(self.url, self.key)

    def get_all_hotels(self):
        response = self.supabase.table(self.table).select("*").execute()
        return response.data or []

    def find_nearest_hotels(self, latitude: float, longitude: float, limit: int = 5):
        hotels = self.get_all_hotels()
        if not hotels:
            return []

        # Calculate distances
        for hotel in hotels:
            try:
                lat = float(hotel["Latitude"])
                lon = float(hotel["Longitude"])
                hotel["distance_km"] = geodesic((latitude, longitude), (lat, lon)).km
            except (TypeError, ValueError):
                hotel["distance_km"] = None

        # Sort by distance
        valid_hotels = [h for h in hotels if h["distance_km"] is not None]
        sorted_hotels = sorted(valid_hotels, key=lambda x: x["distance_km"])

        return sorted_hotels[:limit]
