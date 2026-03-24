import requests
from flask import Flask, redirect, url_for, request, render_template
app = Flask(__name__)


def get_weather_data(lan, lon):
    url = (f"https://api.open-meteo.com/v1/forecast?latitude={lan}&longitude={lon}&daily="
           f"temperature_2m_min,temperature_2m_max,relative_humidity_2m_max,relative_humidity_2m_min")
    response = requests.get(url)
    if response.status_code == 200:
        print("Request Succeed - Weather Data")
    else:
        print(f"Request Failed - Weather Data. Status Code - {response.status_code}")
        redirect(url_for('index'))
    data = response.json()
    my_data = get_my_weather_data(data)
    return my_data
    
def get_my_weather_data(data):
    my_data = {}
    my_data["temp_night"] = data['daily']["temperature_2m_min"]
    my_data["temp_day"] = data['daily']["temperature_2m_max"]
    my_data["humidity_night"] = data['daily']["relative_humidity_2m_min"]
    my_data["humidity_day"] = data['daily']["relative_humidity_2m_max"]
    return my_data

def get_coordinates(city_name):
    results_limit = 1
    API_key = "477738d4af75ec1f5794dc68d95377ce"
    url = f"https://api.openweathermap.org/geo/1.0/direct?q={city_name}&limit={results_limit}&appid={API_key}"
    response = requests.get(url)
    if response.status_code == 200:
        print("Request Succeed - Location Coordinates")
    else:
        print(f"Request Failed - Location Coordinates. Status Code - {response.status_code}")
        redirect(url_for('index'))
    try:
        data = response.json()[0]
    except:
        print(f"Invalid city name, no data was found. City name - {city_name}")
        return None
    return data["lat"], data["lon"], data["local_names"]["en"], data["country"]

def arrange_data(my_data):
    sun_img_url = "https://openclipart.org/image/2000px/22012"
    items = []
    for i in range(7):
        dct_element = {"image": sun_img_url, "info1": "Day Temp - " + str(my_data["temp_day"][i]) + "°C",
                       "info2": "Night Temp - " + str(my_data["temp_night"][i]) + "°C",
                       "info3": "Day Humidity - " + str(my_data["humidity_day"][i]) + "%",
                       "info4": "Night Humidity - " + str(my_data["humidity_night"][i]) + "%"}
        items.append(dct_element)
    return items

@app.route('/weather', methods=['POST', 'GET'])
def client_request():
    if request.method == 'POST':
        city_name = request.form["city_name"]
        try:
            lat, lon, city, country = get_coordinates(city_name)
        except:
            return redirect(url_for('request_failed', city=city_name))
        my_data = get_weather_data(lat, lon)
        sun_img_url = "https://openclipart.org/image/2000px/22012"
        # data = [{"image": sun_img_url, "info1": "Day Temp - " + str(my_data["temp_day"]) + "°C", "info2": "Hi"}]
        data = arrange_data(my_data)
        return render_template("weather.html", items=data, city=city, country=country)
    pass

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/request_failed/<city>')
def request_failed(city):
    return render_template("request_failed.html", city_name=city)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=80, debug=True)
