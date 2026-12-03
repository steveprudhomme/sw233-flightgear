# 42 Â· Comparer le dessus et la face au manuel

[English](../en/construction/42-vues-a1.md) Â· FranÃ§ais

**Public :** personne qui compare les formes du planeur.
**But :** repÃ©rer les Ã©carts sans dÃ©former le dessin pour les masquer.
**PrÃ©requis :** reconnaÃ®tre les ailes, le fuselage et les empennages.

## Choisir la rÃ©fÃ©rence

La planche A1, page PDF 10 du manuel de maintenance, montre le dessus et la face du planeur.
Elle contient aussi un profil et une vue du cockpit. Elle ne contient pas de vue complÃ¨te du dessous.
La page porte le titre Â« General Arrangement Â». Les dimensions Ã©crites sur A2 restent prioritaires.

La [planche archivÃ©e](../images/lot66/manual-a1.png) mesure 1855 Ã— 2400 pixels.
Le [rapport de calage](../images/lot66/a1-alignment.json) donne ses empreintes, les repÃ¨res et les transformations.
Une empreinte permet de vÃ©rifier que le fichier utilisÃ© reste identique.

## Lire la comparaison du dessus

1. RepÃ©rer le contour noir du manuel.
2. RepÃ©rer les contours colorÃ©s du modÃ¨le alpha.9.
3. Comparer le nez, les ailes et la queue.

![Vue de dessus : les ailes suivent largement le dessin, mais la queue colorÃ©e est anguleuse et dÃ©calÃ©e.](../images/lot66/a1-top-overlay.png)

*Figure 1 â€” Projection sans perspective. Brun : ailes ; rose : coque et queue ; bleu : vitrage ; vert : train et haubans.*

Le calage utilise les bords avant aux extrÃ©mitÃ©s des ailes. Leur Ã©cart vaut 15,5448 mÃ¨tres dans le modÃ¨le.
La mÃªme Ã©chelle sâ€™applique aux deux axes. Aucune dÃ©formation sÃ©parÃ©e en longueur ou en largeur nâ€™est appliquÃ©e.
Le rapport vaut environ 100,68 pixels par mÃ¨tre. Une lecture incertaine de quatre pixels reprÃ©sente environ quatre centimÃ¨tres.
Cette estimation ne couvre pas les dÃ©formations possibles du scan.

Les ailes et le nez suivent globalement le dessin. La coque paraÃ®t plus large dans la zone du cockpit.
Lâ€™empennage horizontal possÃ¨de des coins coupÃ©s ; le manuel montre des extrÃ©mitÃ©s arrondies.
Son contour est aussi dÃ©calÃ© vers lâ€™avant. Sa largeur reste proche de celle du dessin.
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

![Projection infÃ©rieure du modÃ¨le seul, montrant le patin, les roues et les haubans en vert.](../images/lot66/underside-model-only.png)

*Figure 3 â€” ModÃ¨le seul : aucune rÃ©fÃ©rence constructeur complÃ¨te du dessous nâ€™est superposÃ©e.*

Cette projection montre tous les groupes, mÃªme ceux quâ€™une surface opaque cacherait normalement.
Elle sert Ã  situer les piÃ¨ces. Elle ne remplace pas une image rÃ©aliste ni un plan du dessous.

## Reproduire les images

Depuis le dossier du dÃ©pÃ´t :

```powershell
python -m tools.orthographic_overlay --scan docs/images/lot66/manual-a1.png --output build/comparaison-a1
```

Le dossier contient les planches FR/EN et le rapport de calage.
La gÃ©omÃ©trie alpha.9 reste inchangÃ©e pendant ce diagnostic.
La comparaison complÃ¨te de face et du dessous reste ouverte.

## VÃ©rifier le rendu dans FlightGear

![Vue du dessus dans FlightGear, avec les coins coupÃ©s de lâ€™empennage bien visibles.](../images/lot66/top.jpg)

*Figure 4 â€” Capture native alpha.9 dans FlightGear 2024.1.7. La perspective empÃªche une mesure directe sur le plan.*

Les vues [de face](../images/lot66/front.jpg) et [du dessous](../images/lot66/bottom.jpg) complÃ¨tent cet examen.
Le [rapport de sÃ©ance](../images/lot66/views-native.json) conserve les angles de camÃ©ra. Le processus crÃ©Ã© est fermÃ©.
