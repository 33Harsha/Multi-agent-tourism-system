import requests
from typing import Optional, Dict
from thefuzz import fuzz

def get_coordinates(place_name: str) -> Optional[Dict[str, float]]:
    """
    Fetches latitude and longitude for a given place name using Nominatim API.
    Returns None if the place is not found or the match is poor.
    """
    try:
        url = "https://nominatim.openstreetmap.org/search"
        params = {"q": place_name, "format": "json", "limit": 1, "addressdetails": 1}
        headers = {"User-Agent": "InkleAIInternAssignment/1.0"}
        response = requests.get(url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()
        if not data:
            return None

        top_result = data[0]
        display_name = top_result.get('display_name', '')

        
        
        if place_name.lower() not in display_name.lower():
            return None

        
        address = top_result.get('address', {})
        if not any(key in address for key in ['city', 'town', 'village', 'hamlet']):
            return None

        return {"lat": float(top_result["lat"]), "lon": float(top_result["lon"])}
    except Exception:
        return None

def get_weather(place_name: str) -> str:
    """
    Child Agent 1: Checks current weather for a specific location.
    """
    coords = get_coordinates(place_name)
    if not coords:
        raise ValueError("Location not found")

    try:
        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": coords["lat"],
            "longitude": coords["lon"],
            "current": "temperature_2m,precipitation_probability",
            "forecast_days": 1
        }
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        temp = data.get("current", {}).get("temperature_2m")
        precip = data.get("current", {}).get("precipitation_probability")
        if temp is not None and precip is not None:
            return f"In {place_name} it's currently {temp}°C with a chance of {precip}% to rain."
        return "Error: Could not retrieve complete weather data."
    except Exception as e:
        return f"Error: Network error while fetching weather - {e}"

def get_tourist_places(place_name: str) -> str:
    """
    Child Agent 2: Suggests up to 5 tourist attractions near the location.
    """
    coords = get_coordinates(place_name)
    if not coords:
        raise ValueError("Location not found")

    try:
        url = "https://overpass-api.de/api/interpreter"
        query = f"""[out:json];(
            node["tourism"="museum"](around:5000,{coords['lat']},{coords['lon']});
            node["tourism"="artwork"](around:5000,{coords['lat']},{coords['lon']});
            node["tourism"="attraction"](around:2000,{coords['lat']},{coords['lon']});
        );out 5;"""
        headers = {"User-Agent": "InkleAIInternAssignment/1.0"}
        response = requests.get(url, params={'data': query}, headers=headers, timeout=30)
        response.raise_for_status()
        data = response.json()
        places = [element.get("tags", {}).get("name") for element in data.get("elements", [])]
        places = [name for name in places if name]
        if not places:
            return f"I couldn't find specific tourist attractions for {place_name}."
        places_list = "\n- ".join(places[:5])
        return f"In {place_name} these are the places you can go:\n- {places_list}"
    except requests.exceptions.Timeout:
        return "The places API took too long to respond. Please try again later."
    except Exception as e:
        return f"I am unable to fetch the places at the moment."