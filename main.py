
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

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
    days: int = Field(ge=1, le=5)
    budget: float = Field(gt=0)
    preference: str


activity_plans = {
    "Nature": [
        ["Explore local gardens", "Visit a scenic viewpoint", "Enjoy a nature walk"],
        ["Visit a botanical garden", "Enjoy a lakeside picnic", "Capture sunset photographs"],
        ["Explore an eco park", "Try birdwatching", "Visit a riverside location"],
        ["Discover a waterfall", "Walk along a forest trail", "Enjoy a scenic picnic"],
        ["Visit a sunrise viewpoint", "Explore a butterfly garden", "Enjoy outdoor photography"]
    ],

    "Adventure": [
        ["Try a local adventure activity", "Explore an outdoor attraction", "Enjoy an adventurous excursion"],
        ["Go trekking", "Try cycling on a scenic route", "Explore a nature trail"],
        ["Experience water sports where available", "Visit an adventure park", "Enjoy an outdoor activity"],
        ["Try rock climbing where available", "Explore a hiking route", "Enjoy a camping experience"],
        ["Visit a scenic adventure spot", "Try kayaking where available", "Explore an outdoor recreation area"]
    ],

    "Food": [
        ["Explore local food markets", "Try popular street food", "Visit a local restaurant"],
        ["Enjoy a traditional breakfast", "Explore regional cuisine", "Try local desserts"],
        ["Visit a famous food street", "Explore local cafes", "Taste traditional dishes"],
        ["Explore a local market", "Try popular snacks", "Enjoy a regional dinner"],
        ["Visit specialty restaurants", "Discover local beverages", "Enjoy a traditional food experience"]
    ],

    "Historical": [
        ["Visit historical monuments", "Explore a local museum", "Discover cultural attractions"],
        ["Visit an old fort", "Explore heritage architecture", "Take a heritage walk"],
        ["Discover an archaeological site", "Visit a historical gallery", "Explore an old town"],
        ["Visit a heritage monument", "Learn about local history", "Explore traditional architecture"],
        ["Discover a cultural landmark", "Visit a local museum", "Explore a historic neighbourhood"]
    ],

    "Shopping": [
        ["Explore popular shopping markets", "Visit local shopping streets", "Shop for souvenirs"],
        ["Explore handicraft shops", "Visit a traditional market", "Discover local products"],
        ["Visit a shopping mall", "Explore fashion stores", "Shop for accessories"],
        ["Discover street markets", "Visit local boutiques", "Explore traditional crafts"],
        ["Buy local souvenirs", "Explore specialty stores", "Visit a popular shopping district"]
    ]
}


@app.get("/")
def home():
    return {
        "message": "Travel Itinerary Planner API is running!"
    }


@app.get("/health")
def health():
    return {"status": "OK"}


@app.post("/generate")
def generate_itinerary(trip: TripRequest):

    selected_plans = activity_plans.get(
        trip.preference,
        activity_plans["Nature"]
    )

    itinerary = []

    for day in range(1, trip.days + 1):
        activities = selected_plans[day - 1]

        itinerary.append({
            "day": day,
            "activities": [
                f"{activity} in {trip.destination}"
                for activity in activities
            ]
        })

    return {
        "destination": trip.destination,
        "itinerary": itinerary,
        "estimated_budget": trip.budget
    }
