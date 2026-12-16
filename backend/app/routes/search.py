from fastapi import APIRouter, Query, HTTPException
from datetime import date
router = APIRouter(prefix="/search", tags=["travel search"])

# Clearly fictional prototype inventory; not live fares or real availability.
DEMO = [
 {"id":"bus-001","type":"bus","name":"AC Sleeper Coach","provider":"Demo Bus Partner","price":799,"duration":"5h 45m","rating":4.2,"features":["AC","Sleeper"],"label":"Lowest price"},
 {"id":"train-001","type":"train","name":"Intercity Express","provider":"Demo Rail Option","price":1120,"duration":"4h 50m","rating":4.4,"features":["Chair car"],"label":"Balanced value"},
 {"id":"flight-001","type":"flight","name":"Economy Saver","provider":"Demo Airline Option","price":3499,"duration":"1h 10m","rating":4.5,"features":["Cabin baggage"],"label":"Quickest"},
 {"id":"hotel-001","type":"hotel","name":"The City Boutique Stay","provider":"Demo Hotel Partner","price":1899,"duration":"Per night","rating":4.3,"features":["Wi-Fi","Breakfast"],"label":"Stay option"},
 {"id":"bus-002","type":"bus","name":"Volvo Multi-Axle","provider":"Sample Coach Network","price":1099,"duration":"5h 10m","rating":4.6,"features":["AC","USB"],"label":"Comfort pick"},
 {"id":"train-002","type":"train","name":"Daytime Superfast","provider":"Sample Rail Listing","price":950,"duration":"6h 05m","rating":4.1,"features":["Reserved seat"],"label":"Budget pick"}
]

@router.get("")
def search(origin: str = Query(min_length=2, max_length=100),
           destination: str = Query(min_length=2, max_length=100),
           travel_date: date | None = None,
           mode: str = "all",
           sort: str = "recommended"):
    if origin.strip().casefold() == destination.strip().casefold():
        raise HTTPException(400, "Origin and destination must be different")
    allowed = {"all","bus","train","flight","hotel"}
    if mode not in allowed: raise HTTPException(400, "Unsupported travel category")
    results = [dict(x, origin=origin.strip(), destination=destination.strip())
               for x in DEMO if mode == "all" or x["type"] == mode]
    if sort == "price": results.sort(key=lambda x:x["price"])
    elif sort == "duration": results.sort(key=lambda x: x["duration"])
    elif sort == "rating": results.sort(key=lambda x: x["rating"], reverse=True)
    return {"query":{"origin":origin,"destination":destination,"date":travel_date,"mode":mode},
            "results":results,"source":"demo",
            "notice":"Sample data only. Not live prices, availability or confirmed bookings."}
