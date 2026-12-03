# 42 · Comparer le dessus et la face au manuel

[English](../en/construction/42-vues-a1.md) · Français

**Public :** personne qui compare les formes du planeur.
**But :** repérer les écarts sans déformer le dessin pour les masquer.
**Prérequis :** reconnaître les ailes, le fuselage et les empennages.

## Choisir la référence

La planche A1, page PDF 10 du manuel de maintenance, montre le dessus et la face du planeur.
Elle contient aussi un profil et une vue du cockpit. Elle ne contient pas de vue complète du dessous.
La page porte le titre « General Arrangement ». Les dimensions écrites sur A2 restent prioritaires.

La [planche archivée](../images/lot66/manual-a1.png) mesure 1855 × 2400 pixels.
Le [rapport de calage](../images/lot66/a1-alignment.json) donne ses empreintes, les repères et les transformations.
Une empreinte permet de vérifier que le fichier utilisé reste identique.

## Lire la comparaison du dessus

1. Repérer le contour noir du manuel.
2. Repérer les contours colorés du modèle alpha.9.
3. Comparer le nez, les ailes et la queue.

![Vue de dessus : les ailes suivent largement le dessin, mais la queue colorée est anguleuse et décalée.](../images/lot66/a1-top-overlay.png)

*Figure 1 — Projection sans perspective. Brun : ailes ; rose : coque et queue ; bleu : vitrage ; vert : train et haubans.*

Le calage utilise les bords avant aux extrémités des ailes. Leur écart vaut 15,5448 mètres dans le modèle.
La même échelle s’applique aux deux axes. Aucune déformation séparée en longueur ou en largeur n’est appliquée.
Le rapport vaut environ 100,68 pixels par mètre. Une lecture incertaine de quatre pixels représente environ quatre centimètres.
Cette estimation ne couvre pas les déformations possibles du scan.

Les ailes et le nez suivent globalement le dessin. La coque paraît plus large dans la zone du cockpit.
L’empennage horizontal possède des coins coupés ; le manuel montre des extrémités arrondies.
Son contour est aussi décalé vers l’avant. Sa largeur reste proche de celle du dessin.
Ces observations guident la prochaine correction ; elles ne constituent pas des cotes constructeur.

## Reconnaître l’aile tronquée de face

![Vue de face corrigée : fuselages alignés, demi-aile complète à droite et aile du modèle prolongée au-delà de la coupure à gauche.](../images/lot66/a1-front-overlay.png)

*Figure 2 — Calage corrigé sur le centre et la demi-aile complète. La coupure à gauche ne représente pas un bout d’aile.*

Le mainteneur a signalé la coupure de l’aile dans le dessin A1.
La première comparaison prenait cette coupure pour une extrémité. Son calage et sa conclusion de fuselage décentré étaient erronés.

Le nouveau calage utilise le centre vers (574 ; 1264) et le bout complet vers (1359 ; 1255) pixels.
Le repère central du modèle reprend la hauteur supérieure de l’aile à son emplanture.
L’emplanture est la partie de l’aile qui rejoint le fuselage.
La demi-envergure vaut 7,7724 mètres. L’échelle uniforme obtenue est d’environ 101 pixels par mètre.
Elle est proche des 100,68 pixels par mètre de la vue de dessus.

Les fuselages se rejoignent désormais. Le modèle reste un peu plus large ; les haubans et l’épaisseur d’aile présentent aussi des écarts.
Quatre pixels représentent environ quatre centimètres. Le scan, le trait épais et le repère central ajoutent une incertitude non quantifiée.
Ces contours servent de repères visuels ; les cotes écrites du manuel restent prioritaires.

## Examiner le dessous

![Projection inférieure du modèle seul, montrant le patin, les roues et les haubans en vert.](../images/lot66/underside-model-only.png)

*Figure 3 — Modèle seul : aucune référence constructeur complète du dessous n’est superposée.*

Cette projection montre tous les groupes, même ceux qu’une surface opaque cacherait normalement.
Elle sert à situer les pièces. Elle ne remplace pas une image réaliste ni un plan du dessous.

## Reproduire les images

Depuis le dossier du dépôt :

```powershell
python -m tools.orthographic_overlay --scan docs/images/lot66/manual-a1.png --output build/comparaison-a1
```

Le dossier contient les planches FR/EN et le rapport de calage.
La géométrie alpha.9 reste inchangée pendant ce diagnostic.
La comparaison complète de face et du dessous reste ouverte.

## Vérifier le rendu dans FlightGear

![Vue du dessus dans FlightGear, avec les coins coupés de l’empennage bien visibles.](../images/lot66/top.jpg)

*Figure 4 — Capture native alpha.9 dans FlightGear 2024.1.7. La perspective empêche une mesure directe sur le plan.*

Les vues [de face](../images/lot66/front.jpg) et [du dessous](../images/lot66/bottom.jpg) complètent cet examen.
Le [rapport de séance](../images/lot66/views-native.json) conserve les angles de caméra. Le processus créé est fermé.
