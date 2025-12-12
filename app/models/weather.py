from pydantic import BaseModel


class WeatherResponse(BaseModel):
    condition: str
    precipitation: int
    temperature: int
    humidity: int
    description: str
