from enum import Enum
from datetime import datetime
from pydantic import BaseModel, Field, model_validator


class ContactType(Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str | None = Field(default=None, max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode="after")
    def validate_data(self) -> "AlienContact":
        err: str = ""
        verified: bool = self.is_verified
        enough_wit: bool = self. witness_count > 3
        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with 'AC'")
        if (self.contact_type == ContactType.PHYSICAL and not verified):
            raise ValueError("Physical contact must be verified")
        if (self.contact_type == ContactType.TELEPATHIC and not enough_wit):
            err = "Telepathic contact requires at least 3 witnesses"
            raise ValueError(err)
        if (self.signal_strength > 7 and not self.message_received):
            err = "Strong signals (> 7.0) should include received messages"
            raise ValueError(err)
        return (self)


def show_info(contact: AlienContact) -> None:
    print(f"ID: {contact.contact_id}")
    print(f"Type: {contact.contact_type.value}")
    print(f"Location: {contact.location}")
    print(f"Signal: {contact.signal_strength}/10")
    print(f"Duration: {contact.duration_minutes} minutes")
    print(f"Witnesses: {contact.witness_count}")
    if (contact.message_received):
        print(f"Message: '{contact.message_received}'")


if __name__ == "__main__":
    print("Alien Contact Log Validation")
    try:
        print("======================================")
        print("Valid contact report:")
        msg: str = "Greetings from Zeta Reticuli"
        ac1: AlienContact = AlienContact(contact_id='AC_2024_001',
                                         timestamp='2024-01-20T00:00:00',
                                         location='Atacama Desert, Chile',
                                         contact_type=ContactType.RADIO,
                                         signal_strength=9.6,
                                         duration_minutes=99,
                                         witness_count=11,
                                         message_received=msg,
                                         is_verified=False)
        show_info(ac1)

        print("\n======================================")
        print("Expected validation error:")
        ac2: AlienContact = AlienContact(contact_id='AC_2024_001',
                                         timestamp='2024-01-20T00:00:00',
                                         location='Atacama Desert, Chile',
                                         contact_type=ContactType.PHYSICAL,
                                         signal_strength=9.6,
                                         duration_minutes=99,
                                         witness_count=11,
                                         is_verified=False)
        show_info(ac2)

    except Exception as e:
        print(e)
        exit(1)
