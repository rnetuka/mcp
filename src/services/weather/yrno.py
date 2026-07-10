import datetime
import requests


def get_coordinates_by_city(city_name):
    """Converts a city name into latitude and longitude using OpenStreetMap's Nominatim API."""
    geocode_url = 'https://nominatim.openstreetmap.org/search'

    # Nominatim also strictly requires a custom User-Agent to avoid 403 errors
    headers = {'User-Agent': 'MyWeatherApp/1.0 (contact: rnetuka@ibm.com)'}

    params = {'q': city_name, 'format': 'json', 'limit': 1}

    try:
        response = requests.get(geocode_url, params=params, headers=headers)
        response.raise_for_status()
        data = response.json()

        if data:
            lat = float(data[0]['lat'])
            lon = float(data[0]['lon'])
            return lat, lon
        else:
            print(f"Could not find coordinates for city: '{city_name}'")
            return None, None

    except requests.exceptions.RequestException as e:
        print(f'Geocoding failed: {e}')
        return None, None


def get_weather_conditions(location: str) -> str:
    """Fetches coordinates for a city name and then pulls today's Yr.no forecast."""
    # Step 1: Translate City Name -> Coordinates
    lat, lon = get_coordinates_by_city(location)

    if lat is None or lon is None:
        return  '{}'

    # Step 2: Query Yr.no API with the coordinates
    # We truncate coordinates to 4 decimal places as recommended by Yr.no for better caching performance
    weather_url = f'https://api.met.no/weatherapi/locationforecast/2.0/compact?lat={round(lat, 4)}&lon={round(lon, 4)}'

    headers = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36'}

    result = '['

    try:
        response = requests.get(weather_url, headers=headers)
        response.raise_for_status()
        weather_data = response.json()

        today_str = datetime.date.today().isoformat()

        timeseries = weather_data['properties']['timeseries']
        for period in timeseries:
            time_str = period['time']

            # Filter for today's date entries
            if time_str.startswith(today_str):
                display_time = time_str.split('T')[1][:5]

                instant_details = period['data']['instant']['details']
                temp = instant_details.get('air_temperature')

                next_hour = period['data'].get('next_1_hours')
                rain = (
                    next_hour['details'].get('precipitation_amount')
                    if next_hour
                    else 0.0
                )
                condition = (
                    next_hour['summary'].get('symbol_code')
                    if next_hour
                    else 'N/A'
                )

                result += '{\n'
                result += f'  time: "{display_time} UTC",\n'
                result += f'  temperature: "{temp}°C",\n'
                result += f'  rain: "{rain}mm",\n'
                result += f'  condition: "{condition}"\n'
                result += '},\n'
        result += ']'
        return result

    except requests.exceptions.RequestException as ex:
        print(f'An error occurred fetching weather data: {ex}')
        return '{}'
