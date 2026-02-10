from ..core.equipment import EquipmentType

# IEC 60422 - Table 5
# In-service condition assessment (Power Transformers)

TABLE_5 = {

    EquipmentType.POWER_TRANSFORMER: {

        # ---------------- Electrical / Dielectric ----------------

        "breakdown_voltage": {
            "unit": "kV",
            "normal": (60, 9999),
            "attention": (40, 60),
            "action": (0, 40)
        },

        "dielectric_dissipation_90": {
            "unit": "tanδ",
            "normal": (0, 0.005),
            "attention": (0.005, 0.01),
            "action": (0.01, 9999)
        },

        "volume_resistivity_90": {
            "unit": "GΩ·m",
            "normal": (10, 9999),
            "attention": (1, 10),
            "action": (0, 1)
        },

        # ---------------- Moisture ----------------

        "water_content": {
            "unit": "ppm",
            "normal": (0, 25),
            "attention": (25, 40),
            "action": (40, 9999)
        },

        "water_saturation": {
            "unit": "%",
            "normal": (0, 20),
            "attention": (20, 30),
            "action": (30, 9999)
        },

        # ---------------- Acidity / Ageing ----------------

        "acidity": {
            "unit": "mgKOH/g",
            "normal": (0, 0.15),
            "attention": (0.15, 0.3),
            "action": (0.3, 9999)
        },

        "interfacial_tension": {
            "unit": "mN/m",
            "normal": (40, 9999),
            "attention": (25, 40),
            "action": (0, 25)
        },

        "colour": {
            "unit": "ASTM",
            "normal": (0, 1.5),
            "attention": (1.5, 2.5),
            "action": (2.5, 9999)
        },

        "sediments": {
            "unit": "%",
            "normal": (0, 0.01),
            "attention": (0.01, 0.05),
            "action": (0.05, 9999)
        },

        # ---------------- Oxidation / Sludge ----------------

        "oxidation_stability_sludge": {
            "unit": "%",
            "normal": (0, 0.3),
            "attention": (0.3, 0.8),
            "action": (0.8, 9999)
        },

        "oxidation_stability_acidity": {
            "unit": "mgKOH/g",
            "normal": (0, 0.4),
            "attention": (0.4, 1.2),
            "action": (1.2, 9999)
        },

        # ---------------- Visual ----------------

        "appearance": {
            "unit": "grade",
            # 0=clear, 1=slightly hazy, 2=hazy, 3=dark
            "normal": (0, 1),
            "attention": (1, 2),
            "action": (2, 9999)
        },

        # ---------------- Safety / HSE ----------------

        "flash_point": {
            "unit": "°C",
            "normal": (135, 9999),
            "attention": (120, 135),
            "action": (0, 120)
        },

        "pcbs": {
            "unit": "ppm",
            "normal": (0, 2),
            "attention": (2, 10),
            "action": (10, 9999)
        },

        "pca": {
            "unit": "ppm",
            "normal": (0, 3),
            "attention": (3, 10),
            "action": (10, 9999)
        },

        # ---------------- Additives / Corrosion ----------------

        "passivator_content": {
            "unit": "mg/kg",
            "normal": (0.2, 0.4),
            "attention": (0.1, 0.2),
            "action": (0, 0.1)
        },

        "corrosive_sulphur": {
            "unit": "boolean",
            "normal": (0, 0),     # False
            "attention": (1, 1),  # True
            "action": (1, 1)
        },

        "dbds": {
            "unit": "mg/kg",
            "normal": (0, 5),
            "attention": (5, 20),
            "action": (20, 9999)
        },

        # ---------------- Gas related (IEC 60599 link) ----------------

        "total_dissolved_gas": {
            "unit": "ppm",
            "normal": (0, 720),
            "attention": (720, 1920),
            "action": (1920, 999999)
        },

        "hydrogen": {
            "unit": "ppm",
            "normal": (0, 100),
            "attention": (100, 700),
            "action": (700, 999999)
        },

        "acetylene": {
            "unit": "ppm",
            "normal": (0, 1),
            "attention": (1, 35),
            "action": (35, 999999)
        }
    }
}