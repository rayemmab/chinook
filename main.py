from database import SessionLocal, initialiser_base
import questions as q


def afficher(titre: str, resultat) -> None:
    """j'affiche un titre puis le résultat, ligne par ligne si c'est une liste"""
    print(f"\n=== {titre} ===")
    if isinstance(resultat, list):
        for element in resultat:
            print(" ", element)
        print(f"  ({len(resultat)} résultat(s))")
    else:
        print(" ", resultat)


def main() -> None:
    initialiser_base()

    # la session est fermée automatiquement à la sortie du bloc with
    with SessionLocal() as session:
        afficher("1. artistes (a-z)", [a.name for a in q.q1_artistes_alphabetique(session)])
        afficher("2. artistes commençant par A", [a.name for a in q.q2_artistes_commencant_par_a(session)])
        afficher("3. 10 morceaux les plus longs (min)", q.q3_morceaux_les_plus_longs(session))
        afficher("4. nombre de morceaux par genre", q.q4_morceaux_par_genre(session))
        afficher("5. durée moyenne d'un morceau (min)", q.q5_duree_moyenne(session))
        afficher("6. albums de Queen", [a.title for a in q.q6_albums_de_queen(session)])
        afficher("7. top 10 artistes par nombre d'albums", q.q7_artistes_avec_le_plus_albums(session))
        afficher("8. 5 albums les plus longs (min)", q.q8_albums_les_plus_longs(session))
        afficher("9. nombre de morceaux d'Iron Maiden", q.q9_nombre_morceaux_iron_maiden(session))
        afficher("10. morceaux de la playlist Brazilian Music", q.q10_morceaux_brazilian_music(session))
        afficher("11. top 5 genres par revenu", q.q11_genres_qui_rapportent_le_plus(session))
        afficher("12. top 5 artistes par revenu", q.q12_artistes_qui_rapportent_le_plus(session))


# je lance main uniquement si le fichier est exécuté directement, pas importé
if __name__ == "__main__":
    main()
