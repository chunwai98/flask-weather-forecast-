import os
from dotenv import load_dotenv
import requests
from get_coordinate import GetCoordinate
load_dotenv()

class WeatherAPI:
    def __init__(self, city):
        self.api_key =os.getenv("api_key")
        self.url = "https://api.openweathermap.org/data/2.5/weather"
        self.city=city


    # def get_coordinates(self)->list:
    #     time.sleep(1)
    #     geolocator = Nominatim(user_agent="weather_app")
    #     try:
    #         location = geolocator.geocode(self.city)
    #         if location:
    #             print(f'City: {self.city}')
    #             print(f"Address: {location.address}")
    #             print(f"Latitude: {location.latitude}")
    #             print(f"Longitude: {location.longitude}")
    #             self.lat = location.latitude
    #             self.long = location.longitude
    #             return [self.lat, self.long]
    #         else:
    #             print(f'Could not find coordinates for {self.city}')
    #             return None
    #     except Exception as e:
    #         print(f'Error: {e}')
    #         return None

    def get_weather_data(self):
        get_coordinate=GetCoordinate(city=self.city)
        result=get_coordinate.result()
        print(result)
        if len(result)==1:
            print("Invalid city")
        else:
            self.lat=result[0]
            self.long=result[1]
            parameters = {
                "lat": self.lat,
                "lon": self.long,
                "cnt": 4,
                "appid": self.api_key,
                "units": "metric"  # Added for standardized units
            }

            try:
                response = requests.get(url=self.url, params=parameters)
                response.raise_for_status()
                weather_data = response.json()
                try:
                    result_weather_data=weather_data["weather"][0]["main"]
                    print(result_weather_data)
                    
                    return result_weather_data
                except Exception as e:
                    print(f"Fail to get data from json: {e}")

            except requests.exceptions.RequestException as e:
                print(f'Error fetching weather data: {e}')
                return None
            except (KeyError, IndexError) as e:
                print(f'Error parsing weather data: {e}')
                return None

