
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Literal

app = FastAPI(title="Personalized Travel Itinerary Planner")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class TripRequest(BaseModel):
    destination: str = Field(min_length=1, max_length=100)
    days: int = Field(ge=1, le=5)
    budget: float = Field(gt=0)
    preference: Literal[
        "Nature",
        "Adventure",
        "Food",
        "Historical",
        "Shopping"
    ]


# Two preference-based activities for each day
PREFERENCE_ACTIVITIES = {
    "Nature": [
        ["Explore local gardens", "Visit a scenic viewpoint"],
        ["Enjoy a nature walk", "Explore a lakeside or riverside area"],
        ["Visit an eco park", "Try birdwatching"],
        ["Explore a botanical garden", "Follow a suitable forest trail"],
        ["Visit a sunrise viewpoint", "Enjoy outdoor photography"]
    ],

    "Adventure": [
        ["Try a beginner-friendly adventure activity", "Explore an outdoor attraction"],
        ["Go trekking on a suitable trail", "Try a scenic cycling route"],
        ["Explore water sports if available", "Visit an adventure park"],
        ["Try an outdoor activity with a local operator", "Explore a hiking route"],
        ["Visit a scenic adventure spot", "Try a guided adventure experience"]
    ],

    "Food": [
        ["Explore local food markets", "Try popular street food"],
        ["Taste traditional regional dishes", "Visit a local cafe"],
        ["Explore a famous food street", "Try a speciality restaurant"],
        ["Visit a traditional market", "Sample regional snacks"],
        ["Try a local cooking experience", "Enjoy a regional meal"]
    ],

    "Historical": [
        ["Visit a historical monument", "Explore a local museum"],
        ["Take a heritage walk", "Visit a historic building"],
        ["Explore a fort or cultural landmark", "Learn about local history"],
        ["Discover traditional architecture", "Explore a historic neighbourhood"],
        ["Visit a cultural landmark", "Take a history walk"]
    ],

    "Shopping": [
        ["Explore popular shopping markets", "Visit local shopping streets"],
        ["Browse handicraft shops", "Explore a traditional bazaar"],
        ["Visit a shopping district", "Discover local products"],
        ["Explore boutiques", "Visit a street market"],
        ["Shop for regional souvenirs", "Explore a local craft market"]
    ]
}


# An additional activity for each day based on the user's budget
BUDGET_ACTIVITIES = {
    "Budget-friendly": {
        "Nature": [
            "Enjoy a free public nature trail",
            "Visit a low-cost public garden",
            "Explore a public green space",
            "Choose an affordable picnic location",
            "Try birdwatching in a public area"
        ],
        "Adventure": [
            "Try an affordable outdoor activity",
            "Explore a public trekking route",
            "Enjoy a self-guided cycling outing",
            "Walk along a beach or open trail",
            "Choose a low-cost outdoor experience"
        ],
        "Food": [
            "Taste affordable local street food",
            "Try snacks at a local market",
            "Visit a budget-friendly eatery",
            "Explore an affordable food market",
            "Try an economical regional meal"
        ],
        "Historical": [
            "Take a self-guided heritage walk",
            "Visit a free or low-cost museum",
            "Explore a public historic district",
            "Visit an accessible heritage site",
            "Discover local history at a public attraction"
        ],
        "Shopping": [
            "Browse an affordable street market",
            "Look for locally made crafts",
            "Explore budget shopping lanes",
            "Compare prices at a traditional bazaar",
            "Shop for affordable souvenirs"
        ]
    },

    "Balanced": {
        "Nature": [
            "Join a guided nature walk",
            "Visit a popular nature attraction",
            "Enjoy a short boating experience if available",
            "Explore a nature reserve",
            "Join a local eco-tour"
        ],
        "Adventure": [
            "Book a group adventure activity",
            "Join a guided day trek",
            "Try a group water-sports session if available",
            "Visit a paid adventure park",
            "Book a guided outdoor experience"
        ],
        "Food": [
            "Join a local food walk",
            "Dine at a regional restaurant",
            "Try a cooking workshop",
            "Explore a guided food tour",
            "Enjoy a multi-course local meal"
        ],
        "Historical": [
            "Book a guided heritage walk",
            "Visit a major museum",
            "Join a monument tour if available",
            "Explore a paid heritage attraction",
            "Take a local history tour"
        ],
        "Shopping": [
            "Explore a curated craft market",
            "Visit local boutiques",
            "Shop at a popular shopping centre",
            "Browse regional artisan stores",
            "Discover locally made specialty products"
        ]
    },

    "Premium": {
        "Nature": [
            "Book a private guided nature experience",
            "Choose a premium eco-tour",
            "Enjoy a private scenic experience if available",
            "Book a nature resort day experience",
            "Arrange a private sunrise excursion"
        ],
        "Adventure": [
            "Book a private guided adventure session",
            "Choose a premium guided trek",
            "Book a private water-sports session if available",
            "Try a premium adventure package",
            "Arrange a private outdoor excursion"
        ],
        "Food": [
            "Book a premium dining experience",
            "Arrange a private food tour",
            "Try a curated food tasting",
            "Book a private cooking experience",
            "Dine at a premium restaurant"
        ],
        "Historical": [
            "Arrange a private heritage guide",
            "Book a guided museum experience",
            "Choose a private history tour",
            "Book a curated heritage experience",
            "Arrange a private architecture walk"
        ],
        "Shopping": [
            "Explore premium boutiques",
            "Arrange a curated shopping experience",
            "Visit designer or premium craft stores",
            "Book a private artisan experience",
            "Shop for high-quality regional crafts"
        ]
    }
}


def get_budget_category(budget):
    if budget < 10000:
        return "Budget-friendly"
    elif budget <= 25000:
        return "Balanced"
    else:
        return "Premium"


BUDGET_GUIDANCE = {
    "Budget-friendly": (
        "Focus on affordable attractions, public places, "
        "self-guided activities and local food."
    ),
    "Balanced": (
        "Combine popular attractions, paid experiences "
        "and moderately priced local activities."
    ),
    "Premium": (
        "Consider premium experiences, guided activities "
        "and higher-end dining options."
    )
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

    destination = trip.destination.strip()

    if not destination:
        raise HTTPException(
            status_code=422,
            detail="Please enter a valid destination."
        )

    budget_category = get_budget_category(trip.budget)

    preference_plan = PREFERENCE_ACTIVITIES[trip.preference]

    budget_plan = BUDGET_ACTIVITIES[budget_category][trip.preference]

    itinerary = []

    for day in range(1, trip.days + 1):

        activities = preference_plan[day - 1]

        budget_activity = budget_plan[day - 1]

        all_activities = [
            f"{activity} in {destination}"
            for activity in activities
        ]

        all_activities.append(
            f"{budget_activity} in {destination}"
        )

        itinerary.append({
            "day": day,
            "activities": all_activities
        })

    return {
        "destination": destination,
        "days": trip.days,
        "preference": trip.preference,
        "budget": trip.budget,
        "budget_category": budget_category,
        "budget_guidance": BUDGET_GUIDANCE[budget_category],
        "itinerary": itinerary
    }
