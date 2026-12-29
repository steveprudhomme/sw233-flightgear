# 68 — Arrondir le moulage derrière la tête

Suite : contour corrigé et limites de validation dans l’[atelier 71](71-contour-panneau.md).

**État actuel — alpha.27 :** corrections et 171 tests vérifiés. Voir le [contrôle final](#contrôle-final-alpha27--transition-du-moulage). Les essais précédents ci-dessous expliquent les corrections ; leurs défauts ne décrivent pas tous la version actuelle.

[English](../en/construction/68-moulage-panneau.md) · [Sommaire](README.md)

**Public :** personnes qui vérifient le cockpit. **But :** comparer le creux de tête avant et après correction.
**Préparation :** consulter [le contrôle d’éclairage](67-eclairage-panneau.md) et la photo DET-06 du cockpit vide.

## Lire les références

DET-06 montre une forme arrondie au-dessus du passage de sangle. Le modèle alpha.25 présentait un sommet aplati.
Le [relevé photographique](../images/lot92/reference.json) conserve quatre repères approximatifs et une incertitude de lecture de 25 pixels.
Ces repères suivent une limite d’ombre, pas une arête mesurée. La perspective interdit d’en déduire directement une profondeur.

B22/B23, pages PDF 45–46 du manuel, distingue le panneau 33326-7, son rembourrage et la garniture de l’ouverture.
Aucune cote du creux de tête n’y a été retrouvée. La profondeur reste donc une estimation de modélisation.

## Comprendre la correction

La courbe centrale est maintenant arrondie. Une transition progressive la raccorde aux épaules et aux zones conservées.
Le centre et l’amplitude nominale de 65 mm restent identiques. L’échantillonnage du maillage donne cependant une profondeur maximale légèrement différente.
Le matériau et l’éclairage de la version précédente sont conservés.

| Contrôle | Résultat |
|---|---|
| Déplacement maximal d’un sommet | 18,37 mm |
| Profondeur totale exportée | 65,54 mm avant ; 65,11 mm après |
| Largeur et hauteur du panneau | Inchangées : 660 mm et 1009,53 mm |
| Autres groupes | 121 groupes inchangés |
| Bords, fixations et demi-lune | Inchangés |
| Séparation minimale selon l’axe longitudinal | Corps : 25 mm ; tête : 72 mm |

La séparation utilise les limites des volumes exportés. Elle prouve un espace avec ce panneau, sans valider le confort ou tous les contacts du cockpit.
Le [rapport géométrique](../images/lot92/geometry.json) conserve les valeurs et les empreintes des deux maillages.

![Coupe centrale : la courbe bleue corrigée quitte progressivement le fond ; l’ancienne courbe rouge conserve un plateau plus marqué.](../images/lot92/section-fr.png)

La coupe montre la profondeur selon la hauteur. Les deux axes utilisent des échelles différentes pour rendre le changement lisible.
Elle ne constitue pas un plan constructeur.

## Comparer dans FlightGear

![Même gros plan avant et après : le creux aplati devient plus arrondi et rejoint progressivement les épaules.](../images/lot92/comparison-fr.jpg)

![Superposition à moitié des captures avant et après : les bords restent alignés tandis que l’ombre du creux change.](../images/lot92/overlay-fr.jpg)

Six nouvelles captures couvrent les caps 0, 180 et 270 degrés, avec et sans occupants.
La caméra, l’heure et les paramètres de lumière reprennent le lot91. Les nuages peuvent varier entre séances.
Le moteur de vol est désactivé pour ces poses. La [séance native](../images/lot92/report.json) a été fermée après capture.

![Panneau corrigé avec les occupants visibles dans FlightGear.](../images/lot92/cabin-yaw-180-crew-1.jpg)

Les épaules, la demi-lune et le raccord supérieur ont été examinés. Leur position est conservée.
L’arrondi est amélioré ; sa ressemblance finale et les dimensions réelles restent à faire accepter.
Les coussins, les harnais et la posture relèvent de tâches distinctes du ROADMAP.

## Refaire le contrôle

1. Depuis la racine du dépôt, lancer les tests du panneau.

```powershell
python -m unittest discover -s tests -p test_head_protector_normals.py -v
```

2. Vérifier le résultat `OK`.
3. Reconstruire le tutoriel dans un nouveau dossier.

```powershell
python -m tools.check_workbook build/workbook-moulding
```

Le test du maillage contrôle l’arrondi, la symétrie, l’orientation des faces et l’absence de triangles nuls.
La recette complète se trouve dans [les formes avant](24-formes-avant.md).
La version de ce lot est **0.1.0-alpha.26**. La reconstruction et les 169 tests passent.

## VIS-79C.4 — Relecture du manuel et nouvelle comparaison

B22/B23 (pages PDF 45–46) distingue la protection 33326-7, le rembourrage 33326-11 et la garniture 33326-15.
La mention 14 pouces concerne la garniture. Elle ne cote ni la profondeur du moulage ni le diamètre de l’ouverture.
Le dessin du manuel est une vue de pièces, sans échelle utilisable pour ce relief.

DET-06 montre un relief supérieur arrondi, une transition vers les épaules et quatre fixations visibles.
La demi-lune noire est située sous le relief. La photo oblique ne fournit pas une mesure de profondeur.

![Panneau vide dans FlightGear : relief diffus et grand volume rectangulaire au premier plan.](../images/lot97/cabin-yaw-180-crew-0.jpg)

![Panneau avec occupants : la tête cache une partie du relief.](../images/lot97/cabin-yaw-180-crew-1.jpg)

Le relief du modèle est moins nettement délimité que celui de DET-06. Les éclairages différents empêchent une conclusion dimensionnelle.
La vue vide montre aussi un volume rectangulaire devant le panneau. Son origine doit être identifiée avant correction.
Ces différences empêchent de clôturer VIS-79C. Aucun déplacement supplémentaire n’est justifié par une cote du manuel.

Les trois tests du panneau réussissent. La séance FlightGear est fermée. Alpha.26 reste inchangée.
[Rapport de capture](../images/lot97/report.json). La comparaison établit des écarts visuels, sans certifier les dimensions réelles.

### Origine possible des rectangles

Le groupe `sieges` contient deux quadrilatères plans de matériau 8, vert-gris.
La recette se trouve dans le chapitre 02, section F. Chaque face mesure 540 mm en largeur.
Sa hauteur projetée est de 350 mm et son décalage longitudinal de 130 mm. Elle n’a aucune épaisseur.
Ces valeurs décrivent le maillage, pas des cotes constructeur.
Les faces peuvent expliquer les rectangles visibles. Un essai natif avec ce groupe masqué reste nécessaire pour confirmer cette attribution.

### Attribution confirmée dans FlightGear

Dans un paquet temporaire, seul le groupe `sieges` a reçu un interrupteur de visibilité. Le maillage reste identique.
Les deux vues utilisent la même caméra, sans occupants. Les rectangles disparaissent lorsque ce groupe est masqué.
Le panneau moulé ne change pas. La cause est donc confirmée : les anciennes faces planes des sièges.

![Anciennes faces visibles devant le panneau.](../images/lot98/seats-visible.jpg)
![Même vue avec seulement les anciennes faces masquées.](../images/lot98/seats-hidden.jpg)

[Rapport de l’essai isolé](../images/lot98/report.json). La séance est fermée. Le paquet publié reste inchangé.
La prochaine correction doit construire les coussins bleus, pas simplement supprimer les sièges.

### Candidat alpha.27 — Coussins en volume

La recette remplace les faces planes par deux volumes fermés, avec coins de 25 mm et épaisseur de 40 mm estimés.
Les repères de placement sont conservés. Aucun de ces rayons n’est une cote du manuel.

![Premier candidat bleu, avant séparation du matériau de sangle.](../images/lot99/cabin-yaw-180-crew-0.jpg)

Ce premier essai a révélé que le matériau était partagé avec la sangle. La recette utilise maintenant un matériau réservé aux coussins.
La séance est fermée. Le rendu final du matériau séparé et les contacts restent à vérifier avant publication.

### Validation du candidat : contacts à corriger

Le nouvel essai confirme les coussins bleus et la sangle olive. La séance FlightGear est fermée.
Le contrôle des triangles trouve 226 paires en traversée pour chaque occupant détaillé. Ce nombre ne représente pas 226 défauts distincts.
Le contrôle porte sur une pose fixe, sans contacts coplanaires ni inclusion complète. Il suffit néanmoins à rejeter le candidat actuel.

![Coussins bleus et sangle olive après séparation des matériaux.](../images/lot100/cabin-yaw-180-crew-0.jpg)

[Rapport des traversées](../images/lot100/contacts.json). Comparer le placement hérité et l’épaisseur ajoutée avant de déplacer les pièces.
Alpha.27 reste un candidat non publié.

### Placement corrigé derrière le dos

Le repère des anciens sièges traversait le corps. Les coussins sont maintenant placés derrière sa limite arrière.
Un test du maillage exporté confirme 5 mm de séparation pour les deux occupants, dans les deux niveaux de détail.
Le coussin arrière reste devant la limite du panneau. L’épaisseur est réduite à 20 mm, estimation compatible avec cet espace.
Ce dégagement ne mesure pas le confort réel. Les cotes constructeur restent inconnues.

![Vue vide après correction du placement, avec sangle olive visible.](../images/lot101/cabin-yaw-180-crew-0.jpg)
![Vue occupée après correction du placement.](../images/lot101/cabin-yaw-180-crew-1.jpg)

[Rapport des dégagements](../images/lot101/gaps.json). La reconstruction et le nouveau test passent. FlightGear est fermé.
La validation complète du candidat alpha.27 reste à terminer avant publication.


### Contrôle final alpha.27 — Transition du moulage

Le creux supérieur possède maintenant une transition elliptique délimitée. Sa profondeur maximale reste estimée : 65,10 mm dans le maillage.
Le manuel B22/B23 identifie les pièces, mais ne donne pas cette profondeur. DET-06 sert de référence visuelle.
Le déplacement maximal est de 23,26 mm par rapport au candidat précédent. Le contour et les 121 autres groupes sont inchangés.
La demi-lune, les fixations et le passage de sangle gardent leur position.

![Panneau corrigé dans FlightGear, sans occupants : creux supérieur arrondi au-dessus de la demi-lune.](../images/lot103/cabin-yaw-180-crew-0.jpg)

![Superposition à 50 % avant et après : contour fixe, changement du relief supérieur.](../images/lot103/overlay-fr.jpg)

La superposition reprend la même caméra. Les nuages diffèrent ; elle ne constitue pas une mesure photométrique.
La photo DET-06 reste plus contrastée. La comparaison vérifie la forme générale, sans certifier une reproduction dimensionnelle exacte.

![Vue occupée après correction : le passager arrière masque une partie du moulage.](../images/lot103/cabin-yaw-180-crew-1.jpg)

Le contrôle ne trouve aucune traversée franche avec le corps ou la tête arrière, dans les deux niveaux de détail.
Il exclut les contacts coplanaires et les inclusions complètes. Les dégagements des coussins restent de 5 mm.
Les coussins sont fermés et leurs faces pointent vers l’extérieur. Leur rayon de 25 mm et leur épaisseur de 20 mm restent estimés.

[Contrôle géométrique](../images/lot103/geometry.json) · [Caméras et captures](../images/lot103/report.json).
La séance FlightGear est fermée. La recette complète est reconstruite sans écart.
Cette étape termine les corrections identifiées. L’acceptation visuelle du mainteneur et les cotes inconnues restent ouvertes.
