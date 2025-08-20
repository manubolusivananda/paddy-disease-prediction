"""
Simple rule-based recommendations (replace with agronomy expert rules later).
"""

# Remedy rules
REMEDIES = {
    "Healthy": "No action required. Maintain balanced NPK and proper irrigation.",
    "Bacterial Blight": "Use copper-based bactericides as per label; avoid overhead irrigation; remove infected residues.",
    "Blast": "Apply triazole/strobilurin fungicides early; avoid excess nitrogen; improve spacing for airflow.",
    "Brown Spot": "Apply balanced fertilizer with zinc; improve drainage; consider propiconazole if severe.",
}


def recommend(label: str) -> str:
    """
    Return a recommendation string based on the predicted disease label.
    """
    return REMEDIES.get(
        label, "Consult local extension officer for diagnosis and treatment."
    )

