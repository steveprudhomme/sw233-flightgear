# Diagnostiquer les captures de 1 × 1 pixel

[English](../en/construction/83-diagnostic-captures.md) · [Parcours](README.md)

**Public :** personnes qui vérifient les outils de capture.
**But :** reconnaître une capture refusée et conserver sa cause observable.
**Prérequis :** Windows, FlightGear 2024.1.7, le paquet SW233 alpha.33, Python et les dépendances de développement du projet.

## Résultat principal

Réduire la fenêtre FlightGear produit des réponses HTTP de 1 × 1 pixel dans les deux essais contrôlés.
Restaurer cette fenêtre rétablit les captures de 1280 × 720 dans la même séance.
Une fenêtre réduite reste présente dans la barre des tâches, mais son contenu n’est plus affiché normalement.
HTTP est le protocole utilisé par l’outil pour demander une image au simulateur local.

Le compteur d’images continue d’avancer pendant le défaut. Le chargement terminé et un délai supplémentaire ne garantissent donc pas une capture utilisable.
JPEG et PNG présentent le même défaut. Le serveur envoie déjà une image minuscule ; le client ne la réduit pas.

Cela démontre une cause reproductible sur ce poste. Cela n’attribue pas tous les anciens refus à cette cause.
La raison des réductions intermittentes au lancement reste inconnue.

## Méthode et résultats

Le plan VIS-81.11 a été commité avant les essais : `e830a8b`.
Le nouvel outil `tools.capture_diagnosis` demande huit images selon un calendrier fixe : deux formats à 0, 3, 10 et 20 secondes.
Il note les heures réelles ; une demande lente peut décaler les suivantes.
Chaque réponse garde son statut. Une réussite ultérieure n’efface jamais un refus antérieur.

| Séances | Conditions | Captures acceptées | Réponses refusées |
|---|---|---:|---:|
| run1 | Première version du relevé ; arrêt sur une propriété absente | 0 | 0 |
| run2–5 | Observation, sans modifier la fenêtre | 24 | 8 |
| run6–8 | Préparation visuelle utilisée par les anciens outils | 24 | 0 |
| run9–12 | Observation avec relevé des fenêtres Windows | 24 | 8 |
| run13–14 | Restaurer, réduire, puis restaurer la fenêtre | 12 | 4 |
| Total | 14 séances fermées ; 13 séries complètes | 84 | 20 |

Le premier arrêt est conservé comme erreur de diagnostic, pas comme capture 1 × 1.
La version finale signale les propriétés absentes sans interrompre les sondages.
Ces petits groupes ne permettent pas de mesurer un taux de panne ni un effet protecteur de la préparation visuelle.

Dans run9, les huit refus correspondent à une fenêtre réduite, de surface utile 0 × 0.
Les propriétés de démarrage indiquent pourtant 1280 × 720. Elles ne suffisent pas à connaître l’état réel de la fenêtre.
Dans run4, cet état n’était pas encore relevé : son attribution reste ouverte.

| Essais run13 et run14 | Action | Fenêtre mesurée | Réponse JPEG et PNG |
|---|---|---|---|
| Vers 3 secondes | Restaurer | Non réduite, 1280 × 720 | Acceptée, 1280 × 720 |
| Vers 10 secondes | Réduire | Réduite, 0 × 0 | Refusée, 1 × 1 |
| Vers 20 secondes | Restaurer | Non réduite, 1280 × 720 | Acceptée, 1280 × 720 |

![Cockpit et instruments visibles avant réduction de la fenêtre, dans run13.](../images/lot122/run13/accepted/03-jpg.jpg)

Avant réduction : capture originale de 1280 × 720.

![Cockpit de nouveau visible après restauration de la même fenêtre, dans run13.](../images/lot122/run13/accepted/20-jpg.jpg)

Après restauration : le rendu redevient utilisable. Les quatre JPEG publiés de run13 et run14 ont été examinés visuellement.
Les 84 images acceptées ont passé le garde-fou automatique ; elles n’ont pas toutes été examinées visuellement.
Les images refusées ne sont pas agrandies ni présentées comme preuves visuelles.

## Refaire le diagnostic

1. Ouvrir PowerShell à la racine du dépôt.
2. Choisir un dossier de sortie qui n’existe pas encore.
3. Adapter les chemins de la commande à votre installation.
4. Lancer la commande suivante.

```powershell
python -m tools.capture_diagnosis `
  --fgfs "C:/Program Files/FlightGear 2024.1/bin/fgfs.exe" `
  --fg-root C:/Users/steve/FlightGear/Downloads/fgdata_2024_1 `
  --package D:/SW233-work/vis116/package `
  --scenery C:/Users/steve/FlightGear/Downloads/TerraSync `
  --output D:/SW233-work/vis122/replay `
  --window-cycle
```

5. Attendre la fermeture de la séance créée par l’outil.
6. Ouvrir `report.json` dans le dossier de sortie.
7. Vérifier que `completed` et `session_closed` valent `true`.
8. Comparer les dimensions et l’état `minimized` de la fenêtre visible pour chaque réponse.
9. Vérifier les refus dans `rejected` et les images acceptées dans `accepted`.

Avec `--window-cycle`, l’outil modifie uniquement la fenêtre visible du processus qu’il vient de créer.
Sans cette option, il observe la fenêtre sans la modifier. `--prepare-visuals` applique la préparation des anciens outils, dans cette séance dédiée.
Le code de sortie vaut **1** si une réponse est refusée, même si le diagnostic est complet.
Ainsi, les cycles contrôlés finissent avec `all_accepted: false`. Ils démontrent le défaut ; ils ne constituent pas une capture réussie.
Un port occupé ou plusieurs fenêtres visibles empêchent de commander une séance ambiguë.

## Preuves et explication technique

Consulter le [bilan des séances](../images/lot122/summary.json), le [cas spontané run9](../images/lot122/run9/report.json)
et les cycles [run13](../images/lot122/run13/report.json) et [run14](../images/lot122/run14/report.json).
Chaque sous-dossier publié contient son rapport et un extrait du journal réseau.
Les réponses refusées restent intactes dans des fichiers `.bin`, avec leur empreinte SHA-256 dans le rapport.
Une empreinte permet de vérifier qu’un fichier n’a pas changé.
Les autres images et journaux complets restent dans `D:/SW233-work/vis122` sur le poste d’essai.

Le [code FlightGear consulté](https://github.com/FlightGear/flightgear/blob/1a90b46e105f835299f85e63e735d4351850a60e/src/Network/http/ScreenshotUriHandler.cxx)
choisit une caméra selon l’ordre de rendu, puis lit la zone de rendu active pour produire l’image HTTP.
La zone de rendu, appelée *viewport*, détermine les dimensions lues.
Cette lecture explique pourquoi les dimensions de démarrage ne garantissent pas celles de la réponse.
La [référence de source](../images/lot122/source-review.json) identifie une révision de la branche 2024.1, sans certifier la provenance exacte du binaire installé.
L’instrumentation interne de la caméra n’a pas été exécutée.

## Suite et limites

Le rejet partagé reste inchangé. Les outils habituels n’ajoutent aucune reprise silencieuse.
Avant une capture manuelle, restaurer la fenêtre FlightGear et vérifier qu’elle affiche le simulateur.
Après un refus, conserver le rapport et lancer un nouvel essai identifié séparément.
Ne pas réétiqueter le premier essai comme réussi.

Restent ouverts : l’origine des réductions au lancement, l’attribution des anciens refus et la prévention explicite dans les lanceurs.
La reproduction sur d’autres postes, la revue vidéo exhaustive, les validations physiques et l’essai avec un lecteur débutant restent ouverts.
La version de l’appareil reste **0.1.0-alpha.33**. Ce lot ajoute un diagnostic ; il ne modifie pas le modèle.

Les 205 tests automatisés passent, dont huit tests du nouveau diagnostic. Les 67 paires FR/EN passent le contrôle de traduction.
