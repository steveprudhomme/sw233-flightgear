# Lire et reconstruire le manuel PDF

[English](README.en.md) · [Manuel en ligne](../README.md)

**Public :** contributeurs qui savent utiliser un terminal.
**But :** lire les premiers sujets hors ligne ou reconstruire leur PDF.

## Lire le manuel

- [Manuel français — PDF, 5 pages](manuel-fr.pdf)
- [English manual — PDF, 5 pages](manuel-en.pdf)
- [Source LaTeX française](manuel-fr.tex)
- [English LaTeX source](manuel-en.tex)

Le PDF contient quatre sujets : les parcours, la préparation du paquet, les options du lanceur et l’explication du paquet.
Les ateliers illustrés sont accessibles par des liens. Ils ne sont pas reproduits intégralement dans ce premier PDF.
Les liens externes nécessitent Internet. Les liens internes et le sommaire fonctionnent dans le PDF.

![Page française présentant les six options du lanceur dans un tableau lisible.](apercu-fr.png)

*Figure 1 — Les options gardent leurs deux tirets. Le tableau distingue la valeur attendue et la limite.*

## Reconstruire les deux langues

**Prérequis :** Python 3.11 ou plus récent, PowerShell et XeLaTeX dans le chemin des commandes.
Cette édition utilise TeX Live 2026 déjà installé. Aucune distribution supplémentaire n’a été installée.
Les modules requis sont `geometry`, `fontspec`, `babel`, `longtable`, `array`, `fvextra` et `hyperref`.
Les polices sont TeX Gyre Heros et Latin Modern Mono.

1. À la racine du projet, ouvrir PowerShell.
2. Selon le [guide DITA](../dita/README.md), récupérer les grammaires officielles.
3. Valider les sources :

```powershell
python -m tools.dita_check --grammars "build/dita-validation/grammars"
```

4. Générer les sources LaTeX et les PDF :

```powershell
python -m tools.manual_pdf --output "build/manual-pdf" --revision ed03433
```

**Résultat attendu :** deux fichiers `.tex`, deux PDF et `build.json` dans le dossier choisi.
Le programme lance XeLaTeX deux fois. Il refuse les éléments DITA non pris en charge, les caractères manquants et les débordements horizontaux.
Le dossier de sortie est réservé à cette reconstruction : ses fichiers de même nom sont remplacés.

La révision `ed03433` fixe les destinations GitHub des liens Markdown.
Pour une nouvelle édition, choisir une révision publiée contenant les pages liées.
Les sources DITA locales fournissent le texte. La [preuve de vérification](verification.json) conserve leurs empreintes.
Les dates internes du PDF peuvent varier entre deux compilations ; les octets ne sont pas garantis identiques.
Pour modifier le texte, corriger les sujets DITA FR/EN, puis reconstruire. Les fichiers `.tex` livrés sont générés.

## Résoudre un problème

| Symptôme | Action |
|---|---|
| XeLaTeX absent | Rendre la commande de l’installation TeX disponible dans le terminal. |
| Module TeX absent | Consulter le journal de compilation et installer le module indiqué avec votre distribution. |
| Élément DITA refusé | Étendre le convertisseur et vérifier le rendu avant d’utiliser cet élément. |
| Lien GitHub introuvable | Vérifier que la révision publiée contient la page liée. |
| Accents incorrects | Vérifier l’encodage UTF-8 des sources, puis comparer le texte extrait et chaque page. |

## Vérifications et limites

Les cinq pages de chaque langue ont été rendues et relues visuellement.
Les commandes et les six options ont été retrouvées exactement dans le texte extrait.
Les liens externes pointent vers les bons fichiers FR/EN. Les signets et le sommaire sont présents.
La compilation ne signale ni caractère manquant ni débordement horizontal.

Le PDF possède une langue déclarée et du texte sélectionnable. Il ne possède pas de structure balisée PDF/UA.
Aucun audit PDF/UA, WCAG, lecteur d’écran ou essai débutant n’a été réalisé.
Le manuel Markdown reste disponible pour un autre mode de lecture.
La conversion complète des ateliers et leur publication accessible restent à poursuivre.
