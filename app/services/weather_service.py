import random
from app.models.weather import WeatherResponse


async def get_random_weather() -> WeatherResponse:
    condition = random.choice(["rain", "sunshine"])

    if condition == "rain":
        precipitation = random.randint(40, 95)
        temperature = random.randint(55, 72)
        humidity = random.randint(70, 95)
        descriptions = [
            "Light rain expected",
            "Moderate rainfall throughout the day",
            "Scattered showers likely",
            "Rainy with overcast skies"
        ]
    else:
        precipitation = random.randint(0, 20)
        temperature = random.randint(70, 92)
        humidity = random.randint(30, 60)
        descriptions = [
            "Clear skies and sunny",
            "Bright sunshine all day",
            "Warm and pleasant weather",
            "Sunny with light breeze"
        ]

    description = random.choice(descriptions)

    return WeatherResponse(
        condition=condition,
        precipitation=precipitation,
        temperature=temperature,
        humidity=humidity,
        description=description
    )
