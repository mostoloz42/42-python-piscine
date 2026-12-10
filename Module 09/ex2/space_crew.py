from enum import Enum
from datetime import datetime
from pydantic import BaseModel, Field, model_validator


class Rank(Enum):
    CADET = "Cadet"
    OFFICER = "Officer"
    LIEUTENANT = "Lieutenant"
    CAPTAIN = "Captain"
    COMMANDER = "Commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1, le=10000)

    @model_validator(mode='after')
    def validate_data(self) -> "SpaceMission":
        if (not self.mission_id.startswith("M")):
            raise ValueError("Mission ID must start with 'M'")
        has_captain: bool = False
        exp_count: int = 0
        for i in self.crew:
            if (i.years_experience > 5):
                exp_count += 1
            if (i.rank in [Rank.CAPTAIN, Rank.COMMANDER]):
                has_captain = True
            if (not i.is_active):
                raise ValueError("All crew members must be active")
        if (not has_captain):
            raise ValueError("Must have at least one Commander or Captain")
        if (self.duration_days > 365 and exp_count < (len(self.crew) / 2)):
            raise ValueError("Long missions need 50% experienced crew")
        return self


def show_data(mission: SpaceMission) -> None:
    print(f"Mission: {mission.mission_name}")
    print(f"ID: {mission.mission_id}")
    print(f"Destination: {mission.destination}")
    print(f"Duration: {mission.duration_days} days")
    print(f"Budget: {mission.budget_millions}M €")
    print(f"Crew Size: {len(mission.crew)}")
    print("Crew members:")
    for i in mission.crew:
        print(f"- {i.name} ({i.rank.value}) - {i.specialization}")


if __name__ == "__main__":
    print("Space Mission Crew Validation")
    try:
        print("=========================================")
        print("Valid mission created:")
        crew_list1: list[CrewMember] = [CrewMember(member_id='CM001',
                                                   name='Sarah Williams',
                                                   rank='Captain',
                                                   age=43,
                                                   specialization='Command',
                                                   years_experience=19,
                                                   is_active=True),
                                        CrewMember(member_id='CM002',
                                                   name='James Hernandez',
                                                   rank='Captain',
                                                   age=43,
                                                   specialization='Pilot',
                                                   years_experience=30,
                                                   is_active=True),
                                        CrewMember(member_id='CM003',
                                                   name='Anna Jones',
                                                   rank='Cadet',
                                                   age=35,
                                                   specialization='Comms',
                                                   years_experience=15,
                                                   is_active=True),
                                        CrewMember(member_id='CM004',
                                                   name='David Smith',
                                                   rank='Commander',
                                                   age=27,
                                                   specialization='Security',
                                                   years_experience=15,
                                                   is_active=True),
                                        CrewMember(member_id='CM005',
                                                   name='Maria Jones',
                                                   rank='Cadet',
                                                   age=55,
                                                   specialization='Research',
                                                   years_experience=30,
                                                   is_active=True)
                                        ]

        spm1: SpaceMission = SpaceMission(mission_id='M2024_TITAN',
                                          mission_name='Solar Research',
                                          destination='Solar Observatory',
                                          launch_date='2024-03-30T00:00:00',
                                          duration_days=451,
                                          crew=crew_list1,
                                          mission_status='planned',
                                          budget_millions=2208.1)
        show_data(spm1)

        print("\n=========================================")
        print("Expected validation error")

        crew_list2: list[CrewMember] = [CrewMember(member_id='CM001',
                                                   name='Sarah Williams',
                                                   rank='Captain',
                                                   age=43,
                                                   specialization='Command',
                                                   years_experience=19,
                                                   is_active=True),
                                        CrewMember(member_id='CM002',
                                                   name='James Hernandez',
                                                   rank='Captain',
                                                   age=43,
                                                   specialization='Pilot',
                                                   years_experience=16,
                                                   is_active=True),
                                        CrewMember(member_id='CM003',
                                                   name='Anna Jones',
                                                   rank='Cadet',
                                                   age=35,
                                                   specialization='Comms',
                                                   years_experience=1,
                                                   is_active=True),
                                        CrewMember(member_id='CM004',
                                                   name='David Smith',
                                                   rank='Commander',
                                                   age=27,
                                                   specialization='Security',
                                                   years_experience=1,
                                                   is_active=True),
                                        CrewMember(member_id='CM005',
                                                   name='Maria Jones',
                                                   rank='Cadet',
                                                   age=55,
                                                   specialization='Research',
                                                   years_experience=1,
                                                   is_active=True)
                                        ]

        spm2: SpaceMission = SpaceMission(mission_id='M2024_TITAN',
                                          mission_name='Solar Research',
                                          destination='Solar Observatory',
                                          launch_date='2024-03-30T00:00:00',
                                          duration_days=451,
                                          crew=crew_list2,
                                          mission_status='planned',
                                          budget_millions=2208.1)
        show_data(spm2)

    except ValueError as e:
        print(e)
        exit(1)
