"""Sous-titres FR et EN de « Composite no Jutsu », épisode 1, minutés d'après les textes incrustés (au quart de seconde)."""
import pathlib
ICI = pathlib.Path(__file__).parent
L = [
 (1.50, 3.50, "C’est juste un petit plombage, non ?", "It’s just a small filling, right?"),
 (9.25, 10.00, "Byakugan !", "Byakugan!"),
 (12.00, 13.25, "Tout se passe comme prévu.", "All according to plan."),
 (21.00, 21.75, "Shimatta !", "Shimatta!"),
 (22.25, 24.25, "Elle se déshydrate vite… la digue !", "It’s dehydrating fast… rubber dam!"),
 (24.50, 25.50, "Technique d’invocation !", "Summoning Jutsu!"),
 (29.25, 31.25, "Manœuvre tridimensionnelle : ligature !", "3D maneuver: ligature!"),
 (36.00, 37.50, "Doton : le mur palatin !", "Earth Style: palatal wall!"),
 (43.75, 45.70, "Impossible… il stratifie en trois couches !", "Impossible… he’s layering in three shades!"),
 (45.75, 47.20, "Tu es déjà morte.", "You are already dead."),
 (47.25, 48.50, "Kamehameha !", "Kamehameha!"),
 (49.50, 52.25, "Maintenant, le plus difficile : le halo incisif.", "Now the hardest part: the incisal halo."),
 (54.00, 54.70, "Espèce de… !", "You little…!"),
 (54.75, 57.45, "Le halo ne se pose pas. Il se dépose.", "A halo isn’t placed. It settles."),
 (57.50, 58.95, "Bankai ! La danse du pinceau.", "Bankai! Dance of the brush."),
 (59.00, 61.20, "Souffle du composite, première forme.", "Composite Breathing, First Form."),
 (61.25, 62.75, "Extension du territoire !", "Domain Expansion!"),
 (64.75, 66.50, "Ora ora ora ora !", "Ora ora ora ora!"),
 (72.00, 73.00, "Victoire !", "Yes!"),
 (73.50, 75.25, "On ne pourrait pas faire un peu plus blanc ?", "Could you make it a bit whiter?"),
 (78.00, 80.50, "Tout le monde, prêtez-moi votre force !", "Everyone, lend me your power!"),
 (80.75, 84.00, "Abonnez-vous : il reste des dents à combattre !", "Follow me: there are more teeth to fight!"),
]
def t(s):
    ms = round(s * 1000)
    return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"
for col, nom in ((2, "fr"), (3, "en")):
    (ICI / f"composite-no-jutsu-ep1.{nom}.srt").write_text(
        "\n".join(f"{i}\n{t(x[0])} --> {t(x[1])}\n{x[col]}\n" for i, x in enumerate(L, 1)), encoding="utf-8")
assert all(a[1] <= b[0] and a[0] < a[1] for a, b in zip(L, L[1:]))
