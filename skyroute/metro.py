"""Vancouver SkyTrain stations and nearby landmarks (simplified)."""

LINES = [
    # Expo Line
    ["Waterfront", "Burrard", "Granville", "Stadium-Chinatown", "Main Street-Science World",
     "Commercial-Broadway", "Nanaimo", "29th Avenue", "Joyce-Collingwood", "Patterson",
     "Metrotown", "Royal Oak", "Edmonds", "22nd Street", "New Westminster", "Columbia",
     "Scott Road", "Gateway", "Surrey Central", "King George"],
    ["Columbia", "Sapperton", "Braid", "Lougheed Town Centre", "Production Way-University"],
    # Millennium Line
    ["VCC-Clark", "Commercial-Broadway", "Renfrew", "Rupert", "Gilmore",
     "Brentwood Town Centre", "Holdom", "Sperling-Burnaby Lake", "Lake City Way",
     "Production Way-University", "Lougheed Town Centre", "Burquitlam", "Moody Centre",
     "Inlet Centre", "Coquitlam Central", "Lincoln", "Lafarge Lake-Douglas"],
    # Canada Line
    ["Waterfront", "Vancouver City Centre", "Yaletown-Roundhouse", "Olympic Village",
     "Broadway-City Hall", "King Edward", "Oakridge-41st Avenue", "Langara-49th Avenue",
     "Marine Drive", "Bridgeport", "Aberdeen", "Lansdowne", "Richmond-Brighouse"],
    ["Bridgeport", "Templeton", "Sea Island Centre", "YVR-Airport"],
]

# The name of each list above. The Expo Line has two branches.
NAMES = ["Expo Line", "Expo Line (Production Way branch)", "Millennium Line", "Canada Line",
         "Canada Line (airport branch)"]

LANDMARKS = {
    "Canada Place": {"Burrard", "Waterfront"},
    "Vancouver Lookout": {"Waterfront"},
    "Stanley Park": {"Burrard"},
    "Robson Square": {"Vancouver City Centre"},
    "Library Square": {"Vancouver City Centre", "Stadium-Chinatown"},
    "B.C. Place Stadium": {"Stadium-Chinatown"},
    "Science World": {"Main Street-Science World"},
    "Granville Island Public Market": {"Yaletown-Roundhouse"},
    "Kitsilano Beach": {"Olympic Village"},
    "Nat Bailey Stadium": {"King Edward"},
    "Central Park": {"Patterson", "Metrotown"},
    "Burnaby Lake": {"Sperling-Burnaby Lake", "Lake City Way", "Production Way-University"},
    "Vancouver Airport": {"YVR-Airport"},
}


def build_graph(lines=LINES):
    graph = {}
    for line in lines:
        for a, b in zip(line, line[1:]):
            graph.setdefault(a, set()).add(b)
            graph.setdefault(b, set()).add(a)
    return graph


def trains(route):
    """Return {station: line} for every station where you get on a train."""
    result, start, possible = {}, None, set()
    for a, b in zip(route, route[1:]):
        here = {i for i, line in enumerate(LINES) if (a, b) in zip(line, line[1:]) or (b, a) in zip(line, line[1:])}
        if possible & here:
            possible &= here  # stay on the train as long as one line covers all stops
        else:
            start, possible = a, here
        result[start] = NAMES[min(possible)]
    return result
