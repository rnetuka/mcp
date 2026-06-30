from aiohttp import ClientSession

async def get_today_weather_by_city(location):
    with open('../../../resources/accuweather.apikey') as file:
        base_url = 'http://dataservice.accuweather.com'
        api_key = file.read()

        async with ClientSession() as session:
            async with session.get(f'{base_url}/locations/v1/cities/search', params= {'apikey': api_key, 'q': location}) as response:
                if response.status != 200:
                    raise Exception(f'Error fetching location data: {response.status}')

                locations = await response.json()

                if not locations or len(locations) == 0:
                    raise Exception('Location not found')

            location_key = locations[0]["Key"]
            current_data = None

            async with session.get(f'{base_url}/currentconditions/v1/{location_key}', params={'apikey': api_key, 'details': 'true'}) as response:
                current_conditions = await response.json()
                if current_conditions and len(current_conditions) > 0:
                    current = current_conditions[0]
                    current_data = {
                        'temperature': {
                            'value': current['Temperature']['Metric']['Value'],
                            'unit': current['Temperature']['Metric']['Unit']
                        },
                        'weather_text': current['WeatherText'],
                        'relative_humidity': current.get('RelativeHumidity'),
                        'precipitation': current.get('HasPrecipitation', False),
                        'observation_time': current['LocalObservationDateTime']
                    }
                else:
                    current_data = 'No current conditions available'

            return {
                'location': locations[0]['LocalizedName'],
                'location_key': location_key,
                'country': locations[0]['Country']['LocalizedName'],
                'current_conditions': current_data
            }