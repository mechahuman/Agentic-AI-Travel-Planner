from .langchain_loader import load_json_as_documents, documents_to_records


def get_places_by_city(city):
    places = documents_to_records(
        load_json_as_documents("places.json")
    )

    return [
        p for p in places
        if p["city"].lower() == city.lower()
    ]


def rank_place(places):
    return sorted(
        places,
        key=lambda x: x["rating"],
        reverse=True
    )


def generate_itinerary(city):
    # Internal defaults
    num_days = 3
    places_per_day = 2

    places = rank_place(get_places_by_city(city))

    itinerary = {}
    used_types = set()
    idx = 0

    for day in range(1, num_days + 1):
        day_plan = []

        while len(day_plan) < places_per_day and idx < len(places):
            place = places[idx]
            idx += 1

            if place["type"] not in used_types or len(used_types) >= 3:
                day_plan.append(place)
                used_types.add(place["type"])

        itinerary[f"Day {day}"] = day_plan

    return itinerary

