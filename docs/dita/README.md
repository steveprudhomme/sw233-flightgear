# Premiers sujets du manuel en DITA 1.3

[English](README.en.md) · Français · [Manuel](../README.md)

**Public :** contributeurs qui savent utiliser un terminal.
**But :** vérifier les premiers sujets XML du manuel avec les grammaires officielles OASIS.
**Avant de commencer :** disposer de Python 3.11 ou plus récent, de PowerShell et des sources du projet.

## Comprendre les trois niveaux

Diátaxis organise les besoins du lecteur : apprendre, réaliser une tâche, consulter et comprendre.
DITA 1.3 fournit des types de sujets XML et des cartes qui regroupent ces sujets.
Une publication transforme ensuite ces sources en pages ou en document à lire.

| Élément | Rôle dans ce premier lot |
|---|---|
| Sujet `concept` | Expliquer le paquet et orienter le lecteur |
| Sujet `task` | Donner les prérequis, les étapes, le résultat et le dépannage d’une procédure |
| Sujet `reference` | Décrire les options du lanceur |
| Carte `map` | Relier les sujets dans un ordre de lecture |
| DTD | Vérifier la structure XML autorisée ; DTD signifie définition de type de document |

Un type DITA ne correspond pas automatiquement à un seul besoin Diátaxis.
Par exemple, une tâche peut servir dans un tutoriel ou dans un guide pratique.
Une page Markdown bien organisée n’est pas, à elle seule, un document DITA.

## Ouvrir les sources

| Contenu | Français | English |
|---|---|---|
| Carte du manuel | [Carte française](fr/manual.ditamap) | [English map](en/manual.ditamap) |
| Accès selon le besoin | [Parcours](fr/parcours-manuel.dita) | [Paths](en/parcours-manuel.dita) |
| Explication du paquet | [Comprendre](fr/comprendre-paquet.dita) | [Understand](en/comprendre-paquet.dita) |
| Procédure de fabrication | [Préparer](fr/preparer-paquet.dita) | [Prepare](en/preparer-paquet.dita) |
| Options du lanceur | [Options](fr/options-lanceur.dita) | [Options](en/options-lanceur.dita) |

Ce premier lot contient seize fichiers XML, soit huit paires.
Les textes sont traduits intégralement dans ce périmètre. Les commandes et les identifiants restent identiques.
Les guides Markdown restent présents. Un lien vers un guide Markdown ne signifie pas que ce guide est converti.
Le [manifeste des sujets](topics.json) conserve leurs paires et les empreintes des pages sources relues.

## Récupérer les grammaires officielles

Le contrôle utilise **OASIS DITA 1.3, partie 2, édition technique avec Errata 02**, datée du 19 juin 2018.
La [spécification officielle](https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part2-tech-content/dita-v1.3-errata02-os-part2-tech-content-complete.html) fournit les grammaires.
Les grammaires restent intactes et hors du suivi Git. Le fichier [de provenance](grammars.json) conserve leur adresse et leurs empreintes.

Depuis PowerShell, à la racine du projet :

1. Si le dossier choisi existe déjà, choisir un autre nom.
2. Créer le dossier de travail :

```powershell
$ditaWork = "build/dita-validation"
New-Item -ItemType Directory -Path $ditaWork
```

3. Télécharger l’archive officielle :

```powershell
$ditaArchive = Join-Path $ditaWork "grammars.zip"
Invoke-WebRequest -Uri "https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part2-tech-content/dita-v1.3-errata02-os-part2-tech-content-complete-grammars.zip" -OutFile $ditaArchive
```

4. Vérifier l’empreinte de l’archive :

```powershell
if ((Get-FileHash -LiteralPath $ditaArchive -Algorithm SHA256).Hash.ToLowerInvariant() -ne "ace3aca803e8141feeaef180bc7dfdbb1744e7f5f776be45499194f03724c31b") {
    throw "Archive différente / Different archive"
}
```

5. Si l’empreinte correspond, extraire l’archive :

```powershell
Expand-Archive -LiteralPath $ditaArchive -DestinationPath (Join-Path $ditaWork "grammars")
```

**Résultat attendu :** le dossier extrait contient notamment `dtd/technicalContent/dtd/task.dtd` et les modules auxquels il fait référence.
Ne pas modifier une grammaire pour faire accepter un sujet invalide.

## Valider les fichiers

Exécuter le contrôle depuis la racine :

```powershell
python -m tools.dita_check --grammars "$ditaWork/grammars" --report "$ditaWork/validation.json"
```

**Résultat attendu :** `DITA : 16 fichiers / files; 8 paires / pairs`.
Le rapport JSON conserve les empreintes des sujets, l’édition, le moteur et les limites de validation.

Le contrôle compare d’abord les 127 fichiers de la copie officielle des DTD.
Il vérifie les langues, les liens locaux, les paires, les identifiants principaux et les blocs de commande.
Il demande ensuite au moteur XML de .NET, fourni avec PowerShell, de valider chaque fichier contre sa DTD.
La résolution des DTD utilise uniquement le dossier de grammaires vérifié, sans accès réseau.
La procédure ne nécessite pas de bibliothèque XML Python supplémentaire.

## Corriger un échec

| Symptôme | Action |
|---|---|
| Grammaire différente | Vérifier l’archive officielle et recommencer l’extraction dans un dossier neuf. |
| Relecture DITA requise | Comparer la page Markdown modifiée et les deux sujets DITA avant d’actualiser leur empreinte. |
| Commande différente | Comparer les deux langues et rétablir la même commande. |
| Lien local invalide | Corriger le chemin ou ajouter la cible attendue. |
| Élément XML refusé | Lire l’élément indiqué et sa définition dans la spécification OASIS. |
| PowerShell introuvable | Installer PowerShell ou rendre sa commande accessible depuis le terminal. |

Le contrôle ne corrige pas automatiquement les fichiers.
Conserver le français, l’anglais et les pages Markdown correspondantes dans le même changement.

## Résultats et limites

Le [rapport du premier lot](validation.json) consigne seize fichiers acceptés par les DTD officielles.
Deux essais négatifs confirment le refus d’une étape sans commande et d’un élément inconnu dans une carte.
Ces résultats concernent la structure et les contrôles nommés ; ils ne prouvent pas toute la qualité du contenu.

La conversion du manuel complet reste à faire. Un [premier PDF bilingue](../pdf/README.md) est disponible. Les quatre formats sont disponibles dans le [guide de publication DITA](publishing/README.md).
La publication transforme les liens Markdown en liens GitHub et conserve les accès dans les deux langues.
Il faudra ensuite vérifier la langue, les titres, le clavier, le contraste, l’écran étroit et une activité avec un débutant.
Les exigences WCAG, langage clair, STE et ISO restent distinctes de la validation XML.
Le tutoriel conserve son objectif de lecture de 10 ans.

## Retrouver les références

Les sections OASIS décrivent le [concept](https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part2-tech-content/archSpec/technicalContent/dita-concept-topic.html),
la [tâche stricte](https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part2-tech-content/archSpec/technicalContent/dita-task-topic.html)
et la [référence](https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part2-tech-content/archSpec/technicalContent/dita-reference-topic.html).
Le [guide du projet](../guide-redaction.md) précise les règles de rédaction à conserver.
