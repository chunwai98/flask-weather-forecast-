from api import WeatherAPI
from flask import Flask, render_template, request


app = Flask(__name__)
@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        city = request.form.get('city')
        if city:
            weather=WeatherAPI(city).get_weather_data()
        return render_template('weather.html',weather=weather)
    return render_template("home.html")

if __name__ == '__main__':
    app.run(debug=True)