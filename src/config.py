
from pathlib import Path

# Dossier principal
ROOT = Path(
    r"C:\Users\Expat-Electronic\Desktop\DIC 1\Traitement du signal\Projet matiere\PROJET_DEEPFAKE"
)

# Dossiers des données
DATA_DIR = ROOT / "datasets"
AUDIO_DIR = DATA_DIR / "audio"
PROCESSED_DIR = DATA_DIR / "processed"

# Dossiers des résultats
RESULTS_DIR = ROOT / "results"
FIGURES_DIR = RESULTS_DIR / "figures"
TABLES_DIR = RESULTS_DIR / "tables"

# Autres dossiers
SRC_DIR = ROOT / "src"
RAPPORT_DIR = ROOT / "rapport"

# Paramètres audio
SR = 16000
FRAME_LEN = 400
HOP_LEN = 160
