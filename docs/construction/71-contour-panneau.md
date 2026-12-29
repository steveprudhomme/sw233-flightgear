# 71 — Vérifier le contour du panneau gris

[English](../en/construction/71-contour-panneau.md) · [Sommaire](README.md)

**Public :** personnes qui vérifient le cockpit. **But :** comparer le panneau corrigé aux références.
Le plan a été commité avant les essais et avant la correction. Ce lot prépare **0.1.0-alpha.28**.

## Ce que montrent les références

B22 et B23 correspondent aux pages PDF 45 et 46 du manuel fourni.
B22 montre un panneau plus étroit en haut. B23 distingue la protection 33326-7, le rembourrage 33326-11 et la garniture 33326-15.
La mention « 14.00 pouces » concerne la garniture. Elle ne mesure pas la largeur du panneau ni la profondeur du creux.

La photo DET-06 montre le panneau vide : sommet arrondi, épaules moulées, demi-lune noire et quatre fixations.
DET-02 montre le passager devant ce panneau. Les personnes cachent certaines surfaces.
Les photos sont obliques. Leur perspective ne permet pas de mesurer directement la profondeur.
Les originaux restent locaux ; consulter l’[inventaire des références](../references/details-lot-02.json) pour leurs noms et empreintes.

## Comparer avant et après

![Avant : panneau gris aux côtés presque parallèles dans FlightGear.](../images/lot107/before-cabin-yaw-180-crew-0.jpg)

La vue alpha.27 révélait un contour presque rectangulaire. La correction resserre progressivement le haut.

![Après : haut du panneau resserré, demi-lune et coussin conservés.](../images/lot107/after-cabin-yaw-180-crew-0.jpg)

Les deux vues utilisent la même caméra. L’éclairage et la perspective diffèrent des photographies réelles.
La largeur haute passe de 660 à 540 mm dans le modèle. La largeur basse reste de 660 mm.
Ce choix de silhouette est une estimation ; le manuel consulté ne fournit pas ces cotes.
La profondeur maximale du creux reste estimée à 65,10 mm. Les fixations supérieures suivent la nouvelle surface.

| Élément | Conclusion | Limite |
|---|---|---|
| Contour supérieur | Resserrement ajouté, cohérent avec B22 et DET-06 | Largeur réelle inconnue |
| Creux central | Forme arrondie conservée | Profondeur estimée, contraste différent |
| Demi-lune et sangle | Géométrie conservée | Ancrage caché non reproduit |
| Quatre fixations | Présentes ; celles du haut suivent le panneau | Type exact non validé |
| Coussins bleus | Volumes fermés conservés | Épaisseur et rayon estimés |

![Après correction avec occupants : la tête cache une partie du moulage.](../images/lot107/after-cabin-yaw-180-crew-1.jpg)

## Vérifications réalisées

Deux groupes changent : le panneau et ses fixations. Les 120 autres groupes restent identiques.
La bande centrale de 320 mm et le passage de sangle sont inchangés.
Le déplacement maximal est de 60,76 mm. Cette valeur décrit la correction, pas une cote constructeur.
Aucune traversée franche du panneau avec le corps ou la tête arrière n’est détectée, dans les deux niveaux de détail.
Ce contrôle statique exclut les contacts coplanaires et les inclusions complètes.
Les cinq tests du panneau et des coussins passent. La reconstruction du tutoriel ne présente aucun écart.
Les deux séances FlightGear sont fermées.

[Rapport géométrique](../images/lot107/geometry.json) · [Caméra avant](../images/lot107/before-report.json) · [Caméra après](../images/lot107/after-report.json)

## Refaire la vérification

1. Lancer le contrôle du panneau depuis la racine du dépôt.

```powershell
python -m unittest discover -s tests -p test_head_protector_normals.py -v
```

2. Vérifier que le résultat indique `OK`.
3. Comparer la vue vide aux références DET-06 et B22.
4. Comparer ensuite la vue occupée pour repérer les surfaces cachées.

La correction géométrique VIS-79C est terminée pour les écarts établis.
L’acceptation visuelle du mainteneur reste distincte, sous VIS-79C.12. Les dimensions non cotées ne sont pas certifiées.
Les harnais portés restent dans VIS-80, sans modification dans ce lot.
La recette se trouve dans [les formes avant](24-formes-avant.md).

Validation du lot : 171 tests réussis, sources et 54 paires FR/EN vérifiées.

## Recontrôle sur alpha.30 — VIS-79C.13

Le plan de ce recontrôle a été commité sous `10ab67c`, avant les essais.
Le fichier de la cellule est identique entre les révisions publiées alpha.28 et alpha.30.
Les harnais portés ont changé séparément. Les corrections du panneau sont donc conservées.

![Panneau vide dans alpha.30 : creux arrondi, côtés resserrés, quatre fixations et passage de sangle.](../images/lot110/cabin-yaw-180-crew-0.jpg)

La photo DET-06 montre un creux arrondi avec des transitions vers les épaules.
La vue native conserve ces éléments. Son éclairage donne un contraste différent ; ce contraste ne mesure pas la profondeur.
B22 confirme le contour resserré et les quatre fixations. B23 donne les pièces, sans cote de largeur ni de profondeur.
Les 540 mm en haut, 660 mm en bas et 65,10 mm de creux restent des estimations.
Le dessin éclaté du manuel et la photo oblique ne permettent pas une superposition métrique fiable de ce relief.

![Vue occupée dans alpha.30 : le passager arrière masque une partie du moulage ; le corps avant occupe le premier plan.](../images/lot110/cabin-yaw-180-crew-1.jpg)

Cette caméra vise le panneau depuis l’avant. Elle masque la tête du pilote avant, selon le réglage de la vue cockpit.
La vue vide sert à juger la forme. La vue occupée sert à examiner les parties encore visibles autour du passager.
Aucun nouvel écart mesurable du panneau n’est établi par ce recontrôle. La géométrie reste inchangée.
Les trois contrôles du panneau et les deux contrôles des coussins réussissent.
La séance FlightGear est fermée. Il s’agit de vues statiques, pas d’un essai en vol.

[Réglages des deux vues](../images/lot110/report.json) · [Comparaison des révisions](../images/lot110/verification.json)

Le travail vérifiable de VIS-79C est terminé. VIS-79C.12 reste ouvert pour votre acceptation visuelle et les mesures manquantes.
Ce complément documentaire conserve la version **0.1.0-alpha.30** ; aucun paquet publié n’est remplacé.

Le mainteneur a depuis validé visuellement le moulage. Seule la confirmation des cotes reste ouverte dans VIS-79C.12.
