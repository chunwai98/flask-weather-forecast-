from geopy.geocoders import Nominatim
import time

class GetCoordinate:
    def __init__(self,city):
        self.city = city
        self.lat = None
        self.long = None
        
    def result(self)->list:
        time.sleep(1)
        geolocator = Nominatim(user_agent="weather_app")
        try:
            location = geolocator.geocode(self.city)
            if location:
                print(f'City: {self.city}')
                print(f"Address: {location.address}")
                print(f"Latitude: {location.latitude}")
                print(f"Longitude: {location.longitude}")
                self.lat = location.latitude
                self.long = location.longitude
                return [self.lat, self.long]
            else:
                print(f'Could not find coordinates for {self.city}')
                return None
        except Exception as e:
            print(f'Error: {e}')
            return None