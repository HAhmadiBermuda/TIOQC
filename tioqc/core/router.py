from ..standards.iec60422_table3 import TABLE_3
from ..standards.iec60422_table5 import TABLE_5

from .states import OperatingState

class IEC60422Router:

    @staticmethod
    def get_table(equipment_type, operating_state):
        if operating_state == OperatingState.BEFORE_ENERGIZATION:
            return TABLE_3[equipment_type]

        if operating_state == OperatingState.IN_SERVICE:
            return TABLE_5[equipment_type]

        raise ValueError("Invalid operating state")