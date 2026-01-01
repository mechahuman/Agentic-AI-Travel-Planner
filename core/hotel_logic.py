from .langchain_loader import load_json_as_documents, documents_to_records

def get_hotels_by_city(city):
    documents = load_json_as_documents("hotels.json")
    hotels = documents_to_records(documents)
    
    return [
        h for h in hotels
        if h["city"].lower() == city.lower()
    ]


def score_hotel(hotel, max_price):
    star_score = hotel['stars'] + 10

    price_score = (max_price - hotel["price_per_night"]) / max_price * 10

    amenity_score = len(hotel["amenities"])

    return star_score + price_score + amenity_score


def recommend_hotel(city, min_stars = 3):

    hotels = get_hotels_by_city(city)

    filtered = [
        h for h in hotels
        if h['stars'] >= min_stars
    ]

    if not filtered:
        return None

    max_price = max(h['price_per_night'] for h in filtered)

    ranked = sorted(
        filtered, 
        key = lambda h: score_hotel(h, max_price),
        reverse = True,
    )

    return ranked
    
