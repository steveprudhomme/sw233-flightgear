# 78 — Vérifier les limites du largage

[English](../en/construction/78-limites-largage.md) · [Crochet construit](77-crochet-nez.md) · [Sommaire](README.md)

**Public :** personnes qui vérifient le modèle. **Version essayée :** 0.1.0-alpha.33.
**Résultat :** traction native coupée aux deux postes, au sol, pour le treuil et le câble aérien.
Le plan VIS-81.6 a été commité sous `cc7eb32` avant les travaux.
Le modèle reste inchangé. Ce lot ajoute un outil d’essai et des preuves.

## Ce que confirme le manuel

Le manuel fourni, *Schweizer 2-33 & 2-33A Parts and Maintenance*, distingue deux montages principaux.
Les pages D44–D48 correspondent aux pages PDF 127–131 ; les feuillets consultés portent la révision « 12/1/81 ».

| Numéros de série | Montage principal, D44 | Crochet, repère 44, D46 | Bras, repère 45, D46/D47 |
|---|---|---|---|
| 1–538 et 542–568 | 22206-1 | 1B221-3, grand | 1B217-1 |
| 539–541 et 569 et suivants | 33926-1 | 10232A-1, petit | 1B217-5 |

D45 donne deux boutons R-16. D44 distingue aussi le crochet de centrage optionnel, absent du modèle.
Le câble intérieur de D46 est indiqué « 3/32 × 7 × 7 ». Cette désignation ne cote pas le câble extérieur de remorquage.
D48 complète la liste des fixations et des butées du montage optionnel.
Ces pages ne donnent pas les dimensions extérieures nécessaires pour certifier notre crochet simplifié.

Le numéro de série du planeur représenté reste à établir. Le numéro 369 appartient à l’exemple de centrage du manuel.
Il ne permet pas de choisir la variante de notre livrée provisoire C-FYLP.
Le rayon de 35 mm, le rayon de section de 10 mm et le support restent des estimations de l’[atelier 77](77-crochet-nez.md).
La course visuelle de poignée de 25 mm reste également estimée.

Le PDF local vérifié porte l’empreinte SHA-256 suivante :
`74161efcfebc3b5d744f3e0503677f157382a51141d3d7c63096ac6d18835b14`.
Ses pages restent locales ; les captures ci-dessous proviennent de notre modèle dans FlightGear.

## Deux essais différents

Le **treuil** tire le câble depuis le sol. L’essai utilise le treuil natif de FlightGear.
La commande est actionnée dès que la force calculée dépasse 10 livres-force.
Le planeur ne décolle pas pendant les relevés.

Pour le **câble aérien**, une cible artificielle représente le point d’attache d’un remorqueur.
Elle est créée dans `ai/models`, à 50 mètres devant le planeur, puis déplacée à 60 mètres.
Le câble a une longueur de 60 mètres. Le décalage du crochet produit un léger étirement.
FlightGear calcule alors la traction ; l’outil n’écrit aucune force dans JSBSim.
La cible ne possède ni avion visible ni modèle de vol. Cet essai ne représente pas un vol remorqué.

Les essais utilisent FlightGear 2024.1.7, JSBSim, CYJN et le paquet alpha.33.
Les deux programmes ferment leur propre séance, même si une vérification échoue.

| Essai | Force avant largage | Force après largage et après 1 seconde |
|---|---:|---:|
| Treuil, poignée arrière | 60,48 lbf | 0 lbf |
| Treuil, poignée avant | 59,72 lbf | 0 lbf |
| Cible aérienne, poignée arrière | 16,68 lbf | 0 lbf |
| Cible aérienne, poignée avant | 16,68 lbf | 0 lbf |
| Cible aérienne, script de la touche o | 16,68 lbf | 0 lbf |

La liaison de la touche est lue dans FlightGear, puis son script est exécuté.
Cela vérifie le script configuré, pas la réception d’une touche physique ni d’un événement clavier synthétique.
**La pression humaine sur o reste à vérifier.**

## Examiner le raccord

![Câble aérien blanc relié au crochet sous le nez dans FlightGear ; la cible artificielle reste hors champ.](../images/lot117/aerotow/rear-attached.jpg)

Figure 1 — Câble aérien accroché. Le petit tube de manutention est une pièce distincte, plus haut.

![Même vue après largage arrière : le câble aérien a disparu et le crochet statique reste visible.](../images/lot117/aerotow/rear-released.jpg)

Figure 2 — Après largage. Le crochet simplifié ne possède pas encore de bras mobile.

![Câble de treuil relié au même crochet sous le nez avant le largage.](../images/lot117/winch/rear-attached.jpg)

Figure 3 — Essai séparé du treuil, avec la même vue rapprochée.

Le point de force vaut **0,535 / 0 / −0,425 m** dans le repère de construction.
Le raccord natif vaut **−0,535 / 0 / −0,425 m** : son axe x est inversé.
L’outil vérifie cette conversion avec une tolérance de 0,01 mm ; ce n’est pas une précision constructeur.
Les images confirment le raccord du câble au crochet visible. Elles ne mesurent pas l’appareil réel.

[Rapport aérien](../images/lot117/aerotow/report.json) · [Rapport treuil](../images/lot117/winch/report.json).
Chaque rapport contient les valeurs, les empreintes des captures et la confirmation de fermeture.

## Reproduire les essais

Prérequis : Python, dépendances du projet, FlightGear, données, scène et paquet alpha.33 installés.
Utiliser des dossiers de sortie neufs et deux ports locaux libres.

1. Ouvrir un terminal à la racine du dépôt.
2. Remplacer les chemins `PATH` par les chemins locaux.
3. Exécuter l’essai du treuil.

```powershell
python -m tools.cable_bench --fgfs "PATH/fgfs.exe" --fg-root "PATH/fgdata" --aircraft "PATH/Aircraft" --scenery "PATH/TerraSync" --output "PATH/new-winch" --nose-view
```

4. Exécuter l’essai du câble aérien.

```powershell
python -m tools.aerotow_bench --fgfs "PATH/fgfs.exe" --fg-root "PATH/fgdata" --aircraft "PATH/Aircraft" --scenery "PATH/TerraSync" --output "PATH/new-aerotow"
```

5. Ouvrir chaque fichier `report.json` dans le dossier demandé.
6. Vérifier `passed: true` et `session_closed: true`.
7. Comparer les images avant et après largage.

Les forces peuvent varier légèrement entre les essais. Le critère est une traction positive, puis nulle après largage.
**Aucune traction :** consulter `flightgear.log` ; vérifier la cible et la compatibilité du module natif.
**Dossier refusé :** choisir un nouveau dossier. L’outil ne remplace pas une preuve existante.

## Ce qui reste ouvert

- Numéro de série, variante réelle, dimensions et détails du mécanisme.
- Pression humaine sur la touche o.
- Treuillage complet, décollage, vol remorqué et comportement du remorqueur.
- Justification des paramètres de câble par des données réelles.

Les nouvelles preuves ne ferment pas ces réserves. Les PDF déjà publiés ne contiennent pas cet atelier.

## Contrôles du lot

Les 181 tests, le contrôle Ruff, les 62 paires de traductions et la reconstruction du tutoriel réussissent.
Les 60 fichiers reconstruits de l’appareil correspondent au paquet essayé, hors fins de ligne.
Le [bilan de validation](../images/lot117/validation.json) conserve ces résultats et les essais non réalisés.

## Intégration et correction des preuves

La [PR #41](https://github.com/steveprudhomme/sw233-flightgear/pull/41) a été fusionnée après quatre contrôles réussis, sous `cc9655b`.
Les six captures aériennes du second essai mesuraient 1 × 1 pixel et ne constituaient pas une preuve visuelle.
Elles sont remplacées par les images 1280 × 720 du premier essai, avec son rapport et ses empreintes correspondantes.
Les résultats arrondis du tableau restent identiques. La vérification dimensionnelle automatique avait été ajoutée pour le second essai.
Les coordonnées du premier rapport permettent aussi de vérifier cette conversion ; elles ne certifient pas les dimensions réelles.
Le refus automatique des captures vides reste à ajouter avant le prochain essai.
