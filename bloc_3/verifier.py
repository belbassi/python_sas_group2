"""Vérifie un challenge.

Utilisation :
  python verifier.py mon_fichier.py      # vérifie un fichier
  python verifier.py --all               # vérifie tous les fichiers connus du dossier
  python verifier.py --gui               # ouvre l'interface graphique
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

# Programme avec input() : (saisies, textes attendus dans l'affichage)
# Fonction : ("appel", valeur attendue)
CAS: dict[str, list[tuple[Any, Any]]] = {
    "se_presenter": [
        (["Lina", "22"], ["Lina", "22"]),
        (["Omar", "35"], ["Omar", "35"]),
        (["Sara", "18"], ["Sara", "18"]),
    ],
    "distance_entre_deux_points": [
        (["0", "0", "3", "4"], ["5.00"]),
        (["2", "2", "2", "2"], ["0.00"]),
        (["-1", "0.5", "2", "4.5"], ["5.00"]),
        (["1", "1", "4", "5"], ["5.00"]),
    ],
    "ticket_de_caisse": [
        (["Cahier", "12.5", "3", "10"], ["37.50", "3.75", "33.75"]),
        (["Stylo", "4", "1", "0"], ["4.00", "0.00"]),
        (["Livre", "100", "2", "20"], ["200.00", "40.00", "160.00"]),
    ],
    "course_en_taxi": [
        (["10", "14"], ["10.00"]),
        (["10", "19"], ["10.00"]),
        (["10", "20"], ["15.00"]),
        (["10", "5"], ["15.00"]),
        (["10", "6"], ["10.00"]),
        (["10", "7"], ["10.00"]),
        (["0", "12"], ["0.00"]),
        (["-5", "10"], ["erreur"]),
        (["10", "24"], ["erreur"]),
        (["10", "-1"], ["erreur"]),
    ],
    "signe_d_un_produit": [
        (["-3", "4"], ["négatif"]),
        (["-3", "-4"], ["positif"]),
        (["0", "5"], ["nul"]),
        (["2", "6"], ["positif"]),
        (["0", "0"], ["nul"]),
    ],
    "mention_d_une_note": [
        (["10"], ["passable"]),
        (["9.99"], ["non admis"]),
        (["12"], ["assez bien"]),
        (["14"], ["bien"]),
        (["16"], ["très bien"]),
        (["0"], ["non admis"]),
        (["20"], ["très bien"]),
        (["21"], ["invalide"]),
        (["-1"], ["invalide"]),
    ],
    "somme_de_1_a_n": [
        (["5"], ["15"]),
        (["0"], ["0"]),
        (["1"], ["1"]),
        (["100"], ["5050"]),
    ],
    "table_de_multiplication": [
        (["3"], ["3 x 1 = 3", "3 x 10 = 30"]),
        (["7"], ["7 x 8 = 56"]),
        (["1"], ["1 x 1 = 1", "1 x 10 = 10"]),
        (["9"], ["9 x 9 = 81"]),
    ],
    "le_nombre_mystere": [
        (["50", "20", "37"], ["trop grand", "trop petit", "3 essais"]),
        (["37"], ["1 essai"]),
    ],
    "le_taxi_en_fonction": [
        ("prix_course(10, 19)", 10),
        ("prix_course(10, 20)", 15),
        ("prix_course(10, 5)", 15),
        ("prix_course(10, 6)", 10),
        ("prix_course(10, 7)", 10),
        ("prix_course(0, 12)", 0),
    ],
    "renvoyer_deux_valeurs": [
        ("calculation(12, 5)", (17, 7)),
        ("calculation(5, 12)", (17, -7)),
        ("calculation(0, 0)", (0, 0)),
        ("calculation(-2, 3)", (1, -5)),
    ],
    "factorielle_et_carre_parfait": [
        ("factorielle(5)", 120),
        ("factorielle(0)", 1),
        ("factorielle(1)", 1),
        ("factorielle(6)", 720),
        ("est_carre_parfait(49)", True),
        ("est_carre_parfait(50)", False),
        ("est_carre_parfait(0)", True),
        ("est_carre_parfait(1)", True),
        ("est_carre_parfait(2)", False),
    ],
    "inverser_un_texte": [
        ("inverser('Salam')", "malaS"),
        ("inverser('')", ""),
        ("inverser('a')", "a"),
        ("inverser('radar')", "radar"),
        ("inverser('Python')", "nohtyP"),
    ],
    "controler_un_code": [
        ("code_valide('ENAA-024')", True),
        ("code_valide(' enaa-024 ')", True),
        ("code_valide('ENAA-24')", False),
        ("code_valide('ENAA-0A4')", False),
        ("code_valide('SIMP-024')", False),
        ("code_valide('ENAA-000')", True),
        ("code_valide('ENAA-1234')", False),
        ("code_valide('enaa-999')", True),
    ],
    "les_notes_au_dessus_de_la_moyenne": [
        ("au_dessus_moyenne([12, 4, 14, 11, 18, 13, 7, 10, 5, 9, 15, 8, 14, 16])", [12, 14, 18, 13, 15, 14, 16]),
        ("moyenne([10, 20])", 15),
        ("au_dessus_moyenne([8, 8])", []),
        ("moyenne([0, 10])", 5),
        ("au_dessus_moyenne([1, 2, 3])", [3]),
    ],
    "compter_une_valeur": [
        ("compter(23, [7, 23, 5, 23, 7, 19, 23, 12, 29])", 3),
        ("compter(7, [7, 23, 5, 23, 7, 19, 23, 12, 29])", 2),
        ("compter(99, [7, 23])", 0),
        ("compter(1, [])", 0),
        ("compter(5, [5, 5, 5])", 3),
    ],
    "chercher_une_position": [
        ("rechercheElement(7, [7, 23, 5, 23])", 0),
        ("rechercheElement(23, [7, 23, 5, 23])", 1),
        ("rechercheElement(99, [7, 23, 5, 23])", None),
        ("rechercheElement(5, [])", None),
        ("rechercheElement(3, [1, 2, 3])", 2),
    ],
    "nettoyer_des_mesures": [
        ("controler([12, None, -3, 25, 18, 'STOP', 30])", ([0, 4], [12, 18])),
        ("controler(['STOP', 5])", ([], [])),
        ("controler([0, 19, 20, -1])", ([0, 1], [0, 19])),
        ("controler([])", ([], [])),
    ],
    "bonus_mots_communs": [
        ("mots_communs('Le langage Python est très populaire', 'Python est un langage puissant')", ["langage", "python", "est"]),
        ("mots_communs('Oui oui', 'OUI')", ["oui"]),
        ("mots_communs('Bonjour le monde', 'salut monde')", ["monde"]),
        ("mots_communs('a b c', 'd e f')", []),
    ],
    "separer_un_stock": [
        ("separer(['Stylo', 25, 'Classeur', 100, 'Crayon', 12, 'Surligneur', 40, 'Feutre', 5])", (["Classeur", "Crayon", "Feutre", "Stylo", "Surligneur"], [100, 40, 25, 12, 5])),
        ("separer(['A', 1, 'B', 2])", (["A", "B"], [2, 1])),
    ],
    "nettoyer_une_liste_d_inscrits": [
        ("nettoyer_inscrits(inscrits)", (["lina@example.com", "nora@example.com", "omar@example.com"], ["", "nora.example.com", None])),
        ("nettoyer_inscrits([])", ([], [])),
    ],
    "admis_et_non_admis": [
        ("repartir({'Nora': 10.0, 'Malak': 8.7, 'Manal': 20.0})", ({"Nora": 10.0, "Manal": 20.0}, {"Malak": 8.7})),
        ("repartir({})", ({}, {})),
        ("repartir({'A': 9.99, 'B': 10})", ({"B": 10}, {"A": 9.99})),
    ],
    "classement_d_une_classe": [
        ("[e['nom'] for e in classement(eleves)]", ["Lina", "Nora", "Amine"]),
        ("nombre_admis(eleves)", 2),
    ],
    "trier_un_stock": [
        ("list(trier_stock({'Stylo': 25, 'Cahier': 10, 'Gomme': 8, 'Règle': 10}))", ["Gomme", "Cahier", "Règle", "Stylo"]),
        ("list(trier_stock({'A': 1}))", ["A"]),
    ],
    "lire_et_corriger_du_code": [
        ("moyenne([10, 20])", 15),
        ("moyenne([8])", 8),
        ("produit([2, 5])", 10),
        ("produit([7])", 7),
        ("moyenne([2, 4, 6])", 4),
        ("produit([1, 2, 3, 4])", 24),
    ],
    "cinq_fonctions": [
        ("tarif_bus(11)", 4),
        ("tarif_bus(12)", 6),
        ("tarif_bus(18)", 8),
        ("tarif_bus(65)", 5),
        ("tarif_bus(-1)", None),
        ("somme_pairs(10)", 30),
        ("somme_pairs(1)", 0),
        ("nb_voyelles('Beni Mellal')", 4),
        ("nb_voyelles('')", 0),
        ("indice_max([4, 9, 2, 9])", 1),
        ("indice_max([-5, -2])", 1),
        ("indice_max([])", None),
        ("a_commander({'Stylo': 25, 'Cahier': 4, 'Gomme': 10}, 10)", {"Cahier": 4}),
        ("a_commander({}, 5)", {}),
    ],
    "commandes": [
        ("chercher_commande(commandes, 3)['client']", "Nora"),
        ("chercher_commande(commandes, 99)", None),
        ("[c['id'] for c in trier_par_montant(commandes)][:3]", [3, 6, 1]),
        ("problemes(commandes[3])", ["montant négatif"]),
        ("total_par_statut(commandes)", {"payée": 930, "en attente": 400, "annulée": 120}),
    ],
    "rapport_texte": [
        ([], ["Lina : OK", "Nora : À vérifier", "Fin du rapport"]),
    ],
    "sauvegarder_des_commandes": [
        ("charger('fichier_absent.json')", []),
        ("(sauvegarder('essai.json', commandes), charger('essai.json'))[1]", [{"client": "Lina", "montant": 250}, {"client": "Hélène", "montant": 480}]),
        ("'Hélène' in open('essai.json', encoding='utf-8').read()", True),
    ],
    "bonus_rassembler_des_fichiers": [
        ([], ["Jour 1 : OK\nJour 2 : OK"]),
    ],
    "une_saisie_qui_ne_casse_pas": [
        (["10", "20"], ["15.00"]),
        (["abc", "20"], ["erreur"]),
        (["-5", "10"], ["erreur"]),
        (["0", "20"], ["10.00"]),
    ],
    "trier_des_fiches": [
        ("len(trier_fiches(fiches)[0])", 2),
        ("trier_fiches(fiches)[1]", ["fiche 2 : nom vide", "fiche 3 : âge non numérique", "fiche 4 : âge hors limites"]),
    ],
}


@dataclass
class Resultat:
    nom: str
    ok: bool
    attendu: Any
    obtenu: str


def lancer(arguments: list[str], saisie: str, dossier: Path) -> subprocess.CompletedProcess[str]:
    environnement = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    return subprocess.run(
        [sys.executable, *arguments],
        input=saisie,
        cwd=dossier,
        env=environnement,
        capture_output=True,
        encoding="utf-8",
        timeout=10,
    )


def _normaliser_texte(texte: str) -> str:
    return " ".join(texte.replace("\r\n", "\n").strip().lower().split())


def _evaluer(expression: str, chemin: Path) -> tuple[bool, str]:
    # On importe le module étudiant dans un sous-processus isolé pour éviter
    # les effets de bord (input au chargement, état global, etc.).
    code = (
        f"from {chemin.stem} import *\n"
        f"import json\n"
        f"print('__RESULT__=' + repr({expression}))\n"
    )
    r = lancer(["-c", code], "", chemin.parent)
    if r.returncode != 0:
        err = r.stderr.strip().split("\n")[-1] if r.stderr.strip() else "erreur d'exécution"
        return False, err
    # Récupère la dernière ligne marquée.
    for line in reversed(r.stdout.splitlines()):
        if line.startswith("__RESULT__="):
            return True, line[len("__RESULT__="):]
    # Fallback si l'étudiant a déjà printé quelque chose.
    sortie = r.stdout.strip().split("\n")
    return True, (sortie[-1] if sortie else "")


def tester(chemin: Path) -> tuple[bool, list[Resultat]]:
    if chemin.stem not in CAS:
        raise KeyError(f"Nom de fichier inconnu: {chemin.stem}")

    resultats: list[Resultat] = []
    tout_bon = True

    for entree, attendu in CAS[chemin.stem]:
        if isinstance(entree, list):
            # Cas programme interactif
            r = lancer([chemin.name], "\n".join(entree) + "\n", chemin.parent)
            affichage = r.stdout.lower()
            ok = r.returncode == 0 and all(str(texte).lower() in affichage for texte in attendu)
            nom = "saisies " + str(entree)
            obtenu = r.stdout.strip() if r.returncode == 0 else (r.stderr.strip().split("\n")[-1] if r.stderr.strip() else "erreur")
            # Cas spécial : si attendu contient une chaîne multi-lignes, on normalise.
            if not ok and r.returncode == 0 and len(attendu) == 1 and "\n" in str(attendu[0]):
                ok = _normaliser_texte(str(attendu[0])) in _normaliser_texte(r.stdout)
        else:
            # Cas fonction
            ok_exec, obtenu = _evaluer(entree, chemin)
            nom = str(entree)
            ok = False
            if ok_exec:
                try:
                    valeur = eval(obtenu, {"__builtins__": {}})
                    ok = valeur == attendu
                except Exception:
                    ok = False
            else:
                ok = False

        resultats.append(Resultat(nom=nom, ok=ok, attendu=attendu, obtenu=obtenu))
        tout_bon = tout_bon and ok

    return tout_bon, resultats


def afficher_resultats(chemin: Path, resultats: list[Resultat], tout_bon: bool) -> None:
    total = len(resultats)
    reussis = sum(1 for r in resultats if r.ok)
    print(f"\n== {chemin.name} ==")
    for r in resultats:
        statut = "OK    " if r.ok else "ERREUR"
        print(f"{statut} {r.nom}")
        if not r.ok:
            print(f"       attendu : {r.attendu}")
            print(f"       obtenu  : {r.obtenu}")
    print(f"Résultat: {reussis}/{total} test(s) réussi(s)")
    if tout_bon:
        print("✅ Tous les tests sont passés.")
    else:
        print("❌ Certains tests ont échoué.")


def fichiers_connus(dossier: Path) -> list[Path]:
    fichiers = []
    for nom in CAS.keys():
        p = dossier / f"{nom}.py"
        if p.exists():
            fichiers.append(p)
    return fichiers


def run_cli(args: argparse.Namespace) -> int:
    if args.all:
        dossier = Path(args.dossier).resolve()
        fichiers = fichiers_connus(dossier)
        if not fichiers:
            print("Aucun fichier connu trouvé dans", dossier)
            return 1
        global_ok = True
        resume: list[tuple[str, int, int]] = []
        for chemin in fichiers:
            ok, resultats = tester(chemin)
            afficher_resultats(chemin, resultats, ok)
            resume.append((chemin.name, sum(r.ok for r in resultats), len(resultats)))
            global_ok = global_ok and ok
        print("\n=== Résumé ===")
        for nom, okc, total in resume:
            marque = "✅" if okc == total else "❌"
            print(f"{marque} {nom}: {okc}/{total}")
        return 0 if global_ok else 2

    if not args.fichier:
        print("Utilisation : python verifier.py mon_fichier.py | --all | --gui")
        return 1

    chemin = Path(args.fichier).resolve()
    if not chemin.exists():
        print(f"Fichier introuvable : {chemin}")
        return 1
    if chemin.stem not in CAS:
        print("Nom de fichier inconnu. Noms possibles :", ", ".join(sorted(CAS.keys())))
        return 1

    ok, resultats = tester(chemin)
    afficher_resultats(chemin, resultats, ok)
    return 0 if ok else 2


# --------------------------- Interface graphique --------------------------- #

def lancer_gui(dossier_initial: Path) -> None:
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk

    root = tk.Tk()
    root.title("Vérificateur de challenges Python")
    root.geometry("980x680")
    root.minsize(860, 560)

    dossier_var = tk.StringVar(value=str(dossier_initial))
    fichier_var = tk.StringVar()
    status_var = tk.StringVar(value="Prêt. Choisis un fichier puis clique sur 'Tester'.")

    # --- Top frame
    top = ttk.Frame(root, padding=12)
    top.pack(fill="x")

    ttk.Label(top, text="Dossier :").grid(row=0, column=0, sticky="w")
    dossier_entry = ttk.Entry(top, textvariable=dossier_var, width=70)
    dossier_entry.grid(row=0, column=1, sticky="we", padx=6)
    top.columnconfigure(1, weight=1)

    def choisir_dossier() -> None:
        choisi = filedialog.askdirectory(initialdir=dossier_var.get() or str(dossier_initial))
        if choisi:
            dossier_var.set(choisi)
            rafraichir_fichiers()

    def choisir_fichier() -> None:
        choisi = filedialog.askopenfilename(
            initialdir=dossier_var.get() or str(dossier_initial),
            filetypes=[("Python files", "*.py"), ("All files", "*.*")],
        )
        if choisi:
            p = Path(choisi)
            dossier_var.set(str(p.parent))
            rafraichir_fichiers()
            fichier_var.set(p.name)

    ttk.Button(top, text="Parcourir dossier", command=choisir_dossier).grid(row=0, column=2, padx=4)
    ttk.Button(top, text="Parcourir fichier", command=choisir_fichier).grid(row=0, column=3, padx=4)

    ttk.Label(top, text="Fichier :").grid(row=1, column=0, sticky="w", pady=(10, 0))
    fichier_combo = ttk.Combobox(top, textvariable=fichier_var, state="readonly", width=50)
    fichier_combo.grid(row=1, column=1, sticky="w", padx=6, pady=(10, 0))

    def rafraichir_fichiers() -> None:
        dossier = Path(dossier_var.get())
        noms: list[str] = []
        if dossier.exists():
            for nom in sorted(CAS.keys()):
                p = dossier / f"{nom}.py"
                if p.exists():
                    noms.append(p.name)
            # ajouter aussi les autres .py du dossier (pratique)
            for p in sorted(dossier.glob("*.py")):
                if p.name not in noms and p.name != Path(__file__).name:
                    noms.append(p.name)
        fichier_combo["values"] = noms
        if noms and fichier_var.get() not in noms:
            fichier_var.set(noms[0])
        status_var.set(f"{len(noms)} fichier(s) détecté(s).")

    ttk.Button(top, text="Rafraîchir", command=rafraichir_fichiers).grid(row=1, column=2, padx=4, pady=(10, 0))

    # --- Middle: actions + summary
    mid = ttk.Frame(root, padding=(12, 0, 12, 0))
    mid.pack(fill="x")

    summary_var = tk.StringVar(value="Aucun test lancé.")
    summary_label = ttk.Label(mid, textvariable=summary_var, font=("TkDefaultFont", 10, "bold"))
    summary_label.pack(side="left", anchor="w")

    # --- Results table
    table_frame = ttk.Frame(root, padding=12)
    table_frame.pack(fill="both", expand=True)

    columns = ("statut", "test", "attendu", "obtenu")
    tree = ttk.Treeview(table_frame, columns=columns, show="headings")
    tree.heading("statut", text="Statut")
    tree.heading("test", text="Test")
    tree.heading("attendu", text="Attendu")
    tree.heading("obtenu", text="Obtenu")
    tree.column("statut", width=90, anchor="center")
    tree.column("test", width=280, anchor="w")
    tree.column("attendu", width=260, anchor="w")
    tree.column("obtenu", width=300, anchor="w")

    vsb = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
    hsb = ttk.Scrollbar(table_frame, orient="horizontal", command=tree.xview)
    tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

    tree.grid(row=0, column=0, sticky="nsew")
    vsb.grid(row=0, column=1, sticky="ns")
    hsb.grid(row=1, column=0, sticky="ew")
    table_frame.rowconfigure(0, weight=1)
    table_frame.columnconfigure(0, weight=1)

    # Tags de couleur
    tree.tag_configure("ok", background="#e8f7e8")
    tree.tag_configure("bad", background="#fdeaea")

    # --- Details
    details_frame = ttk.LabelFrame(root, text="Détails du test sélectionné", padding=10)
    details_frame.pack(fill="both", expand=False, padx=12, pady=(0, 12))
    details_text = tk.Text(details_frame, height=7, wrap="word")
    details_text.pack(fill="both", expand=True)
    details_text.configure(state="disabled")

    def set_details(text: str) -> None:
        details_text.configure(state="normal")
        details_text.delete("1.0", "end")
        details_text.insert("1.0", text)
        details_text.configure(state="disabled")

    def on_select(_event: object = None) -> None:
        sel = tree.selection()
        if not sel:
            return
        values = tree.item(sel[0], "values")
        if not values:
            return
        statut, nom, attendu, obtenu = values
        set_details(f"Statut: {statut}\nTest: {nom}\n\nAttendu:\n{attendu}\n\nObtenu:\n{obtenu}")

    tree.bind("<<TreeviewSelect>>", on_select)

    def vider_table() -> None:
        for item in tree.get_children():
            tree.delete(item)
        set_details("")

    def remplir_table(resultats: list[Resultat]) -> None:
        vider_table()
        for r in resultats:
            statut = "✅ OK" if r.ok else "❌ ERREUR"
            tree.insert(
                "",
                "end",
                values=(statut, r.nom, str(r.attendu), r.obtenu),
                tags=("ok" if r.ok else "bad",),
            )

    def lancer_test() -> None:
        nom = fichier_var.get().strip()
        if not nom:
            messagebox.showwarning("Aucun fichier", "Choisis un fichier à tester.")
            return
        chemin = Path(dossier_var.get()) / nom
        if not chemin.exists():
            messagebox.showerror("Introuvable", f"Fichier introuvable :\n{chemin}")
            return
        if chemin.stem not in CAS:
            messagebox.showwarning(
                "Fichier non pris en charge",
                "Ce fichier n'a pas de cas de test définis.\n\n"
                "Fichiers pris en charge :\n- " + "\n- ".join(sorted(CAS.keys())),
            )
            return

        status_var.set(f"Test en cours : {chemin.name} ...")
        root.update_idletasks()
        try:
            ok, resultats = tester(chemin)
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur pendant la vérification:\n{e}")
            status_var.set("Erreur pendant le test.")
            return

        remplir_table(resultats)
        total = len(resultats)
        reussis = sum(1 for r in resultats if r.ok)
        summary_var.set(f"{chemin.name} — {reussis}/{total} test(s) réussi(s)")
        if ok:
            status_var.set("✅ Tous les tests sont passés.")
        else:
            status_var.set("❌ Certains tests ont échoué. Sélectionne une ligne pour voir les détails.")

    def lancer_tous() -> None:
        dossier = Path(dossier_var.get())
        fichiers = fichiers_connus(dossier)
        if not fichiers:
            messagebox.showinfo("Aucun fichier", "Aucun fichier connu trouvé dans ce dossier.")
            return
        # Affiche un résumé global dans la table
        vider_table()
        total_global = 0
        ok_global = 0
        lignes: list[Resultat] = []
        for chemin in fichiers:
            try:
                ok, resultats = tester(chemin)
            except Exception as e:
                resultats = [Resultat(nom="exécution", ok=False, attendu="tests exécutables", obtenu=str(e))]
                ok = False
            t = len(resultats)
            r = sum(1 for x in resultats if x.ok)
            total_global += t
            ok_global += r
            lignes.append(Resultat(
                nom=chemin.name,
                ok=ok,
                attendu=f"{t}/{t} tests",
                obtenu=f"{r}/{t} tests réussis",
            ))
        # Reuse table for summary rows
        for r in lignes:
            statut = "✅ OK" if r.ok else "❌ ERREUR"
            tree.insert("", "end", values=(statut, r.nom, str(r.attendu), r.obtenu), tags=("ok" if r.ok else "bad",))
        summary_var.set(f"Tous les fichiers connus — {ok_global}/{total_global} test(s) réussi(s)")
        status_var.set("Résumé affiché. Double-clique un fichier dans la liste pour le tester en détail.")

    def on_double_click(_event: object = None) -> None:
        sel = tree.selection()
        if not sel:
            return
        values = tree.item(sel[0], "values")
        if not values:
            return
        # Si on est en mode résumé (2e colonne = nom de fichier .py), lancer ce fichier
        nom = str(values[1])
        if nom.endswith('.py') and (Path(dossier_var.get()) / nom).exists():
            fichier_var.set(nom)
            lancer_test()

    tree.bind("<Double-1>", on_double_click)

    # --- Action buttons
    actions = ttk.Frame(root, padding=(12, 0, 12, 8))
    actions.pack(fill="x")
    ttk.Button(actions, text="▶ Tester le fichier", command=lancer_test).pack(side="left")
    ttk.Button(actions, text="Tester tous les fichiers connus", command=lancer_tous).pack(side="left", padx=8)
    ttk.Button(actions, text="Quitter", command=root.destroy).pack(side="right")

    # --- Status bar
    status_bar = ttk.Label(root, textvariable=status_var, relief="sunken", anchor="w", padding=6)
    status_bar.pack(fill="x", side="bottom")

    rafraichir_fichiers()
    # Pré-sélectionne le fichier courant si pertinent
    candidats = list(fichier_combo["values"])
    for prefere in ("somme_de_1_a_n.py", "table_de_multiplication.py"):
        if prefere in candidats:
            fichier_var.set(prefere)
            break

    root.mainloop()


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Vérifie un challenge Python (CLI ou interface graphique).")
    p.add_argument("fichier", nargs="?", help="Fichier .py à vérifier")
    p.add_argument("--all", action="store_true", help="Vérifie tous les fichiers connus dans le dossier")
    p.add_argument("--gui", action="store_true", help="Ouvre l'interface graphique")
    p.add_argument("--dossier", default=".", help="Dossier contenant les fichiers (utilisé avec --all/--gui)")
    return p


if __name__ == "__main__":
    parser = build_parser()
    ns = parser.parse_args()
    if ns.gui or (not ns.fichier and not ns.all):
        # Par défaut, ouvrir la GUI si aucun argument fichier/--all n'est donné.
        # (Cela rend le fichier plus pratique à double-cliquer.)
        try:
            lancer_gui(Path(ns.dossier).resolve())
            raise SystemExit(0)
        except Exception as e:
            # Fallback CLI si tkinter indisponible (environnement sans affichage)
            if ns.gui:
                print(f"Impossible d'ouvrir l'interface graphique: {e}", file=sys.stderr)
                raise SystemExit(1)
            parser.print_help()
            raise SystemExit(1)
    raise SystemExit(run_cli(ns))
