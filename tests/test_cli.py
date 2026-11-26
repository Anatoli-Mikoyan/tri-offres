from pathlib import Path

from tri_offres.cli import main

RACINE = Path(__file__).resolve().parent.parent


def test_cli_genere_un_csv(tmp_path, capsys):
    sortie = tmp_path / "offres.csv"
    code = main([str(RACINE / "exemples" / "offres"), "--profil", str(RACINE / "profil.json"), "--csv", str(sortie)])
    assert code == 0
    contenu = sortie.read_text(encoding="utf-8").splitlines()
    assert contenu[0].startswith("score;titre")
    assert len(contenu) == 4
    assert "Alternant Développeur Automatisation IA" in contenu[1]


def test_cli_dossier_absent(capsys):
    assert main(["dossier_qui_n_existe_pas"]) == 1
