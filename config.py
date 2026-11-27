# config.py - Configuración de máquinas y alias de SCR Vending SAS

MACHINE_MAP = {
    "A01": "Hato Grande",
    "A02": "Parques de la Estación",
    "A03": "Serralta",
    "A04": "Caminos 2",
    "A05": "El Rocío",
    "A06": "Amazilia",
    "A07": "Batará",
    "A08": "Centro Cultural (IMCTC)",
    "A09": "Altamorada",
    "A10": "Naranjo 3",
    "A11": "Hospital 1",
    "A12": "Universidad de Cundinamarca (UDEC)",
    "B001": "Café",
    "B002": "Coworking (Spaces)",
    "B003": "Los Pinos",
    "B004": "Los Olivos",
    "B005": "Hospital 2",
    "B006": "El Álamo",
}

# Variaciones de nombres (la búsqueda ignora tildes, mayúsculas y tolera errores de escritura)
LOCATION_ALIASES = {
    # A01 - Hato Grande
    "hato grande": "A01",
    "hatogrande": "A01",
    "hato": "A01",
    "ato grande": "A01",

    # A02 - Parques de la Estación
    "parques de la estacion": "A02",
    "parque de la estacion": "A02",
    "parques estacion": "A02",
    "estacion": "A02",
    "la estacion": "A02",
    "parques": "A02",

    # A03 - Serralta
    "serralta": "A03",
    "serra alta": "A03",
    "seralta": "A03",

    # A04 - Caminos 2
    "caminos 2": "A04",
    "caminos ii": "A04",
    "caminos dos": "A04",
    "caminos2": "A04",
    "caminos": "A04",
    "camino 2": "A04",

    # A05 - El Rocío
    "el rocio": "A05",
    "rocio": "A05",
    "del rocio": "A05",

    # A06 - Amazilia
    "amazilia": "A06",
    "amasilia": "A06",
    "amazilla": "A06",

    # A07 - Batará
    "batara": "A07",
    "vatara": "A07",
    "batarra": "A07",

    # A08 - Centro Cultural
    "centro cultural": "A08",
    "imctc": "A08",
    "cultural": "A08",
    "cultura": "A08",
    "casa de la cultura": "A08",

    # A09 - Altamorada
    "altamorada": "A09",
    "alta morada": "A09",
    "altmorada": "A09",

    # A10 - Naranjo 3
    "naranjo 3": "A10",
    "naranjos 3": "A10",
    "naranjo tres": "A10",
    "naranjo3": "A10",
    "naranjo": "A10",
    "naranjos": "A10",

    # A11 - Hospital 1
    "hospital 1": "A11",
    "hospital uno": "A11",
    "hospital1": "A11",
    "hospital": "A11",

    # A12 - Universidad de Cundinamarca
    "u cundinamarca": "A12",
    "universidad de cundinamarca": "A12",
    "universidad cundinamarca": "A12",
    "udec": "A12",
    "cundinamarca": "A12",
    "universidad": "A12",

    # B001 - Café
    "cafe": "B001",
    "cafeteria": "B001",
    "el cafe": "B001",

    # B002 - Coworking
    "coworking": "B002",
    "co working": "B002",
    "spaces": "B002",
    "space": "B002",

    # B003 - Los Pinos
    "los pinos": "B003",
    "pinos": "B003",
    "pino": "B003",

    # B004 - Los Olivos
    "los olivos": "B004",
    "olivos": "B004",
    "olivo": "B004",
    "el olivo": "B004",

    # B005 - Hospital 2
    "hospital 2": "B005",
    "hospital dos": "B005",
    "hospital2": "B005",

    # B006 - El Álamo
    "el alamo": "B006",
    "alamo": "B006",
    "alamos": "B006",
}

# Palabras clave que derivan automáticamente al área administrativa y silencian el bot
BYPASS_BOT_KEYWORDS = [
    "factura",
    "facturacion",
    "proveedor",
    "proveedores",
    "contabilidad",
    "cotizacion",
    "rut",
    "camara de comercio",
    "arriendo",
    "administrativo",
    "administracion",
    "gerencia",
    "pauta",
    "publicidad",
]
