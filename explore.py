import os
from dotenv import load_dotenv
from serpapi import GoogleSearch

load_dotenv()

def search_flights(origin: str, destination: str, date:str) -> list:
    params = {
        "engine": "google_flights",
        "departure_id": origin,
        "arrival_id": destination,
        "outbound_date": date,
        "type": "2",
        "currency": "EUR",
        "hl": "en",
        "api_key": os.getenv("SERPAPI_KEY")
    }

    search = GoogleSearch(params)
    results = search.get_dict()

    import json
    print(json.dumps(results.get("best_flights", [])[:1], indent=2))

    if "error" in results:
        print(f"Error: {results['error']}")
        return []
    

    offers = results.get("best_flights", []) + results.get("other_flights", [])

    for offer in offers[:5]:
        price = offer.get("price")
        flights = offer.get("flights", [])
        for flight in flights:
            dep = flight["departure_airport"]["id"]
            arr = flight["arrival_airport"]["id"]
            dep_time = flight["departure_airport"]["time"]
            print(f"{dep} -> {arr} | Departs {dep_time} | EUR {price}")
    
    return offers

if __name__ == "__main__":
    search_flights("AMS", "BJV", "2026-07-01")