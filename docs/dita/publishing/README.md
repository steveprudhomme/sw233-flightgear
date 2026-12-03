# Publier le manuel depuis DITA

[English](README.en.md) · [Sources et grammaires](../README.md)

**Public :** contributeurs qui savent utiliser un terminal.
**But :** produire les quatre formats depuis une carte DITA, en une commande par langue.

## Lire les éditions

| Format | Français | English |
|---|---|---|
| PDF | [Manuel](../published/fr/pdf/manual-fr.pdf) | [Manual](../published/en/pdf/manual-en.pdf) |
| HTML local | [Sommaire](../published/fr/html5/index.html) | [Contents](../published/en/html5/index.html) |
| GNU Info | [Manuel Info](../published/fr/info/manual.info) | [Info manual](../published/en/info/manual.info) |
| man | [Commande de publication](../published/fr/man/sw233-manual.1) | [Publication command](../published/en/man/sw233-manual.1) |

Télécharger le dossier de la langue pour lire le HTML hors ligne. Conserver ses images et ses feuilles de style.
Chaque dossier `man` contient aussi `sw233-package.1` et `sw233-launch.1`.
Ces noms désignent des pages de référence, pas de nouvelles commandes exécutables.

## Comprendre le périmètre

Chaque carte contient sept sujets. Les quatre sujets de l’ancien PDF sont conservés.
Trois sujets ajoutent une illustration, la commande de fabrication et la commande de publication.
Les ateliers restent accessibles par des liens GitHub. Leur contenu complet n’est pas encore converti en DITA.
Les liens vers ces ateliers nécessitent Internet. Les sujets inclus, leurs images et leur navigation restent locaux.

Le PDF utilise DITA-OT PDF2 et Apache FOP. Le HTML utilise DITA-OT HTML5.
Les références de commandes DITA alimentent les pages roff.
Le convertisseur produit Texinfo, puis `texi2any --info` produit GNU Info.
Texinfo est ici un format intermédiaire : aucun moteur TeX ou LaTeX n’est exécuté.

## Préparer les outils

- Python 3.11 ou plus récent et PowerShell, pour les contrôles XML du projet.
- Les [grammaires officielles DITA 1.3](../README.md#récupérer-les-grammaires-officielles), intactes.
- Java 17 ou plus récent et [DITA-OT 4.3.5](https://github.com/dita-ot/dita-ot/releases/tag/4.3.5).
- Texinfo, GNU Info et groff, pour produire et relire les formats de terminal.

Cette reconstruction utilise Ubuntu 24.04 dans WSL, Java 17, Texinfo 7.1 et groff 1.23.0.
DITA-OT 4.3.5 inclut Apache FOP 2.11. Le [fichier de provenance](toolchain.json) fixe l’archive et son empreinte.
Ces versions décrivent les outils vérifiés ; elles ne prétendent pas être les plus récentes.
Sous Windows, `--wsl Ubuntu` exécute les moteurs dans cette distribution existante.
Sans cette option, les moteurs doivent être accessibles directement sur l’ordinateur.

## Produire une édition

À la racine du projet, adapter les deux chemins des outils. Choisir un dossier de sortie qui n’existe pas.
La révision `c4c8b25` fixe les destinations GitHub des guides liés ; elle ne remplace pas les sources DITA locales.

Français :

```powershell
python -m tools.manual_pdf --language fr --output "build/manual-fr" --dita-home "D:/SW233-work/docs-70/toolkit/dita-ot-4.3.5" --grammars "D:/SW233-work/docs-61/grammars" --revision c4c8b25 --wsl Ubuntu
```

English :

```powershell
python -m tools.manual_pdf --language en --output "build/manual-en" --dita-home "D:/SW233-work/docs-70/toolkit/dita-ot-4.3.5" --grammars "D:/SW233-work/docs-61/grammars" --revision c4c8b25 --wsl Ubuntu
```

**Résultat attendu :** `COMPLETE`, `publication.json` et les dossiers `pdf`, `html5`, `man`, `info`, `source` et `logs`.
Ces dossiers se trouvent sous `fr` ou `en`. `--language all` produit les deux langues en une exécution.
La commande historique `tools.manual_pdf` est conservée. Elle produit désormais tous les formats demandés.
Une sortie existante est refusée. Un échec conserve `INCOMPLETE` et ne crée pas `COMPLETE`.
Les journaux et les empreintes permettent de vérifier la reconstruction. Les dates internes peuvent changer les octets du PDF.

## Vérifier la publication

1. Lire le rapport XML. Distinguer XML bien formé et validation contre les DTD officielles.
2. Ouvrir chaque PDF. Vérifier les accents, les commandes, les signets, les liens et l’image avec sa légende.
3. Couper le réseau du navigateur. Ouvrir `html5/index.html`, suivre les liens locaux et utiliser le clavier.
4. Dans un terminal compatible, lire les pages et le manuel Info :

```sh
groff -Kutf8 -Tutf8 -man fr/man/sw233-manual.1
info --file fr/info/manual.info --node Top
```

5. Comparer les résultats avec la [preuve de vérification](verification.json).

Les cinq tests ciblés se lancent avec :

```powershell
python -m unittest discover -s tests -p test_manual_publication.py
```

## Modifier les sources

Modifier les sujets FR/EN ensemble, puis reconstruire. Ne pas corriger directement les fichiers publiés.
Les cartes sont `docs/dita/fr/manual.ditamap` et `docs/dita/en/manual.ditamap`.
Les illustrations sources sont dans `docs/dita/assets`. Chaque image exige une description et une légende.
Le style PDF se trouve dans `publishing/pdf`. Le style HTML se trouve dans `publishing/manual.css`.
La conversion man exige les rubriques syntaxe, options et exemples dans les références de commandes.
Le convertisseur Info refuse un élément inconnu pour éviter une perte silencieuse de contenu.

## Résoudre un problème

| Symptôme | Action |
|---|---|
| Dossier déjà présent | Choisir un nouveau dossier de sortie. |
| DITA-OT absent ou version différente | Vérifier `--dita-home` et l’archive 4.3.5. |
| Moteur en échec | Lire le journal du format dans `logs`. |
| Image ou page HTML manquante | Restaurer la ressource locale et reconstruire. |
| Élément Info inconnu | Ajouter une conversion testée avant de publier cet élément. |
| Lien vers un atelier inaccessible | Vérifier Internet et la révision GitHub choisie. |

## Limites

La validation des DTD ne prouve pas la qualité de tous les contenus.
Le PDF n’est pas balisé PDF/UA. Aucun audit global WCAG, STE ou ISO ni essai débutant n’est revendiqué.
Le tutoriel conserve sa cible de lecture de 10 ans ; cette page technique s’adresse aux contributeurs.
La conversion complète des ateliers reste un travail distinct.
