from tri_offres.analyse import analyser, detecter_contrat, normaliser

PROFIL = {
    "competences": ["Python", "SQL", "API REST", "LLM"],
    "a_apprendre": ["Power BI"],
    "contrats": ["alternance"],
    "exclure": ["permis C"],
}


def test_normaliser_retire_les_accents():
    assert normaliser("Télétravail Hybride") == "teletravail hybride"


def test_detecter_contrat():
    assert detecter_contrat("contrat d'apprentissage de 12 mois") == "alternance"
    assert detecter_contrat("stage de 6 mois") == "stage"
    assert detecter_contrat("poste en cdi") == "cdi"
    assert detecter_contrat("rien de precis") == "inconnu"


def test_score_alternance_complete():
    texte = "Alternant IA\nalternance hybride, Python, SQL, API REST et LLM"
    o = analyser("a.txt", texte, PROFIL)
    assert o.contrat == "alternance"
    assert o.teletravail
    assert o.score == 100


def test_competence_a_apprendre_detectee():
    o = analyser("b.txt", "Stage data\nstage, SQL et Power BI", PROFIL)
    assert o.competences_manquantes == ["Power BI"]
    assert o.score == 15


def test_mot_exclu_met_le_score_a_zero():
    o = analyser("c.txt", "Alternance Python\nalternance, permis C exigé", PROFIL)
    assert o.score == 0


def test_python_ne_matche_pas_un_autre_mot():
    o = analyser("d.txt", "Offre\npythonista recherché", PROFIL)
    assert "Python" not in o.competences_trouvees
