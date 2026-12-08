"""Constantes del proyecto: rutas, ítems del Big Five y su dirección."""

from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
DATOS_CRUDOS = RAIZ / "data" / "raw"
DATOS_PROCESADOS = RAIZ / "data" / "processed"
FIGURAS = RAIZ / "figures"

RASGOS = {
    "E": "Extraversión",
    "N": "Neuroticismo",
    "A": "Amabilidad",
    "C": "Responsabilidad",
    "O": "Apertura",
}

# Los 50 ítems del IPIP Big Five de Open Psychometrics (E1..E10, N1..N10, ...).
ITEMS_BIG5 = [f"{r}{i}" for r in RASGOS for i in range(1, 11)]

# Ítems redactados en sentido contrario al rasgo (codebook de BIG5.zip).
# Se revisa contra el codebook en el bloque 1.
INVERSOS_BIG5 = [
    "E2", "E4", "E6", "E8", "E10",
    "N2", "N4",
    "A1", "A3", "A5", "A7",
    "C2", "C4", "C6", "C8",
    "O2", "O4", "O6",
]

LIKERT_MIN, LIKERT_MAX = 1, 5          # Open Psychometrics
LIKERT_MAX_SAPA = 6                    # SAPA usa una escala de 1 a 6

# Texto de los ítems en español (traducción propia del codebook de BIG5).
ITEMS_ES = {
    "E1": "Soy el alma de la fiesta.",
    "E2": "No hablo mucho.",
    "E3": "Me siento cómodo con la gente.",
    "E4": "Me mantengo en segundo plano.",
    "E5": "Inicio conversaciones.",
    "E6": "Tengo poco que decir.",
    "E7": "Hablo con mucha gente distinta en las fiestas.",
    "E8": "No me gusta llamar la atención.",
    "E9": "No me molesta ser el centro de atención.",
    "E10": "Soy callado con los desconocidos.",
    "N1": "Me estreso con facilidad.",
    "N2": "Estoy relajado la mayor parte del tiempo.",
    "N3": "Me preocupo por las cosas.",
    "N4": "Rara vez me siento triste.",
    "N5": "Me altero con facilidad.",
    "N6": "Me molesto con facilidad.",
    "N7": "Cambio mucho de humor.",
    "N8": "Tengo cambios de ánimo frecuentes.",
    "N9": "Me irrito con facilidad.",
    "N10": "A menudo me siento triste.",
    "A1": "Me preocupan poco los demás.",
    "A2": "Me interesa la gente.",
    "A3": "Insulto a la gente.",
    "A4": "Me identifico con lo que sienten los demás.",
    "A5": "No me interesan los problemas de otros.",
    "A6": "Tengo un corazón blando.",
    "A7": "En realidad no me interesan los demás.",
    "A8": "Me doy tiempo para los demás.",
    "A9": "Siento las emociones de los demás.",
    "A10": "Hago que la gente se sienta a gusto.",
    "C1": "Siempre estoy preparado.",
    "C2": "Dejo mis cosas tiradas.",
    "C3": "Pongo atención a los detalles.",
    "C4": "Hago un desastre de las cosas.",
    "C5": "Hago mis pendientes de inmediato.",
    "C6": "Suelo olvidar regresar las cosas a su lugar.",
    "C7": "Me gusta el orden.",
    "C8": "Evado mis responsabilidades.",
    "C9": "Sigo un horario.",
    "C10": "Soy exigente en mi trabajo.",
    "O1": "Tengo un vocabulario amplio.",
    "O2": "Me cuesta entender ideas abstractas.",
    "O3": "Tengo una imaginación viva.",
    "O4": "No me interesan las ideas abstractas.",
    "O5": "Tengo ideas excelentes.",
    "O6": "No tengo buena imaginación.",
    "O7": "Entiendo las cosas rápido.",
    "O8": "Uso palabras difíciles.",
    "O9": "Dedico tiempo a reflexionar.",
    "O10": "Estoy lleno de ideas.",
}
