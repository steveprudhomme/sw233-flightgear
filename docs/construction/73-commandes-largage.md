# 73 — Identifier les deux commandes de largage

[English](../en/construction/73-commandes-largage.md) · [Sommaire](README.md)

**Public :** personnes qui vérifient le cockpit. **But :** distinguer les commandes avant et arrière avant de les construire.
Le largage libère le câble de remorquage. La poignée du cockpit commande un crochet situé sur la cellule.
Le plan VIS-81 a été commité sous `e8e38bb`, avant cette recherche.

## Ce que confirme le manuel

Le manuel de maintenance fourni contient le montage **33100-5** en page D44, soit la page PDF 127.
Sa nomenclature couvre D45 à D48, soit les pages PDF 128 à 131.

| Repère | Pièce | Conclusion |
|---|---|---|
| 1 | R-16, bouton, quantité 2 | Le montage comporte deux boutons |
| 2 et 3 | 1A100-1, tube en caoutchouc ; 23141-6A, ensemble bouton-tige | Commande avant sur le schéma |
| 16 à 18 | 1A123-2, guide ; 1A100-1, tube ; 1B-114-1A-120, ensemble poignée-câble | Commande arrière distincte |
| 28 | Câble 3/32 × 7 × 7 | Diamètre 3/32 po, environ 2,38 mm ; construction en sept torons de sept fils |

La cote du repère 28 concerne ce renvoi. Elle ne donne pas le diamètre du câble de l’ensemble 18.
D44 distingue le crochet principal et le crochet optionnel près du centre de gravité.
Il montre leur liaison : deux poignées ne signifient pas deux remorquages indépendants.
Les variantes de crochet dépendent du numéro de série. Le numéro de l’appareil représenté doit être confirmé avant de choisir ces variantes.
Ces pages ne cotent pas le diamètre du bouton, sa course ou la position exacte du support arrière.
La petite vue de côté ne suffit pas à déterminer le côté de montage dans le cockpit.

## Où placer la commande arrière

Le manuel de vol fourni complète cette information : section **4.16**, page imprimée 22, page PDF 12.
La page originale a été vérifiée : son texte extrait indiquait à tort 4.15.
Elle situe la commande avant au centre, en bas du tableau.
Elle situe la commande arrière **en haut à gauche du dossier avant**, du point de vue d’une personne regardant vers le nez.
Cette référence détermine le côté et le dossier concernés. Elle ne fournit ni station exacte ni diamètre.
Le fichier source est `FAA_Approved_Flight_Manual_SGS_233__DA1493E06B1D6.pdf`, révision du 15 février 2022.
Son empreinte est conservée dans l’[inventaire](../references/inventaire.md).

## Ce qui existe dans alpha.30

![Vue avant dans FlightGear : une boule bordeaux sous le compas, devant le tableau.](../images/lot111/release-front.jpg)

Le modèle contient `boule-largage` et `tige-largage`. Ce sont les deux pièces de la commande avant.
La boule occupe 61 mm suivant x et 66 mm suivant y et z.
La tige mesure 49 mm suivant x, avec un diamètre de 18 mm.
Ces valeurs décrivent le maillage. Ce ne sont pas des cotes du constructeur.
La recette du [tableau initial](02-maillage.md) explique leur estimation d’après la photo C-FYLP.

![Vue vers l’avant depuis le poste arrière vide : le dossier avant masque le bas du tableau.](../images/lot111/release-rear.jpg)

Cette vue ne suffit pas à prouver l’absence d’une pièce cachée.
Le relevé des groupes et la recette confirment qu’aucune commande arrière distincte n’est construite.
Les deux pièces avant sont statiques : ce lot ne valide aucune action de largage.
Les deux captures proviennent de FlightGear ; la séance est fermée.

[Relevé des pièces](../images/lot111/survey.json) · [Réglages des caméras](../images/lot111/report.json)

## Construire la suite avec les bonnes références

1. Placer la commande en haut à gauche du dossier avant, selon le manuel de vol.
2. Construire son support selon les repères 16 à 18 de D44 ; vérifier ensuite avec un gros plan identifiable.
3. Séparer les dimensions confirmées des dimensions estimées.
4. Construire le bouton, son tube et son guide comme pièces distinctes.
5. Vérifier leur accès et leurs contacts depuis le poste arrière dans FlightGear.

La fonction de l’objet rouge et blanc masqué dans DET-06 reste inconnue.
Cette recherche confirme le montage arrière, mais ne permet pas d’identifier cet objet comme sa poignée.
L’identification documentaire avance ; la construction arrière, sa course et son interaction restent ouvertes.
La version reste **0.1.0-alpha.30**, sans modification géométrique.
Les pages originales du manuel et les photos restent locales ; elles ne sont pas redistribuées avec ce bilan.

## Construire la poignée arrière — alpha.31

Le moulage a été accepté visuellement par le mainteneur. Le plan de construction a été commité sous `2550850`.
La nouvelle commande comporte quatre volumes : bouton, tube, guide et support.
Son centre est placé à x = 1,775 m, y = −0,305 m et z = 0,150 m dans le repère de construction.
L’axe x va vers la queue, y vers la droite et z vers le haut.
Le diamètre estimé de 66 mm reprend celui du bouton avant : D45 donne la même référence R-16 aux deux postes.
Cette identité de référence justifie une taille commune, mais ne confirme pas la valeur de 66 mm.
Le tube a un diamètre estimé de 14 mm. Le guide simplifié mesure 24 mm de diamètre extérieur.
Le support reste simplifié ; sa visserie, le câble caché et la course ne sont pas reproduits.
Les pièces restent statiques. Aucune action de remorquage n’est ajoutée.

![Poignée arrière bordeaux en haut à gauche du dossier avant, dans FlightGear.](../images/lot112/release-rear.jpg)

La vue est prise depuis le poste arrière vide, en regardant vers le nez.
Les quatre volumes sont fermés et leurs faces ne sont pas nulles.
Le contrôle ne détecte aucune traversée franche avec les coussins ou les occupants aux deux niveaux de détail.
Il exclut les tangences et ne prouve pas l’absence de toute inclusion cachée. Les assemblages entre les quatre nouvelles pièces sont intentionnels.
Les autres groupes de la cellule sont inchangés. FlightGear est fermé après la capture.

[Relevé géométrique](../images/lot112/geometry.json) · [Caméra native](../images/lot112/report.json)

La recette complète se trouve dans [le maillage](02-maillage.md).
Les mesures réelles, la vérification sur un gros plan identifiable et l’interaction restent à compléter.

Publication : [alpha.31](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/v0.1.0-alpha.31), révision `1ffdaa5`. 174 tests, quatre contrôles GitHub et quatre empreintes publiées vérifiés. L’image ci-dessus provient du paquet publié ; séance fermée. La géométrie correspond au candidat, avec finalisation des matériaux du tableau lors de l’emballage.

Suite : [largage fonctionnel aux deux postes](74-largage-fonctionnel.md), alpha.32.
