"""Extraction d'informations et calcul d'un score de correspondance."""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field

CONTRATS = {
    "alternance": ["alternance", "alternant", "apprenti", "apprentissage", "contrat pro"],
    "stage": ["stage", "stagiaire", "internship", "intern "],
    "cdi": ["cdi", "contrat a duree indeterminee"],
    "cdd": ["cdd", "contrat a duree determinee"],
}

TELETRAVAIL = ["teletravail", "hybride", "remote", "a distance"]


def normaliser(texte: str) -> str:
    """Met en minuscules et retire les accents pour comparer plus simplement."""
    texte = unicodedata.normalize("NFD", texte.lower())
    return "".join(c for c in texte if unicodedata.category(c) != "Mn")


@dataclass
class Offre:
    fichier: str
    titre: str
    contrat: str
    teletravail: bool
    competences_trouvees: list[str] = field(default_factory=list)
    competences_manquantes: list[str] = field(default_factory=list)
    score: int = 0


def detecter_contrat(texte_norm: str) -> str:
    for contrat, mots in CONTRATS.items():
        if any(re.search(r"\b" + re.escape(m.strip()) + r"\b", texte_norm) for m in mots):
            return contrat
    return "inconnu"


def chercher_competences(texte_norm: str, competences: list[str]) -> list[str]:
    trouvees = []
    for comp in competences:
        motif = r"(?<![a-z0-9])" + re.escape(normaliser(comp)) + r"(?![a-z0-9])"
        if re.search(motif, texte_norm):
            trouvees.append(comp)
    return trouvees


def analyser(fichier: str, texte: str, profil: dict) -> Offre:
    """Analyse une offre et calcule un score sur 100."""
    lignes = [l.strip() for l in texte.splitlines() if l.strip()]
    titre = lignes[0] if lignes else fichier
    norm = normaliser(texte)

    contrat = detecter_contrat(norm)
    teletravail = any(m in norm for m in TELETRAVAIL)

    voulues = profil.get("competences", [])
    trouvees = chercher_competences(norm, voulues)
    a_apprendre = chercher_competences(norm, profil.get("a_apprendre", []))

    score = 0
    if voulues:
        score += round(60 * len(trouvees) / len(voulues))
    if contrat in profil.get("contrats", []):
        score += 30
    if teletravail and profil.get("teletravail_bonus", True):
        score += 10
    for mot in profil.get("exclure", []):
        if normaliser(mot) in norm:
            score = 0
            break

    return Offre(
        fichier=fichier,
        titre=titre,
        contrat=contrat,
        teletravail=teletravail,
        competences_trouvees=trouvees,
        competences_manquantes=a_apprendre,
        score=min(score, 100),
    )
