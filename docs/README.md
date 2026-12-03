# Manuel SW233 : choisir votre parcours

[English](en/README.md) · Français

**Public :** personnes qui utilisent, découvrent ou améliorent le modèle.
**But :** trouver la bonne page selon votre besoin.
**Avant de commencer :** pour essayer le planeur, disposer de FlightGear et suivre le guide d’installation.

Ce manuel accompagne un prototype en développement. La [version de travail](../VERSION) peut différer des paquets publiés.
La traduction se poursuit : consulter le [suivi des langues](i18n/README.md).

## Apprendre avec un tutoriel

Un tutoriel vous accompagne pour réussir une première activité.
Ouvrir l’[atelier débutant](atelier.md) pour découvrir le projet, puis le [sommaire illustré](construction/README.md).

Pour une activité de comparaison, suivre l’[atelier 36 : comparer le profil au manuel](construction/36-comparaison-a12.md).
Vous produirez une image qui superpose les deux profils sans étirer le dessin.
Cette image aide à repérer les écarts ; elle ne valide pas toutes les dimensions.

## Réaliser une tâche précise

Un guide pratique vous aide à obtenir un résultat lorsque vous connaissez déjà les bases.

| Tâche | Procédure |
|---|---|
| Installer le modèle | [Préparer et lancer un paquet](../INSTALL.md) |
| Proposer une correction | [Contribuer au projet](../CONTRIBUTING.md) |
| Vérifier une traduction | [Suivre une traduction](i18n/README.md#suivre-une-traduction--track-a-translation) |
| Préparer une publication | [Appliquer le versionnage SemVer](../VERSIONING.md) |

## Consulter une référence

Une référence donne une information précise, avec ses unités et ses limites.

| Information recherchée | Référence |
|---|---|
| Nom d’une pièce du train | [Glossaire français et anglais](i18n/glossaire.md) |
| Dimensions et repères utilisés | [Stations du manuel de maintenance](references/manuel-stations-369.md) |
| Origine d’un paramètre | [Sources du modèle](sources.md) |
| Règles de rédaction | [Guide français](guide-redaction.md) |
| Travaux restants | [Feuille de route](../ROADMAP.md) |
| Changements déjà enregistrés | [Historique](../CHANGELOG.md) |

Une station est une distance depuis un repère commun. Ne pas la confondre avec une coordonnée prise depuis une autre origine.
Les valeurs d’un exemple du manuel ne décrivent pas automatiquement tous les appareils.

## Comprendre le fonctionnement

Une explication présente les raisons d’un choix et les relations entre les pièces du projet.
Lire l’[architecture](architecture.md) pour distinguer le dessin visible, le calcul du vol et les commandes.
Lire les [méthodes de validation](validation.md) pour comprendre ce que les essais peuvent démontrer.
Le [suivi de rédaction](redaction/suivi.md) distingue relecture, contrôle automatique et essai avec un lecteur.

## Résoudre un problème

Commencer par le symptôme observé. Le dépannage explique quoi vérifier et quoi corriger.

| Symptôme | Où chercher |
|---|---|
| Python ou Pillow est introuvable | [Dépannage de l’installation](../INSTALL.md#dépannage) |
| Le dossier de sortie existe déjà | [Fabriquer un paquet neuf](../INSTALL.md#fabriquer-un-paquet-neuf) |
| Le programme ou le terrain est introuvable | [Vérifier les chemins](../INSTALL.md#vérifier-les-chemins-sans-démarrer) |
| Une ancienne version apparaît | [Dépannage de l’installation](../INSTALL.md#dépannage) |
| Une traduction suivie est signalée périmée | [Contrôler la traduction](i18n/README.md#suivre-une-traduction--track-a-translation) |

Si le problème persiste, [signaler un problème](https://github.com/steveprudhomme/sw233-flightgear/issues/new?template=bug_report.md).
Indiquer la version, les étapes suivies et le résultat observé.

## Suivre la conversion DITA

Les [premiers sujets DITA 1.3](dita/README.md) proposent des cartes et des sujets français et anglais.
DITA est un format de sources XML ; ce premier lot ne remplace pas les guides Markdown.
La conversion complète et la publication HTML ou PDF restent à réaliser.

## Vérifier ce parcours

Les cibles locales et les commandes des traductions sont contrôlées automatiquement.
Les essais avec un débutant et l’audit des pages publiées restent à réaliser.
L’organisation suit [Diátaxis](https://diataxis.fr/start-here/) ; elle ne constitue pas une certification ISO.
