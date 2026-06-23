import requests
import pandas as pd
from datetime import datetime
cities=["Multan","Lahore", "Islamabad","Peshawar","Karachi","Quetta","Hyderabad","Faisalabad"]
records=[]
for city in cities:
    params={
        "key": "b91949b8a95b4b52bf7130520262404",
        "q": city
    }

    r=requests.get("https://api.weatherapi.com/v1/current.json", params)
    data=r.json()
    row={
        "city":data["location"]["name"],
        "temprature":data["current"]["temp_c"],
        "humidity":data["current"]["humidity"]
    }
    records.append(row)
df = pd.DataFrame(records)

df["timestamp"] = datetime.now()

print(df)
df.to_csv("weather_data.csv", index=False)

