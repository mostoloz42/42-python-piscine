from pydantic import BaseModel, Field
from datetime import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: str | None = Field(default=None, max_length=500)


def show_info(station: SpaceStation) -> None:
    print(f"ID: {station.station_id}")
    print(f"Name: {station.name}")
    print(f"Crew: {station.crew_size} people")
    print(f"Power: {station.power_level}%")
    print(f"Oxygen: {station.oxygen_level}%")
    print("Status:", end=" ")
    if (station.is_operational):
        print("Operational")
    else:
        print("Non operational")
    print(f"Last maintenance: {station.last_maintenance}")
    if (station.notes):
        print(f"Notes: {station.notes}")


if __name__ == "__main__":
    print("Space Station Data Validation")
    try:
        print("=================================")
        print("Valid station created:")
        st1: SpaceStation = SpaceStation(station_id="OWV0928",
                                         name="The Stranger",
                                         crew_size=5,
                                         power_level=54.89,
                                         oxygen_level=21.5,
                                         last_maintenance="2023-08-24")
        show_info(st1)

        print("\n=================================")
        print("Expected validation error:")
        st2: SpaceStation = SpaceStation(station_id="a",
                                         name="",
                                         crew_size=2204,
                                         power_level=-54.89,
                                         oxygen_level=200,
                                         last_maintenance="20230824")
        show_info(st2)
    except ValueError as e:
        print(e)
