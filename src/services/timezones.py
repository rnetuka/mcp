import datetime

from geopy.geocoders import Nominatim
from timezonefinder import TimezoneFinder
from zoneinfo import ZoneInfo


def get_local_time(city: str) -> dict:
    geolocator = Nominatim(user_agent='MyTimeApp/1.0')
    location = geolocator.geocode(city)

    if not location:
        raise Exception(f'Unable to find location: {city}')

    tf = TimezoneFinder()
    timezone_name = tf.timezone_at(lat=location.latitude, lng=location.longitude)

    if not timezone_name:
        raise Exception(f'Unable to determine timezone for: {city}')

    tz = ZoneInfo(timezone_name)
    local_time = datetime.datetime.now(tz)

    return {
        'city': city,
        'timezone': timezone_name,
        'local_time': local_time.strftime('%Y-%m-%d %H:%M:%S'),
        'utc_offset': local_time.strftime('%z')
    }


if __name__ == '__main__':
    print(get_local_time('San Francisco'))
