# Revue de la feuille de route — 1 janvier 2027

[English](../en/planification/revue-roadmap-2027-01-01.md) · [Feuille de route](../../ROADMAP.md)

**Public :** mainteneur et personnes qui suivent le projet.
**But :** comprendre ce qui est terminé et choisir le prochain lot.

## Méthode et guide de projet

Le plan DOC-82 a été commité sous `58b6131` avant la révision.
La revue rapproche les cases des ateliers, des rapports conservés et des publications GitHub.
Elle ne relance pas FlightGear : aucune géométrie ni commande du modèle ne change.

Le guide de projet a été lu sur Google Drive, dans son édition française du 30 décembre 2026.
Ses rubriques « Organiser le dépôt », « Tester et automatiser » et « Publication » guident cette révision.
Chaque prochain lot précise son responsable, son objectif, son livrable et un résultat vérifiable.
Le français et l’anglais sont modifiés ensemble. Les preuves historiques restent accessibles.

Les exemples LaTeX du guide concernent un formulaire. Ils ne rétablissent pas LaTeX dans le manuel SW233.
Le manuel conserve DITA 1.3 et ses quatre formats.
Cette revue ne constitue pas un audit global de conformité au guide ni aux normes d’accessibilité.

## Cases rapprochées des preuves

| Élément | Décision | Preuve et limite |
|---|---|---|
| VIS-05k.2, coussins | Coché | Atelier 71, VIS-79C.6/.7 : volumes séparés et dégagements. Dimensions estimées. |
| VIS-79B.1, contacts | Séparé en réalisé et restant | Ateliers 57/58 : 137 poses vérifiées. Tangences coplanaires et mouvement continu restent ouverts. |
| VIS-81, documentation et essai | Deux cases cochées | Ateliers 73/74 et alpha.31/.32 : commande identifiée, construite et essayée. Course estimée. |
| VIS-81.4, correction du raccord | Coché | Atelier 77 et rapport lot116 : crochet simplifié, point de traction et câble alignés. |
| VIS-81.5, publication | Coché | PR #40 fusionnée ; alpha.33 publiée. Quatre contrôles réussis et deux fichiers distribués. |
| VIS-79C, moulage | État terminé conservé | Acceptation visuelle du mainteneur déjà enregistrée. Largeur et profondeur réelles restent ouvertes. |
| DOC-70, chaîne DITA | État terminé conservé | Guide de publication et fichier de vérification existants. Cela ne signifie pas que tous les ateliers sont convertis. |

Liens de preuve : [coussins et panneau](../construction/71-contour-panneau.md),
[contacts](../construction/58-degagement-cadre.md),
[largage](../construction/74-largage-fonctionnel.md),
[crochet](../construction/77-crochet-nez.md),
[rapport natif](../images/lot116/report.json),
[publication DITA](../dita/publishing/README.md).

## Pourquoi certaines cases restent ouvertes

| Groupe | Travail déjà présent | Ce qui empêche la clôture complète |
|---|---|---|
| VIS-05 et VIS-58 | Plusieurs corrections de silhouette publiées | Les critères parents couvrent aussi les références, détails et acceptations encore manquants. |
| VIS-05k.1, VIS-50 | Panneau moulé et passage de sangle | Identification du tableau et des ouvertures ; dimensions exactes non établies. |
| VIS-05g.2, EXT-47e | Commande fonctionnelle et crochet simplifié | Course réelle, variante du crochet, mécanisme et anneau détaillés non confirmés. |
| VIS-05k.3, VIS-80.2 | Harnais portés avec volume | Retours cachés, ancrages et harnais au repos. |
| C44, VIS-49 | Verrière et porte animées | Mécanisme réel, course, réinitialisation complète et certaines interactions physiques. |
| VIS-66 et DIM | Superpositions profil, dessus et face | Dessin constructeur du dessous absent ; conditions de hauteur totale à confirmer. |
| EXT-47 et livrée | Plusieurs accessoires et livrée provisoire | Cotes, vues des deux côtés, marchepied, antenne et identité exacte de chaque appareil. |
| I18N-01, CODE-01, DOC-60/61 | Révisions et traductions par lots | Couverture intégrale, essais débutants et accessibilité non démontrés. |
| PED-01 | Projet de vidéos inscrit | Programme officiel, droits, scénario pilote et revue qualifiée à préparer. |

Les anciennes mentions « publication en attente » sont des constats historiques.
Le résumé courant et les bilans de publication ultérieurs donnent l’état actuel.
Aucun pourcentage global n’est calculé : les cases ont des tailles différentes et certains objectifs se recoupent.

## Suite recommandée

1. Réaliser VIS-81.6 : références du crochet, touche physique et scénarios natifs de traction.
2. Poursuivre les corrections visuelles selon le manuel et les photos, avec superpositions utiles.
3. Identifier les équipements sous l’aile et compléter les accessoires documentés.
4. Étendre les traductions et le manuel ; faire essayer un parcours à une personne débutante.
5. Préparer ensuite une leçon vidéo pilote à partir du programme pratique confirmé.

La documentation bilingue accompagne chaque étape du modèle. La révision documentaire globale reste en deuxième priorité.

## Référence

Prud’Homme, S. (2026). *Démarrer un projet libre : guide de terrain, édition française* [Guide de projet].
[Copie Google Drive fournie par le mainteneur](https://drive.google.com/file/d/1MkNXckDvJDO6fqqxecxh1-5_Dmq4iaxM/view).
Consultée le 1 janvier 2027. L’accès au document peut nécessiter une autorisation.
Le guide est cité ; sa copie privée n’est pas redistribuée dans le dépôt.
