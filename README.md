# tri-offres

Petit outil en Python qui lit un dossier d'offres d'emploi et les classe selon un profil.

Je l'ai écrit pendant ma recherche d'alternance. Je recevais trop d'offres à lire une par une, alors je voulais un moyen rapide de repérer celles qui valent vraiment le coup.

## Ce qu'il fait

- détecte le type de contrat (alternance, stage, CDI, CDD)
- repère le télétravail ou l'hybride
- cherche les compétences de ton profil dans le texte de l'offre
- signale les outils que tu ne maîtrises pas encore
- calcule un score sur 100 et trie les offres
- exporte le résultat en CSV pour Excel

Aucune dépendance externe, seulement la bibliothèque standard de Python.

## Utilisation

```bash
python -m tri_offres exemples/offres --profil profil.json --csv resultat.csv
```

Résultat :

```
| Score | Offre                                    | Contrat    | Compétences en commun                       |
|-------|------------------------------------------|------------|---------------------------------------------|
| 78    | Alternant Développeur Automatisation IA  | alternance | Python, API REST, Git, LLM, automatisation  |
| 60    | Apprenti Data Engineer                   | alternance | Python, SQL, Git, Docker                    |
| 8     | Stage Data Analyst                       | stage      | SQL                                         |
```

Option `--min 50` pour ne garder que les offres au-dessus d'un score.

## Le profil

Tout se règle dans `profil.json` :

```json
{
  "competences": ["Python", "SQL", "API REST", "Git", "LLM"],
  "a_apprendre": ["Power BI", "Snowflake"],
  "contrats": ["alternance"],
  "teletravail_bonus": true,
  "exclure": ["bac+5 obligatoire"]
}
```

Le score se calcule ainsi : 60 points pour les compétences en commun, 30 si le contrat correspond, 10 pour le télétravail. Un mot de la liste `exclure` met le score à 0.

## Tests

```bash
pip install -r requirements-dev.txt
python -m pytest
```

Les tests tournent aussi automatiquement sur GitHub Actions à chaque push.

## Pistes pour la suite

- récupérer les offres directement depuis une API d'offres d'emploi
- faire résumer chaque offre en trois lignes par un LLM
- envoyer le top 5 du jour par mail
