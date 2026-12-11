
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Travel Itinerary Planner")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class TripRequest(BaseModel):
    destination: str
    days: int
    budget: float
    preference: str


@app.get("/")
def home():
    return {"message": "Travel Itinerary Planner API is running!"}


@app.get("/health")
def health():
    return {"status": "OK"}


@app.post("/generate")
def generate_itinerary(trip: TripRequest):

    activities = {
        "Nature": [
            "Explore local gardens and natural attractions",
            "Visit a scenic viewpoint",
            "Enjoy a nature walk"
        ],
        "Adventure": [
            "Try a local adventure activity",
            "Explore an outdoor attraction",
            "Enjoy an adventurous excursion"
        ],
        "Food": [
            "Explore local food markets",
            "Try popular local restaurants",
            "Enjoy a traditional food tour"
        ],
        "Historical": [
            "Visit historical monuments",
            "Explore museums and heritage sites",
            "Discover local cultural attractions"
        ],
        "Shopping": [
            "Explore popular shopping markets",
            "Visit local shopping streets",
            "Shop for local souvenirs"
        ]
    }

    selected_activities = activities.get(
        trip.preference,
        activities["Nature"]
    )

    itinerary = []

    for day in range(1, trip.days + 1):
        itinerary.append({
            "day": day,
            "activities": [
                f"{activity} in {trip.destination}"
                for activity in selected_activities
            ]
        })

    return {
        "destination": trip.destination,
        "itinerary": itinerary,
        "estimated_budget": trip.budget
    }
