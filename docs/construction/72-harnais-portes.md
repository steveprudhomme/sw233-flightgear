# 72 — Rendre les harnais portés visibles

**État actuel :** alpha.30 ajoute l’épaisseur décrite en fin de page. La première partie présente la correction alpha.29.

[English](../en/construction/72-harnais-portes.md) · [Sommaire](README.md)

**Public :** personnes qui vérifient le cockpit. **But :** voir les sangles et leurs boucles sur les deux occupants.
Le plan VIS-80 précède la correction. VIS-80.1 prépare son intégration après alpha.28.
Cette correction forme la préversion **0.1.0-alpha.29**.

## Consulter les références

Le manuel identifie l’installation 22D321 dans B2. Le dessin K1 et les listes K2/K3 correspondent aux pages PDF 297–299.
K2 nomme le harnais d’épaule 1B320-1, la ceinture B-14 et le harnais B-15.
Ces références ne prouvent pas que l’équipement photographié est exactement celui du dessin ancien.

DET-02 montre des sangles olive et des pièces métalliques ouvertes. DET-06 montre les sangles sans occupant.
La marque visible sur une étiquette ne suffit pas à identifier le modèle exact.
Consulter l’[inventaire des photos](../references/details-lot-02.json). Leurs originaux restent locaux.

## Comprendre le défaut

![Avant : poches planes masquant les sangles du pilote avant.](../images/lot108/before-harness-front.jpg)

Les grandes faces des sangles traversaient le torse. Des poches planes cachaient aussi leur milieu.
Les anciennes boucles pleines pénétraient partiellement dans les vêtements.
Le contrôle trouvait 278 paires de triangles en traversée, pour les deux occupants et les deux niveaux de détail.
Ce nombre ne représente pas 278 défauts indépendants.

![Après : sangles continues et cadres métalliques visibles devant les vêtements.](../images/lot108/after-harness-front.jpg)

Les sangles suivent maintenant la courbe du torse. Les poches suivent aussi cette courbe, sous les sangles.
Les boucles deviennent des cadres ouverts. Leur placement suit le cheminement des sangles.
La couleur olive est éclaircie pour mieux distinguer les sangles des vêtements.

![Harnais arrière corrigé, avec boucles ouvertes visibles.](../images/lot108/after-harness-rear.jpg)

La caméra avant a été rapprochée pour dégager les boucles du tableau de bord.
Les comparaisons avant/après utilisent les mêmes positions de caméra. Les nuages peuvent différer.
Les deux séances FlightGear sont fermées.

## Lire les mesures

| Mesure du modèle | Valeur | Statut |
|---|---|---|
| Largeur nominale des sangles | 30 mm | Estimation conservée |
| Cadre métallique, entre axes | 40 × 40 mm | Estimation |
| Rayon des barres du cadre | 3 mm | Estimation |
| Dégagement minimal échantillonné, modèle détaillé | 1,33 mm | Contrôle des vêtements |
| Dégagement minimal échantillonné, modèle simplifié | 7,04 mm | Contrôle des vêtements |

Le manuel consulté ne fournit pas les trois premières dimensions. Elles ne sont pas des cotes constructeur.
Le contrôle final ne trouve aucune traversée franche avec le torse ou le bassin, ni centre de triangle intérieur.
Un second contrôle compare les sommets et centres des faces des sangles aux vêtements, poches et étiquettes.
Il ne prouve pas l’absence de tout contact entre ces points. Les contacts coplanaires ne sont pas couverts.

[Rapport géométrique](../images/lot108/geometry.json) · [Caméras avant](../images/lot108/before-report.json) · [Caméras après](../images/lot108/after-report.json)

## Refaire le contrôle

1. Depuis la racine du dépôt, lancer le test des sangles.

```powershell
python -m unittest discover -s tests -p test_harness_clearance.py -v
```

2. Vérifier le résultat `OK`.
3. Comparer les captures avant et arrière aux sangles visibles dans DET-02.

La recette complète reste dans [le chapitre équipage](21-equipage.md).
Les sangles restent des surfaces sans épaisseur physique. Les ancrages cachés, le harnais au repos et le mécanisme exact restent ouverts.
Ce lot corrige la visibilité ; il ne certifie pas une reproduction complète du harnais réel.

Les dégagements sont calculés sur les pièces avant regroupement des niveaux de détail, pas sur une mesure réelle.
Validation : 172 tests réussis, reconstruction identique et 55 paires FR/EN vérifiées.


## Alpha.30 — Donner une épaisseur aux sangles

Les sangles d’épaule et ventrales sont maintenant des volumes fermés.
Chaque sangle possède deux faces et des chants, c’est-à-dire les petites surfaces de son bord.
Les raccords partagent leurs sommets. Aucune cloison n’est ajoutée entre les segments.

L’épaisseur ajoutée vaut 1 mm selon l’axe longitudinal du modèle. Elle n’est pas constante perpendiculairement à la surface courbe.
C’est une estimation de maquette, pas une cote du manuel K1–K3 ou des photos.
La face proche du vêtement reste en place. Le volume supplémentaire s’étend vers l’extérieur.

![Sangles avant en volume, avec les boucles ouvertes conservées.](../images/lot109/harness-front.jpg)

Comparer à la [vue alpha.29](../images/lot108/after-harness-front.jpg), prise avec la même caméra.
L’épaisseur est peu visible à cette distance ; la capture ne la mesure pas.

![Sangles arrière en volume ; cheminement et vêtements conservés.](../images/lot109/harness-rear.jpg)

Le test des fichiers exportés confirme huit sangles fermées dans chaque niveau de détail.
Chaque arête appartient à deux faces opposées. Les triangles ont une aire non nulle et les volumes sont orientés vers l’extérieur.
Les points proches des vêtements sont conservés à l’arrondi de construction près.
Les 266 autres pièces détaillées et les 56 autres pièces simplifiées sont inchangées.

Le nombre total de triangles de l’équipage passe de 53 624 à 54 640 en détail élevé, et de 5 388 à 5 828 en détail réduit.
Aucun gain de cadence n’est revendiqué. Les contrôles statiques ne détectent pas de traversée avec le torse ou le bassin.
Les dégagements échantillonnés restent de 1,33 mm et 7,04 mm. Les limites du contrôle précédent restent applicables.

[Rapport géométrique alpha.30](../images/lot109/geometry.json) · [Caméras alpha.30](../images/lot109/report.json)

La recette complète est reconstruite sans écart. La séance FlightGear est fermée.
Les retours cachés, les ancrages exacts et les harnais au repos restent ouverts dans VIS-80.2.

Validation alpha.30 : 173 tests et quatre contrôles GitHub réussis ; archive et empreintes publiées vérifiées.
