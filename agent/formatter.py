def format_flights_markdown(flights):
    if not flights:
        return "## Flight Details\n\nNo suitable flights were found.\n"

    lines = []
    lines.append("## Flight Details\n")

    for f in flights:
        lines.append(f"- **Airline:** {f.get('airline', 'N/A')}")
        lines.append(f"- **From:** {f.get('source', 'N/A')}")
        lines.append(f"- **To:** {f.get('destination', 'N/A')}")
        lines.append(f"- **Price:** ₹{f.get('price', 'N/A')}")
        lines.append("")

    return "\n".join(lines) + "\n---\n"


def format_hotels_markdown(hotels, city):
    if not hotels:
        return f"## Hotel Recommendations – {city}\n\nNo suitable hotels were found.\n"

    lines = []
    lines.append(f"## Hotel Recommendations – {city}\n")
    lines.append(
        "The following hotels were shortlisted based on star rating, pricing, "
        "and available amenities.\n"
    )

    for idx, h in enumerate(hotels, start=1):
        amenities = ", ".join(h.get("amenities", []))

        lines.append(f"### {idx}. {h.get('name', 'N/A')}")
        lines.append(f"- **Category:** {h.get('stars', 'N/A')}-star hotel")
        lines.append(f"- **Price per night:** ₹{h.get('price_per_night', 'N/A')}")
        lines.append(f"- **Amenities:** {amenities}\n")
        lines.append("---\n")

    return "\n".join(lines)


def format_itinerary_markdown(itinerary):
    if not itinerary:
        return "## Day-wise Itinerary\n\nNo itinerary details available.\n"

    lines = []
    lines.append("## Day-wise Itinerary\n")

    for day, activities in itinerary.items():
        lines.append(f"### {day}")
        for act in activities:
            lines.append(f"- {act}")
        lines.append("")

    return "\n".join(lines) + "---\n"


def format_budget_markdown(budget):
    if not budget:
        return "## Estimated Budget Breakdown\n\nBudget details unavailable.\n"

    lines = []
    lines.append("## Estimated Budget Breakdown\n")

    total = 0
    for key, value in budget.items():
        label = key.replace("_", " ").title()
        lines.append(f"- **{label}:** ₹{value}")
        total += value

    lines.append(f"\n**Total Estimated Budget:** ₹{total}\n")
    lines.append("---\n")

    return "\n".join(lines)


def format_weather_markdown(weather):
    if not weather:
        return "## Weather Forecast\n\nWeather data unavailable.\n"

    lines = []
    lines.append("## Weather Forecast\n")

    for w in weather:
        lines.append(
            f"- **Day {w.get('day', 'N/A')}:** "
            f"{w.get('condition', 'N/A')}, "
            f"Max Temp: {w.get('max_temp', 'N/A')}°C"
        )

    lines.append("\n---\n")
    return "\n".join(lines)
