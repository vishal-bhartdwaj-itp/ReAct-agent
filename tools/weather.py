import random


def weather(city: str):
    temperature = random.randint(20, 40)

    return f"Current weather in {city} is {temperature}°C"