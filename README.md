# SW233 · Le Schweizer SGS 2-33 pour FlightGear

[English](README.en.md) · Français

SW233 est un modèle libre du planeur biplace **Schweizer SGS 2-33**, destiné au simulateur FlightGear.
Le projet vise une reproduction fidèle des appareils des Cadets de l’aviation royale du Canada.
SW233 est le nom du projet, pas la désignation du constructeur.

Cette page aide les personnes qui veulent essayer le modèle, suivre sa construction ou contribuer.
Aucune connaissance du code n’est nécessaire pour choisir un parcours.

Le [manuel](docs/README.md) propose quatre parcours : apprendre, réaliser une tâche, consulter une référence et comprendre.
Son [dépannage par symptôme](docs/README.md#résoudre-un-problème) aide à résoudre les problèmes courants.

## Par où commencer ?

| Votre objectif | Guide à ouvrir |
|---|---|
| Installer et essayer le planeur | [Installation sous Windows](INSTALL.md) |
| Apprendre à construire le modèle | [Atelier débutant, dès 10 ans](docs/atelier.md) |
| Retrouver une pièce ou une étape | [Sommaire du tutoriel illustré](docs/construction/README.md) |
| Examiner les travaux en cours | [Feuille de route](ROADMAP.md) |
| Lire les changements d’une version | [Historique des versions](CHANGELOG.md) |
| Trouver une traduction | [Guides en français et en anglais](docs/i18n/README.md) |

## Où en est le projet ?

**Le modèle reste un prototype expérimental.** La version de travail figure dans [VERSION](VERSION).
Elle peut contenir des changements absents des [paquets publiés](https://github.com/steveprudhomme/sw233-flightgear/releases).
La correction du profil, du nez et du patin est en cours dans le lot **VIS-58**.
Elle n’est pas encore entièrement validée.

Le prototype comprend une verrière avant ouvrante au sol, deux occupants visibles, des instruments et des listes de vérification bilingues.
Les deux roues d’aile et leurs contacts avec le sol sont construits.
La décoration jaune et bleue, appelée **livrée**, représente provisoirement C-FYLP.

La ressemblance de la verrière et de la silhouette reste à faire accepter.
Certaines dimensions proviennent du manuel de maintenance ; d’autres restent des estimations issues des photos.
Les terrains irréguliers et la déformation visible des ressorts ne sont pas validés.
Le modèle de vol exige encore des vérifications : ce projet ne sert pas à l’instruction au vol réel.

### Comparer le modèle au manuel

La comparaison ci-dessous montre les écarts avant VIS-58.
Elle aligne le dessin du manuel et le modèle sur les centres des deux roues.

![Trois panneaux de profil : dessin du manuel, projection du modèle et superposition. Le nez, la verrière et le patin présentent des écarts.](docs/images/lot57/a12-profile-fr.png)

*Figure 1 — Référence avant correction, lot VIS-57. Cette projection du modèle n’est pas une capture de FlightGear.*

L’[atelier 36](docs/construction/36-comparaison-a12.md) explique la méthode, les repères des pilotes et les limites du dessin.
Les cotes écrites du manuel ont priorité sur une mesure prise dans l’image.

## Préparer un premier essai

**Avant de commencer :** installer Git, Python 3.11 ou plus récent, FlightGear et ses données.
Le lancement au sol nécessite aussi le décor de CYJN, à Saint-Jean-sur-Richelieu.
Le [guide d’installation](INSTALL.md) explique les chemins à renseigner et les erreurs courantes.
FlightGear 2024.1.7 a été vérifié sous Windows. L’essai natif sous Linux reste à faire.

1. Ouvrir un terminal dans le dossier où créer le projet.
2. Copier les sources du projet :

```powershell
git clone https://github.com/steveprudhomme/sw233-flightgear.git
```

3. Entrer dans le dossier copié :

```powershell
cd sw233-flightgear
```

4. Installer l’outil d’images :

```powershell
python -m pip install Pillow==12.0.0
```

5. Fabriquer un paquet dans un dossier neuf :

```powershell
python tools/package.py --output "build/premier-essai"
```

**Résultat attendu :** le dossier `build/premier-essai` contient `Aircraft`, le lanceur et le manifeste qui décrit les fichiers.
Si ce dossier existe déjà, choisir un autre nom. Le programme refuse de l’écraser.

6. Suivre [Vérifier les chemins sans démarrer](INSTALL.md#vérifier-les-chemins-sans-démarrer).
7. Si les chemins sont valides, suivre [Démarrer](INSTALL.md#démarrer).

Ces étapes préparent le paquet. Elles ne lancent pas automatiquement FlightGear.
Le guide permet de vérifier les chemins avant d’ouvrir le simulateur.

## Utiliser les fonctions du modèle

| Action | Où la trouver | À savoir |
|---|---|---|
| Ouvrir la verrière avant | **SW233 → Verrière / Canopy**, ou poignée rouge | Ouverture au sol ; la course reste estimée. La porte arrière reste fixe. |
| Lire les listes de vérification | **SW233 → Checklists / Listes** | Choisir **FR / EN** pour changer de langue. |
| Régler les charges | **SW233 → Occupants et centrage** | Effectuer le réglage au sol. Utiliser un point pour les décimales. |
| Masquer les personnages ou la livrée | Menu **SW233** | Masquer un personnage ne remplace pas le réglage de sa masse. |

Les fiches [verrière](docs/construction/26-ouverture-verriere.md), [listes](docs/construction/05-listes.md) et [occupants](docs/construction/11-occupants.md) montrent les gestes et leurs limites.
Le pavé numérique pour la saisie des charges reste suivi sous AUD-01d dans la feuille de route.
La réinitialisation complète a fermé FlightGear sur la machine d’essai. Relancer le simulateur en attendant le diagnostic.

## Examiner les preuves et les limites

| Sujet | Dossier de référence |
|---|---|
| Dimensions du fuselage et des ailes | [Dimensions selon le manuel](docs/construction/29-dimensions-et-fuselage.md) |
| Profil, patin et position des pilotes | [Comparaison avec la page A12](docs/construction/36-comparaison-a12.md) |
| Roue principale sur une pente | [Essais du pneu sur sept rampes](docs/construction/33-pneu-pentes.md) |
| Roues aux extrémités des ailes | [Construction, essais et dimensions estimées](docs/construction/35-roues-aile.md) |
| Instruments et vues du cockpit | [Essais illustrés du tableau](docs/construction/06-peinture.md) |
| Ensemble des essais | [Méthodes de validation](docs/validation.md) |

Un essai réussi valide seulement les conditions décrites dans son dossier.
Une capture immobilisée ne prouve pas le comportement en vol ou au roulage.
Les anciens nombres de tests et les anciennes images appartiennent à leurs lots respectifs.
Consulter l’historique pour retrouver leur version.

### Vidéos des étapes précédentes

Ces vidéos montrent des versions anciennes. Elles servent de repères historiques, pas d’aperçus du modèle actuel.
Les liens directs restent utilisables lorsque le lecteur intégré n’apparaît pas.
Les annotations de ces archives restent en français.

<details>
<summary>Présentation du lot 40 · 28 secondes</summary>

<video id="visuel40" controls playsinline preload="none" width="960" style="max-width:100%" poster="https://github.com/steveprudhomme/sw233-flightgear/releases/download/visuals-40/spoilers-open.jpg" src="https://github.com/steveprudhomme/sw233-flightgear/releases/download/visuals-40/presentation-visuelle-40.mp4"></video>

Spoilers, instruments et occupants, appareil immobilisé.
[Ouvrir la vidéo MP4](https://github.com/steveprudhomme/sw233-flightgear/releases/download/visuals-40/presentation-visuelle-40.mp4).

</details>

<details>
<summary>Variomètre · 17 secondes</summary>

<video id="vario" controls playsinline preload="none" width="960" style="max-width:100%" poster="https://github.com/steveprudhomme/sw233-flightgear/releases/download/variometre-07/rentres.jpg" src="https://github.com/steveprudhomme/sw233-flightgear/releases/download/variometre-07/variometre-cyjn.mp4"></video>

Descente du planeur et effet des aérofreins.
[Ouvrir la vidéo MP4](https://github.com/steveprudhomme/sw233-flightgear/releases/download/variometre-07/variometre-cyjn.mp4).

</details>

<details>
<summary>Compas en virage · 30 secondes</summary>

<video id="compas" controls playsinline preload="none" width="960" style="max-width:100%" poster="https://github.com/steveprudhomme/sw233-flightgear/releases/download/compas-virages-05/nord.jpg" src="https://github.com/steveprudhomme/sw233-flightgear/releases/download/compas-virages-05/compas-en-virage.mp4"></video>

Lecture du compas pendant des virages à CYJN.
[Ouvrir la vidéo MP4](https://github.com/steveprudhomme/sw233-flightgear/releases/download/compas-virages-05/compas-en-virage.mp4).

</details>

<details>
<summary>Vol à CYJN · 1 minute 23 secondes</summary>

<video id="film" controls playsinline preload="none" style="max-width:100%" width="960" poster="https://github.com/steveprudhomme/sw233-flightgear/releases/download/demo-cyjn-02/SW233-CYJN-v2.jpg" src="https://github.com/steveprudhomme/sw233-flightgear/releases/download/demo-cyjn-02/SW233-CYJN-v2.mp4"></video>

Aérofreins vus du cockpit et du dessus, puis glissade et ficelle agrandie.
[Ouvrir la vidéo MP4](https://github.com/steveprudhomme/sw233-flightgear/releases/download/demo-cyjn-02/SW233-CYJN-v2.mp4).

</details>

## Contribuer et retrouver les sources

Pour signaler un problème, ouvrir un [ticket](https://github.com/steveprudhomme/sw233-flightgear/issues).
Préciser la version, les étapes suivies et le résultat observé.
Pour proposer une correction, lire le [guide de contribution](CONTRIBUTING.md) et le [code de conduite](CODE_OF_CONDUCT.md).

La documentation suit le [guide de rédaction accessible](docs/guide-redaction.md).
Il précise les références WCAG 2.2, langage clair canadien, programmes du Québec et Simple French.
La traduction et la [révision bilingue du code](docs/developpement/revision-code.md) avancent par étapes.
Une relecture ne remplace pas un audit d’accessibilité ni un essai avec des lecteurs débutants.

| Dossier | Contenu |
|---|---|
| `src/SW233/` | Fichiers du planeur |
| `docs/` | Tutoriels, références et résultats de validation |
| `tools/` | Recettes de construction et outils de contrôle |
| `tests/` | Essais automatisés |
| `build/` | Résultats générés, exclus du suivi Git |

Le projet utilise le [versionnage SemVer](VERSIONING.md) et la [licence GPL-3.0-only](LICENSE.md).
Les ressources historiques FlightGear et JSBSim ne sont pas redistribuées ni relicenciées ici.
Les versions diffusées sous MIT conservent leur [notice historique](LICENSES/MIT-historical.txt).
Les [responsables du projet](MAINTAINERS.md) supervisent les contributions.
Les fichiers produits avec une assistance IA demandent aussi une revue humaine, notamment aéronautique.
