import pandas as pd
import requests
import matplotlib.pyplot as plt


def main():
    city_name = input("Введите название города: ").capitalize()
    start_date = "1984-02-19"
    end_date = "1984-02-21"
    payload = {"limit": 20, "where": f'place_name:"{city_name}" and country_code:"RU"'}
    data_set = "geonames-postal-code@public/records"
    url = f'https://data.opendatasoft.com/api/explore/v2.1/catalog/datasets/{data_set}'
    response = requests.get(url, params=payload)
    response.raise_for_status()
    info = response.json()
    if info['total_count'] == 0:
        print("Город не найден")
        exit()
    latitude = info['results'][0]['latitude']
    longitude = info['results'][0]['longitude']
    meteo_url = "https://archive-api.open-meteo.com/v1/era5"
    payload_meteo = {"latitude":latitude, "longitude":longitude, "start_date":start_date, "end_date":end_date, "hourly":"temperature_2m"}
    meteo_response = requests.get(meteo_url, params=payload_meteo)
    meteo_response.raise_for_status()
    meteo_info = meteo_response.json()
    tempеrature_date = meteo_info['hourly']['time']
    temperature_value = meteo_info['hourly']['temperature_2m']
    dataframe = pd.DataFrame(list(zip(tempеrature_date, temperature_value)), columns=['date', 'temp'])
    dataframe['date'] = pd.to_datetime(dataframe['date'])
    plt.plot(dataframe['date'], dataframe['temp'])
    plt.xlabel('Даты')
    plt.ylabel('Температуры (°C)')
    plt.title(f'График температуры в {city_name}')
    plt.show()


if __name__ == '__main__':
    main()