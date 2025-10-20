from fastapi import FastAPI, Query
from services.hotel_service import HotelService

app = FastAPI(title="Hotel Finder API")

# Initialize the hotel service
hotel_service = HotelService()

@app.get("/")
def home():
    return {"message": "Welcome to the Hotel Finder API"}

@app.get("/nearest-hotels")
def get_nearest_hotels(
    latitude: float = Query(..., description="Latitude of the specific location"),
    longitude: float = Query(..., description="Longitude of the specific location"),
    limit: int = Query(5, description="Number of nearest hotels to return")
):
    result = hotel_service.find_nearest_hotels(latitude, longitude, limit)
    return result
