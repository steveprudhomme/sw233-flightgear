# Installer et lancer SW233

[English](INSTALL.en.md) · Français · [Manuel](docs/README.md)

**Public :** personnes qui veulent essayer le modèle sous Windows.
**But :** fabriquer un paquet, vérifier ses chemins et ouvrir la bonne copie dans FlightGear.
Un paquet est un dossier qui rassemble le planeur et les fichiers nécessaires à son lancement.

## Choisir un paquet ou les sources

Pour télécharger un paquet construit, ouvrir les [publications GitHub](https://github.com/steveprudhomme/sw233-flightgear/releases).
Choisir la préversion voulue, lire ses limites, puis télécharger son archive SW233 sous **Assets**.
Les archives **Source code** servent à fabriquer le paquet ; elles ne contiennent pas un paquet prêt à lancer.
La version de travail du README peut être plus récente que les archives publiées.

Si vous utilisez un paquet téléchargé :

1. Décompresser toute son archive dans un dossier neuf.
2. Vérifier que `launch.py`, `manifest.json` et `Aircraft` restent ensemble.
3. Installer Python si sa commande n’est pas disponible. Pillow n’est pas requis pour démarrer ce paquet.
4. Passer à [Vérifier les chemins sans démarrer](#vérifier-les-chemins-sans-démarrer).

Dans les commandes suivantes, remplacer `build/SW233 pret a voler` par le chemin réel du dossier décompressé.
Pour fabriquer le paquet depuis les sources, suivre plutôt les sections suivantes.

## Préparer

Disposer des sources du projet, de Python 3.11 ou plus récent, de FlightGear et de ses données.
Installer aussi le décor de CYJN, à Saint-Jean-sur-Richelieu.
Le paquet ne fournit ni FlightGear ni le décor.
Le [README](README.md#préparer-un-premier-essai) explique comment obtenir les sources.

Windows avec FlightGear 2024.1.7 a été vérifié. L’essai natif sous Linux reste à faire.

1. Dans l’Explorateur, ouvrir le dossier contenant `README.md` et `tools`.
2. Dans la barre d’adresse, écrire `powershell`.
3. Appuyer sur Entrée.

**Résultat attendu :** PowerShell s’ouvre dans la racine du projet, c’est-à-dire son dossier principal.
Les commandes suivantes partent de ce dossier.

## Fabriquer un paquet neuf

1. Installer l’outil d’images :

```powershell
python -m pip install Pillow==12.0.0
```

2. Si le dossier de sortie n’existe pas, fabriquer le paquet :

```powershell
python tools/package.py --output "build/SW233 pret a voler"
```

Si ce dossier existe déjà, choisir un autre nom dans la commande.
Le programme refuse d’écraser une destination existante.

**Résultat attendu :** le dossier contient `Aircraft/SW233`, les textures, la licence, `manifest.json`, `launch.py` et `start-sw233.cmd`.
Le manifeste décrit les fichiers et permet de détecter des modifications.
Le lanceur est le programme qui vérifie le paquet et ouvre FlightGear.

Pour déplacer le paquet, déplacer son dossier complet.
Conserver le lanceur à côté de `Aircraft` et de `manifest.json`.

## Vérifier les chemins sans démarrer

Les chemins ci-dessous correspondent à l’installation de Steve. Sur un autre ordinateur, les remplacer par les chemins réels.

| Option | Dossier ou fichier attendu |
|---|---|
| `--fgfs` | Le programme `fgfs.exe`, pas son raccourci |
| `--fg-root` | Le dossier des données FlightGear contenant `defaults.xml` et `version` |
| `--scenery` | Le dossier des scènes contenant le terrain de CYJN |

1. Adapter les trois chemins de la commande.
2. Exécuter la commande de vérification :

```powershell
python "build/SW233 pret a voler/launch.py" `
  --fgfs "C:/Program Files/FlightGear 2024.1/bin/fgfs.exe" `
  --fg-root "C:/Users/steve/FlightGear/Downloads/fgdata_2024_1" `
  --scenery "C:/Users/steve/FlightGear/Downloads/TerraSync" `
  --check
```

**Résultat attendu :** le terminal affiche `Paquet vérifié / Package verified` avec le chemin de votre paquet.
Il affiche aussi `Scène CYJN détectée / CYJN scenery detected` et la commande prévue.
L’option `--check` empêche l’ouverture de FlightGear.

Le contrôle examine les fichiers du paquet, les ressources et la présence d’un terrain près de CYJN.
Il ne télécharge rien et ne répare pas les fichiers.
Il ne prouve pas que toute la scène est complète : vérifier le paysage après le lancement.

## Démarrer

1. Si la vérification réussit, retirer `--check` de la commande précédente.
2. Exécuter la commande modifiée.
3. Lire le chemin du paquet affiché dans le terminal.

**Résultat attendu :** le planeur apparaît au sol à CYJN.
Le vent est nul et la date de démonstration est fixe, pour comparer les éclairages.
Aucune commande de vol automatique n’est activée. Le planeur ne décolle pas seul.

Pour commencer en vol, ajouter `--mode air` à la commande sans `--check`.
Le départ se fait à 5 000 pieds et 60 nœuds, sans pilote automatique ni réglage de compensation imposé.

Sous Windows, `start-sw233.cmd` accepte les mêmes options. Python doit être accessible depuis le terminal.
Après déplacement du paquet, utiliser les chemins réels à la place de ceux-ci :

```powershell
& "C:/Mon dossier/SW233/start-sw233.cmd" `
  --fgfs "C:/Program Files/FlightGear 2024.1/bin/fgfs.exe" `
  --fg-root "C:/Mon dossier/fgdata" `
  --scenery "C:/Mon dossier/TerraSync" --check
```

Un double-clic sans options ne configure pas les chemins. Utiliser le terminal pour lire les erreurs.
L’[atelier 12 illustré](docs/construction/12-installation.md) explique la fabrication et le déplacement du paquet.
Ses captures montrent une ancienne version du modèle.

## Contrôles dans FlightGear

1. Vérifier la présence de la piste et du terrain de CYJN.
2. Vérifier que les images du tableau de bord apparaissent.
3. Si l’appareil est arrêté au sol, ouvrir **SW233 → Occupants et centrage**.
4. Essayer les boutons **Solo 180/0**, **Biplace 180/180** et **Restaurer**, un à la fois.
5. Vérifier les commandes de profondeur, d’ailerons, de direction et d’aérofreins.

Le lanceur ne remplace pas les réglages du joystick.
Pour saisir une charge, utiliser les chiffres du haut du clavier et un point décimal.
Le comportement du pavé numérique reste suivi sous AUD-01d.
La [fiche des occupants](docs/construction/11-occupants.md) précise les limites des valeurs saisies.

## Dépannage

Les entrées suivantes décrivent des symptômes. Les mots exacts des erreurs peuvent différer selon l’outil.

| Message ou symptôme | Action |
|---|---|
| Python est introuvable | Vérifier que Python est installé et accessible depuis le terminal. |
| PIL ou Pillow est introuvable pendant la fabrication | Exécuter la commande d’installation de Pillow indiquée plus haut. Un paquet déjà fabriqué n’en a pas besoin pour démarrer. |
| Le dossier de destination existe déjà | Choisir un nouveau nom de dossier de sortie. |
| Un fichier du paquet est absent ou modifié | Reconstruire le paquet depuis les sources. Ne pas modifier les empreintes pour masquer le problème. |
| Le programme FlightGear est introuvable | Donner le chemin complet de `fgfs.exe`, pas celui d’un raccourci. |
| `defaults.xml` ou `version` est absent | Choisir la racine des données FlightGear, pas son dossier `Aircraft`. |
| Le terrain de CYJN est absent | Installer la zone dans le dossier de scènes indiqué. Relancer ensuite la commande avec `--check`. |
| L’océan apparaît malgré un contrôle réussi | Vérifier le chemin des scènes chargé dans FlightGear. Compléter le terrain manquant. |
| Une ancienne version apparaît | Relire le chemin après `Paquet vérifié / Package verified`. Fermer l’ancienne session avant de relancer le paquet voulu. |

Si le problème persiste, [signaler un problème](https://github.com/steveprudhomme/sw233-flightgear/issues/new?template=bug_report.md).
Donner la version, la commande utilisée, les étapes et le message exact.

## Développement et bancs

Cette section s’adresse aux contributeurs qui vérifient les sources.
Un banc est une procédure d’essai avec des conditions définies.

Depuis la racine du projet, exécuter les lignes suivantes dans l’ordre :

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m ruff check .
python tools/check_workbook.py build/livre-verifie
```

Si `build/livre-verifie` existe déjà, choisir un dossier neuf pour la reconstruction du tutoriel.
Sous Linux, remplacer l’exécutable de l’environnement par `.venv/bin/python`.
Cette adaptation ne constitue pas un essai natif de FlightGear sous Linux.

La version JSBSim autonome est fixée dans `requirements-dev.txt`. Elle peut différer de celle intégrée à FlightGear.
Consulter les [méthodes de validation](docs/validation.md) pour interpréter les résultats.

Le serveur HTTP est désactivé par défaut.
Pour un banc local dédié, ajouter `--http-port 18099`, puis suivre l’atelier 12.
Les empreintes détectent un changement ; elles ne prouvent pas l’authenticité d’un paquet.
Le champ `source_revision` indique le commit de base au moment de la fabrication.
Si les sources étaient modifiées, identifier aussi le paquet par ses empreintes.

## Ajouter la miniature et l’aperçu

**Avant de commencer :** disposer d’une capture JPEG native de FlightGear, d’au moins 1024 × 600 pixels.
L’image doit déjà exister. Le programme ne la télécharge pas.

Depuis la racine, fabriquer un paquet neuf avec le chemin de cette image :

```powershell
python tools/package.py --output build/avec-apercu --preview notes/selecteur/exterior.jpg
```

Si votre capture porte un autre nom, remplacer `notes/selecteur/exterior.jpg` dans la commande.
Sans `--preview`, le paquet reste utilisable, mais ne référence pas d’image d’aperçu.
L’[atelier 13](docs/construction/13-selecteur.md) montre la capture et le contrôle dans le lanceur.
La version minimale déclarée est 2024.1.7 ; aucune compatibilité antérieure n’est affirmée.

Les [anciens paquets](https://github.com/steveprudhomme/sw233-flightgear/releases) gardent leurs propres images et limites.
Consulter l’[historique](CHANGELOG.md) avant de comparer leurs formes au modèle de travail.

## Portée de cette révision

La révision DOC-60 du 3 décembre 2026 clarifie les consignes et conserve les options du lanceur.
Les textes affichés ont été comparés aux sources ; les commandes et liens locaux ont été relus dans les deux langues.
Aucun nouvel essai de lancement ni essai avec un débutant n’est revendiqué pour cette révision documentaire.

## Lire ou reconstruire le manuel

Le [manuel DITA FR/EN](docs/dita/publishing/README.md) fournit PDF, HTML5 local, pages man et GNU Info.
Ses sept sujets incluent une procédure illustrée. Les ateliers complets restent accessibles séparément.
La commande `python -m tools.manual_pdf` produit les quatre formats ; suivre le guide pour les options et les outils requis.
Aucun moteur LaTeX n’est requis. Cette publication documentaire ne lance pas FlightGear.
