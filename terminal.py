from api import WeatherAPI

city = input('Enter the City Name: ') #local debug
# Create an instance of WeatherAPI
weather = WeatherAPI(city)
# # Get coordinates (optional - get_weather_data will do this automatically if needed)
# coordinates = weather.get_coordinates()
# Get weather data
will_rain = weather.get_weather_data()

if will_rain is None:
    print("Failed to get weather data")
elif will_rain:
    print(f"It's going to rain in {city}!")
else:
    print(f"No rain expected in {city}")