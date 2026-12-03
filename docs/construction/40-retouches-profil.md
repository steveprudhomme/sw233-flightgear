# 40 · Affiner les zones annotées

[English](../en/construction/40-retouches-profil.md) · Français

**Public :** personne qui vérifie le profil du modèle.
**But :** retrouver les six zones signalées sur la superposition et comprendre les retouches.
**Prérequis :** consulter l’[état alpha.7](39-nez-verriere.md) et le dessin A12 du manuel, page PDF 20.

## Suivre les retouches

Le dessus du capot monte localement de 0,035 m. Le dessous du nez descend dans la zone entourée.
La correction diminue avant le premier appui du patin pour éviter une intersection.
Le bombement central du vitrage passe de 0,018 à 0,065 m près de l’avant de l’aile.
Il revient progressivement à 0,018 m vers l’arrière de l’aile. Les bords du vitrage gardent leur raccord.
Ces hauteurs sont des estimations visuelles du modèle, pas des cotes constructeur.

Le ventre descend aussi de 0,02 à 0,04 m dans les trois zones de la seconde annotation.
La jonction derrière le patin rejoint mieux la ligne noire. Les positions du patin et des roues restent inchangées.
La peinture couvre désormais la coque abaissée. Le contrôle du paquet refuse une surface dépassant cette couverture.

## Comparer au dessin

1. Ouvrir le [comparatif précédent](../images/lot62/a12-profile-fr.png).
2. Suivre le dessus puis le dessous du nez.
3. Observer le raccord entre la verrière et l’aile.
4. Suivre le ventre derrière le patin et la roue.

![Superposition alpha.8 : contours du capot, du vitrage central et du ventre rapprochés du dessin noir A12.](../images/lot63/a12-profile-fr.png)

*Figure 1 — Même échelle, même rotation et mêmes centres de roues qu’en alpha.7. Le dessin n’a pas été étiré.*

Pour refaire la comparaison :

```powershell
python -m tools.manual_overlay --scan docs/images/lot57/manual-a12.png --output build/comparaison-retouches
```

Le résultat doit conserver les repères 1 et 2 sur les roues.
Le [rapport de calage](../images/lot63/registration.json) donne les empreintes et une incertitude de pointage estimée à 0,036 m.

## Vérifier le candidat

![Candidat alpha.8 dans FlightGear avec la verrière fermée et les occupants visibles.](../images/lot63/crew-confirmed-0.jpg)

*Figure 2 — Vue native en perspective ; comparer les détails de profil avec la figure 1.*

![Même candidat avec la verrière ouverte pour inspecter les raccords et les cadres.](../images/lot63/crew-confirmed-100.jpg)

*Figure 3 — Ouverture imposée pour inspection ; aucune autorisation d’ouverture en vol n’est démontrée.*

Les 122 tests locaux passent, dont la reconstruction du tutoriel, la fermeture de la coque et les contrôles au sol.
Les 14 contrôles natifs de verrière passent dans FlightGear 2024.1.7. La séance créée est fermée.
Le [rapport natif](../images/lot63/crew-confirmed.json) identifie le paquet testé.

## Limites

La silhouette complète reste soumise à validation visuelle. Le calage A12 ne remplace pas des mesures sur l’appareil.
Les reflets, la livrée et les dimensions de la poignée restent à revoir.
La hauteur constructeur et l’origine absolue ne sont pas encore entièrement réconciliées.

**Version de travail :** 0.1.0-alpha.8 ; aucune nouvelle publication officielle.
Essai avec un lecteur débutant et audit d’accessibilité du document publié : non réalisés.
