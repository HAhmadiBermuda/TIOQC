from ..core.equipment import EquipmentType

TABLE_3 = {
    EquipmentType.POWER_TRANSFORMER: {
        "water_content": {
            "normal": (0, 20),
            "attention": (20, 30),
            "action": (30, 999)
        },
        "acidity": {
            "normal": (0, 0.1),
            "attention": (0.1, 0.2),
            "action": (0.2, 999)
        }
    }
}