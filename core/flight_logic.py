from .langchain_loader import load_json_as_documents, documents_to_records


def search_flights(source, destination):
    flights = documents_to_records(
        load_json_as_documents("flights.json")
    )

    matching = [
        f for f in flights
        if f["from"].lower() == source.lower()
        and f["to"].lower() == destination.lower()
    ]

    return matching
