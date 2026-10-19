from datetime import datetime
import requests
import os

def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def get_city_weather(city):
    url=f"https://wttr.in/{city}?format=3"
    response= requests.get(url, timeout=10)
    response.raise_for_status() #this will raise an exception if the request failed
    return response.text

def get_user_city():
     return "Banglore"
#tools=[{} , {} , {} ]

TOOLS=[
     {
           "type" : "function",
           "function" : {
                  "name" : "get_current_time",
                  "description" : "returns the current date and time as a formatted string.",
                  "parameters" : 
                  {
                        "type" : "object",
                        "properties" : {}
                  },
           },
     },

      {
            "type" : "function",
            "function" : {
                   "name" : "get_city_weather",
                   "description" : "returns the current weather for a given city",
                   "parameters" : {
                          "type" : "object",
                           "properties" : {
                                  "city" : {
                                        "type" : "string",
                                        "description" : "city to get weather for.",
                                  }
                           },
                           "required" : ["city"]
                   },
            },
      },
      {
             "type" : "function",
             "function" : {
                    "name" : "get_user_city",
                    "description" : "returns the city of the user.use this city when the user does not provide a city for weather.",
                    "parameters" : {
                           "type" : "object",
                            "properties" : {}
                    },
             },
      },
]

function_name_to_function_map = {
        "get_current_time" : get_current_time,
        "get_city_weather" : get_city_weather,
        "get_user_city" : get_user_city,
}