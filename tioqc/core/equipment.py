from enum import Enum

class EquipmentType(Enum):
    POWER_TRANSFORMER = "power_transformer"
    DISTRIBUTION_TRANSFORMER = "distribution_transformer"
    REACTOR = "reactor"
    OLTC = "oltc"