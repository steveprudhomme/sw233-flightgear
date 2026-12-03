# 39 · Reprendre le nez et la verrière

[English](../en/construction/39-nez-verriere.md) · Français

**Public :** personne qui compare le modèle au manuel et aux photos.
**But :** distinguer la coque fermée de sa poignée et retrouver une courbe de vitrage plus proche du dessin.
**Prérequis :** Python avec Pillow pour la superposition ; FlightGear pour la vue native.

## Comprendre les corrections

La coque précédente se prolongeait trop loin vers l’avant dans le calage A12.
Le mainteneur précise que le petit cylindre sert à déplacer le nez au sol. C’est une pièce distincte.
Le candidat ferme donc la coque derrière ce cylindre. La poignée porte le nom `poignee-nez` dans le modèle.
La longueur visible et le diamètre de cette poignée restent estimés : aucune cote constructeur n’a été trouvée.
Le recul maximal de la coque est de 0,174 m ; il diminue progressivement jusqu’au pare-brise.
Le cylindre mesure 0,20 m, dont une partie entre dans la coque ; son diamètre est de 0,024 m.
Ces valeurs sont des paramètres de maquette, pas des mesures relevées sur l’appareil.

La verrière montait trop tôt. Son sommet se décalait aussi vers l’arrière dans chaque section.
Ce décalage est retiré. La courbe suit des points estimés sur A12, avec un léger bombement près de l’aile.
Le raccord du capot et du vitrage partage le même sommet. Les arceaux suivent le vitrage reconstruit.
Les centres des roues, l’échelle et la rotation du dessin restent identiques au comparatif précédent.

## Comparer les deux versions

1. Ouvrir le [profil précédent](38-profil-arriere.md).
2. Comparer le bout de la coque avec la nouvelle image.
3. Suivre la courbe depuis le capot jusqu’à l’aile.

![Superposition A12 : coque fermée en retrait de la poignée, courbe de verrière remontant progressivement vers l’aile.](../images/lot62/a12-profile-fr.png)

*Figure 1 — Candidat alpha.7. Rose : coque et poignée ; bleu : vitrage ; brun : ailes.*

Pour reconstruire la comparaison depuis le dossier du projet :

```powershell
python -m tools.manual_overlay --scan docs/images/lot57/manual-a12.png --output build/comparaison-nez
```

Le résultat doit conserver les deux repères des roues. Ne pas étirer le plan pour masquer un écart.

## Vérifier dans FlightGear

![Vue native du candidat alpha.7, avec nez fermé, poignée distincte et verrière fermée.](../images/lot62/crew-confirmed-0.jpg)

*Figure 2 — Vue en perspective dans FlightGear 2024.1.7. La lumière limite la lecture des détails sombres.*

![Verrière ouverte du même candidat, montrant les occupants et les cadres solidaires du vitrage.](../images/lot62/crew-confirmed-100.jpg)

*Figure 3 — Ouverture imposée pour inspecter la géométrie ; ce n’est pas une autorisation d’ouverture en vol.*

Les 14 contrôles natifs de commande réussissent. Les captures couvrent les positions fermée, intermédiaire et ouverte.
La séance créée pour ces contrôles est fermée. Le [rapport natif](../images/lot62/crew-confirmed.json) identifie le paquet utilisé.

## Garder les limites visibles

La silhouette reste un candidat à comparer aux photographies. Son acceptation visuelle n’est pas clôturée.
La position absolue de l’origine et les extrémités de la longueur constructeur restent à recouper.
La séparation de la poignée explique le retrait de la coque ; elle ne prouve pas les dimensions de cette pièce.
Le profil A12 est un dessin de masse et centrage. L’incertitude de pointage estimée vaut environ 0,036 m.
La jonction centrale avec l’aile, les reflets et la livrée demandent encore des corrections.
Le [rapport de calage](../images/lot62/registration.json) conserve les empreintes et les repères employés.

**Version de travail :** 0.1.0-alpha.7. Pas de publication officielle ni de conformité dimensionnelle complète annoncée.
Essai avec un lecteur débutant et audit d’accessibilité de la page publiée : non réalisés.

Les 122 tests locaux réussissent, dont la reconstruction du tutoriel et la fermeture de la coque.
