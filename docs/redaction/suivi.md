# Suivre la révision de la documentation

[English](../en/redaction/suivi.md) · Français

**Public :** personnes qui révisent le projet. **But :** savoir ce qui a été relu et ce qui reste à essayer.
**Avant de commencer :** lire le [guide de rédaction](../guide-redaction.md) et identifier les fichiers du lot.

## Comprendre les états

La portée couvre toute la documentation, y compris les textes affichés dans FlightGear et les outils.
L’[inventaire des fichiers](../i18n/inventaire.json) repère les fichiers susceptibles de contenir du texte.
Il ne prouve pas que chaque phrase ou chaque image a été examinée.

| État | Ce qu’il prouve | Ce qu’il ne prouve pas |
|---|---|---|
| À relire | Le fichier est repéré | Son contenu n’est pas encore évalué |
| Relu | Le passage a été comparé aux règles du projet | L’utilisateur n’a pas encore essayé la tâche |
| Contrôlé automatiquement | Le contrôle nommé a réussi | La lecture, le sens et l’accessibilité complète restent à examiner |
| Essayé dans l’interface | Le parcours nommé a été réalisé dans les conditions indiquées | Les autres appareils et situations ne sont pas couverts |
| Essayé par un débutant | Une personne du public visé a suivi la tâche | Une personne ne représente pas tous les lecteurs |

Ces états décrivent des contrôles indépendants. Ne pas remplacer un état manquant par un résultat d’une autre colonne.
Les notices juridiques et les références originales conservent leur texte. Réviser leurs explications dans les guides du projet.

## Réviser par familles

| Famille | Fichiers ou accès | Prochain contrôle |
|---|---|---|
| Accueil et installation | [README](../../README.md), [installation](../../INSTALL.md) et versions anglaises | Quatre accès Diátaxis, dépannage par symptôme et parcours FR/EN |
| Manuel et tutoriel | [Sommaire](../construction/README.md), ateliers, guides et références | Public, prérequis, termes, étapes, résultats, preuves et images |
| Règles du projet | [Contribution](../../CONTRIBUTING.md), [rédaction](../guide-redaction.md), versionnage et conduite | Portée complète et vocabulaire stable |
| Notes de version | [Historique](../../CHANGELOG.md) et descriptions de publication | Problème résolu, effet visible, version, vérifications et limites |
| Formulaires GitHub | [Erreur](../../.github/ISSUE_TEMPLATE/bug_report.md), [proposition](../../.github/ISSUE_TEMPLATE/feature_request.md), [modification](../../.github/PULL_REQUEST_TEMPLATE.md) | Questions simples et équivalentes dans les deux langues |
| Aide et erreurs | Dialogues, listes, scripts Nasal et outils Python dans l’inventaire | Libellés réels, problème compréhensible et action corrective |
| Images et vidéos | Illustrations du tutoriel et preuves liées | Texte alternatif, légende, texte incorporé, sous-titres et équivalent textuel |

Une page peut contenir plusieurs types de contenu. Séparer la procédure, la référence et l’explication lorsque cela aide le lecteur.
Les images demandent un examen visuel : un inventaire de fichiers texte ne trouve pas toutes leurs annotations.

## Refaire les contrôles disponibles

Depuis la racine du projet, exécuter :

```powershell
python -m tools.translations
python tools/check.py
```

Le premier contrôle compare les traductions suivies, les blocs copiables et les cibles des liens locaux.
Le second vérifie les règles techniques des sources.
Ces commandes ne vérifient pas le dictionnaire STE, les sites externes, les contrastes ou la compréhension.

Si un contrôle échoue, corriger le texte concerné et sa traduction.
Ne pas changer une empreinte uniquement pour faire disparaître une erreur.

## Consigner chaque essai

Pour chaque essai, noter les informations suivantes :

| Information | Exemple de donnée à consigner |
|---|---|
| Page et version | Chemin du fichier et commit utilisé |
| Date et contexte | Date, navigateur ou FlightGear, taille de fenêtre |
| Tâche | Action précise demandée au lecteur |
| Contrôles | Liens, clavier, contraste, zoom, écran étroit ou compréhension |
| Résultat | Action réussie, difficulté observée ou contrôle non réalisé |
| Correction | Changement effectué et essai à refaire |

Sur une page publiée, vérifier la langue, l’ordre des titres et la navigation au clavier.
Vérifier aussi le contraste et la lecture sur un écran étroit, sans perte d’information.
Demander ensuite à un débutant de suivre une activité et d’expliquer son résultat avec ses mots.
Ne pas évaluer son niveau scolaire : améliorer le document.

## État du lot DOC-60

Le 3 décembre 2026, le guide français et anglais a été étendu à toute la documentation.
L’inventaire a été actualisé pour préparer les révisions, sans déclarer les fichiers anciens validés.
Le guide GNU Rebuild The Sky est une référence de rédaction ; ses contrôles ne sont pas des résultats SW233.

L’audit complet WCAG, la vérification complète STE et l’évaluation ISO restent ouverts.
Les essais de cette révision avec un débutant et sur les pages publiées restent à réaliser.
Les lots suivants consigneront leurs fichiers et résultats dans la [feuille de route](../../ROADMAP.md).

### DOC-60.3 — Accès et formulaires

Les deux README et les accès du manuel ont été relus selon les quatre besoins et le dépannage par symptôme.
Les trois modèles de formulaire GitHub présentent maintenant les questions en français et en anglais.
Les étapes de préparation du README donnent une action par étape.
Les commandes restent identiques entre les langues.

Les cibles locales, les ancres utilisées et le suivi des traductions ont été contrôlés.
Le rendu des formulaires GitHub et leur utilisation au clavier restent à essayer dans l’interface.
