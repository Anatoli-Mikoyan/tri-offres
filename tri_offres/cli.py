"""Point d'entrée en ligne de commande."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

from .analyse import Offre, analyser


def charger_profil(chemin: Path) -> dict:
    with chemin.open(encoding="utf-8") as f:
        return json.load(f)


def lire_offres(dossier: Path) -> list[tuple[str, str]]:
    fichiers = sorted(p for p in dossier.iterdir() if p.suffix in {".txt", ".md"})
    return [(p.name, p.read_text(encoding="utf-8")) for p in fichiers]


def ecrire_csv(offres: list[Offre], chemin: Path) -> None:
    with chemin.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["score", "titre", "contrat", "teletravail", "competences", "a_apprendre", "fichier"])
        for o in offres:
            w.writerow([
                o.score, o.titre, o.contrat, "oui" if o.teletravail else "non",
                ", ".join(o.competences_trouvees), ", ".join(o.competences_manquantes), o.fichier,
            ])


def rapport_markdown(offres: list[Offre]) -> str:
    lignes = ["# Offres triées", "", "| Score | Offre | Contrat | Compétences en commun |", "|---|---|---|---|"]
    for o in offres:
        lignes.append(f"| {o.score} | {o.titre} | {o.contrat} | {', '.join(o.competences_trouvees) or '-'} |")
    return "\n".join(lignes) + "\n"


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Trie un dossier d'offres d'emploi selon un profil.")
    p.add_argument("dossier", type=Path, help="dossier contenant les offres (.txt ou .md)")
    p.add_argument("--profil", type=Path, default=Path("profil.json"))
    p.add_argument("--csv", type=Path, default=None, help="fichier CSV de sortie")
    p.add_argument("--min", type=int, default=0, help="score minimum à afficher")
    args = p.parse_args(argv)

    if not args.dossier.is_dir():
        print(f"Dossier introuvable : {args.dossier}", file=sys.stderr)
        return 1

    profil = charger_profil(args.profil)
    offres = [analyser(nom, texte, profil) for nom, texte in lire_offres(args.dossier)]
    offres = sorted((o for o in offres if o.score >= args.min), key=lambda o: o.score, reverse=True)

    print(rapport_markdown(offres))
    if args.csv:
        ecrire_csv(offres, args.csv)
        print(f"CSV écrit : {args.csv}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
