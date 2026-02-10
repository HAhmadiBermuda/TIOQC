from core.equipment import EquipmentType

TABLE_1 = {
    EquipmentType.POWER_TRANSFORMER: [
        "water_content",
        "acidity",
        "bdv",
        "ddf",
        "ift"
    ],

    EquipmentType.DISTRIBUTION_TRANSFORMER: [
        "water_content",
        "acidity",
        "bdv"
    ],

    EquipmentType.REACTOR: [
        "water_content",
        "acidity"
    ],

    EquipmentType.OLTC: [
        "water_content",
        "acidity",
        "bdv",
        "colour"
    ]
}