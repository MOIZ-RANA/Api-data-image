import requests
import pandas as pd
from datetime import datetime
import os
from dotenv import load_dotenv

cities=["Multan","Lahore", "Islamabad","Peshawar","Karachi","Quetta","Hyderabad","Faisalabad"]
records=[]
load_dotenv()
api_key=os.getenv("WEATHER_API_KEY")

for city in cities:
    params={
        "key": api_key,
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

