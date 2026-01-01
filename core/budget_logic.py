def estimate_budget(flight, hotel, num_days, daily_expenses=1500):

    # 1. Flight Cost 
    flight_cost = flight.get("price", 0) if isinstance(flight, dict) else 0

    # 2. Hotel Cost 
    num_nights = max(num_days - 1, 1)
    price_per_night = hotel.get("price_per_night", 0) if isinstance(hotel, dict) else 0
    hotel_cost = price_per_night * num_nights

    # 3. Local Daily Expenses
    local_cost = daily_expenses * num_days

    # 4. Total Cost
    total = flight_cost + hotel_cost + local_cost

    return {
        "flight_cost": flight_cost,
        "hotel_cost": hotel_cost,
        "local_cost": local_cost,
        "total": total
    }
