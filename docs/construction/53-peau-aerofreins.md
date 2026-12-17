# 53 — Dégager les aérofreins de la peau d’aile

[English](../en/construction/53-peau-aerofreins.md)

**But :** vérifier les cassures des ailes et le mouvement des quatre aérofreins.
Un aérofrein est un panneau qui se déploie pour augmenter la résistance de l’air.
Le plan préalable est le commit `43fcfc9`. La correction prépare alpha.17.

## Conserver les cotes de J1

![Gros plans des deux cassures : dessin A1 noir, contour du modèle brun, repères rouges et marge graphique verte.](../images/lot79/overlay/wing-transitions-fr.png)

J1 place le début du rétrécissement à 135,5 pouces, soit 3,4417 m du centre.
Le modèle conserve cette station, les cordes de 60 et 30 pouces et le recul de 9 pouces.
La superposition A1 montre encore un écart longitudinal de 7,2 à 7,4 cm.
La marge graphique prudente vaut environ 8 cm dans chaque direction. Ce n’est pas une tolérance constructeur.
Un décalage latéral atteint aussi environ 8 cm du côté droit.
Ces gros plans ne prouvent donc pas un accord parfait.

Le dessin A1 sert à comparer les formes. Les cotes explicites de J1 gardent la priorité.
Déplacer la cassure pour suivre chaque pixel ferait perdre cette cote.
L’incidence absolue, le dièdre et le profil NACA restent à vérifier séparément.
Les ailerons séparés restent à construire.

## Corriger un enfoncement réel

Le contrôle du maillage alpha.16 trouve des aérofreins partiellement enfouis dans l’aile.
Les grandes faces de la peau relient seulement trois sections.
Elles ne suivent pas assez bien le vrillage entre ces sections.
Le vrillage est la variation d’angle du profil le long de l’aile.

Alpha.17 ajoute des sections intermédiaires, espacées de 0,25 m au maximum.
Les bords des aérofreins deviennent aussi des limites de section.
Les stations cotées restent en place. Cette correction ne change pas les paramètres de vol.

| Panneaux fermés | Plus petit dégagement avant | Plus petit dégagement après |
|---|---:|---:|
| Supérieurs, gauche et droite | −3,37 mm | +0,38 mm |
| Inférieurs, gauche et droite | −3,92 mm | +0,39 mm |

Une valeur négative signifie que le panneau entre dans la peau.
Le contrôle utilise 612 points par panneau et les deux diagonales possibles des faces à quatre coins.
Aucun point testé ne reste enfoui. Le dégagement maximal mesuré vaut 1,29 mm.
Cet échantillonnage ne prouve pas l’absence de toute collision continue.
Le petit dégagement est un choix visuel de maquette, pas une cote constructeur.

## Vérifier les panneaux dans FlightGear

1. Charger alpha.17.
2. Observer les deux panneaux supérieurs, aérofreins rentrés.
3. Sortir les aérofreins à mi-course.
4. Sortir complètement les aérofreins.
5. Comparer les panneaux supérieurs et inférieurs.
6. Rentrer les aérofreins.
7. Fermer FlightGear après le contrôle.

![Vue native des panneaux supérieurs fermés après affinage de la peau.](../images/lot79/native/upper-0.jpg)

![Même vue avec les deux panneaux supérieurs sortis.](../images/lot79/native/upper-1.jpg)

![Vue oblique du dessous éclairé avec les deux panneaux inférieurs sortis.](../images/lot79/native/lower-oblique-1.jpg)

Les panneaux gardent les stations J1 de 75,5 à 120 pouces.
Leur largeur vaut 5,5 pouces au-dessus et 4 pouces au-dessous.
A2 donne 85° ± 5° au-dessus et 75° ± 5° au-dessous.
Le modèle conserve les valeurs centrales. J38 montre les commandes liées des deux panneaux de chaque aile.

Les captures utilisent FlightGear 2024.1.7 avec un modèle de vol nul.
Les positions 0, 0,5 et 1 sont imposées à la propriété d’animation.
Le planeur est retourné pour éclairer le dessous. Cela ne représente pas un essai de vol.
Les deux processus créés pour ces vues sont fermés.
La commande au clavier et les efforts aérodynamiques ne sont pas validés par ces captures.

## Reproduire les contrôles

```powershell
python -m tools.outline_audit --output docs/images/lot79/overlay
python -m tools.dive_brake_audit --output docs/images/lot79/after-clearance.json
python -m unittest discover -s tests -p test_dive_brakes.py
```

La suite complète passe 144 tests. La reconstruction du tutoriel produit les mêmes sources.
Les rapports [avant](../images/lot79/before-clearance.json) et [après](../images/lot79/after-clearance.json) conservent les mesures et empreintes.
Les plaques restent sans épaisseur, sans logements découpés et sans tringles détaillées.
Ces limites restent ouvertes ; le contrôle des quatre panneaux ne termine pas leur reproduction complète.
