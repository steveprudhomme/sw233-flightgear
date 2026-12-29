# SW233 — Le Schweizer SGS 2-33 pour FlightGear

[English](README.en.md) · **Gratuit, libre et open source — [GPL-3.0-only](LICENSE.md)**

SW233 reproduit le planeur biplace **Schweizer SGS 2-33 des Cadets de l’aviation royale du Canada** dans FlightGear.
Le projet permet d’essayer le modèle et d’apprendre à le construire avec un tutoriel illustré.

**Prototype expérimental.** Il fournit le planeur et ses outils ; il ne fournit ni FlightGear ni son décor.
Il ne remplace pas l’instruction au vol réel.

**[Essayer le modèle](INSTALL.md) · [Suivre le tutoriel](docs/construction/README.md) · [Voir les travaux prévus](ROADMAP.md)**

![Planeur jaune et bleu dans FlightGear, vu de trois quarts avant, avec deux occupants et la verrière fermée.](docs/images/lot63/crew-confirmed-0.jpg)

*Figure 1 — Candidat 0.1.0-alpha.8, capture FlightGear du lot VIS-63. La silhouette reste soumise à validation visuelle.*

## Ce qui fonctionne et ce qui reste prévu

| État | Fonctions et limites |
|---|---|
| **Présent** | Modèle extérieur, cockpit, instruments, deux occupants visibles et décoration jaune et bleue provisoire C-FYLP. |
| **Présent** | Verrière avant ouvrante au sol, listes de vérification FR/EN et réglage des charges des occupants. |
| **Présent** | Roue principale, patin et roues d’aile ; contrôles au sol documentés pour des conditions précises. |
| **Présent** | Gouvernail, profondeur, quatre aérofreins et quatre éléments d’aileron mobiles ; courses documentées. |
| **En cours** | Fidélité des formes, des dimensions et du vol selon le manuel et les photos. |
| **En cours** | Comparaisons dessus et face sur A1, vues natives du dessous ; suite des documents bilingues et du manuel. |

La porte arrière droite et la verrière avant s’ouvrent au sol. Leurs courses et plusieurs petites dimensions restent estimées.
La **livrée** désigne la décoration du planeur. SW233 est le nom du projet, pas celui du constructeur.
La [feuille de route](ROADMAP.md) distingue les tâches réalisées et les tâches ouvertes.

## Maturité et rythme du projet

La préversion contrôlée **0.1.0-alpha.29** corrige les [harnais portés](docs/construction/72-harnais-portes.md), après le [contour du panneau gris](docs/construction/71-contour-panneau.md).
Les contrôles automatisés et visuels décrits ont réussi ; l’acceptation visuelle et la validation de vol restent ouvertes.
Le fichier [VERSION](VERSION) indique la version de travail, qui peut différer des [paquets publiés](https://github.com/steveprudhomme/sw233-flightgear/releases).

Le projet avance par lots de corrections, avec des contrôles et des comptes rendus. Aucune cadence fixe de publication n’est annoncée.
Consulter l’[historique des changements](CHANGELOG.md) pour connaître les versions et leurs limites.
La silhouette, les terrains irréguliers, les ressorts visibles et la fidélité du modèle de vol demandent encore des vérifications.
Un contrôle réussi ne valide que les conditions décrites dans son compte rendu.

## Préparer un premier essai

| Prérequis | Ce qui est connu |
|---|---|
| Simulateur | FlightGear et ses données ; version 2024.1.7 vérifiée sous Windows. Essai natif Linux à faire. |
| Décor | CYJN, Saint-Jean-sur-Richelieu, pour le démarrage au sol documenté. |
| Construction du paquet | Git, Python 3.11 ou plus récent et Pillow 12.0.0. |
| Matériel | Un ordinateur capable d’exécuter FlightGear. Aucun minimum SW233 de mémoire, processeur, carte graphique ou disque n’est mesuré. |

Pour un paquet prêt à installer, ouvrir les [publications GitHub](https://github.com/steveprudhomme/sw233-flightgear/releases).
Choisir la préversion voulue et son archive SW233 dans **Assets**. Lire ses limites avant le téléchargement.
Les archives **Source code** contiennent les sources ; elles ne remplacent pas le paquet construit.
Le candidat de travail indiqué plus haut n’est pas nécessairement disponible en téléchargement.

Si vous disposez déjà des sources, passer au [guide d’installation](INSTALL.md).
Sinon, ouvrir PowerShell dans un dossier de travail, puis suivre ces quatre actions.

1. Copier les sources :

```powershell
git clone https://github.com/steveprudhomme/sw233-flightgear.git
```

2. Entrer dans le dossier :

```powershell
cd sw233-flightgear
```

3. Installer l’outil d’images :

```powershell
python -m pip install Pillow==12.0.0
```

4. Si le dossier de sortie n’existe pas, fabriquer le paquet :

```powershell
python tools/package.py --output "build/premier-essai"
```

**Résultat attendu :** `build/premier-essai` contient `Aircraft`, le lanceur et le manifeste qui décrit les fichiers.
Si ce dossier existe, choisir un autre nom. Le programme refuse de l’écraser.

Ces commandes préparent le paquet. Pour l’ouvrir dans FlightGear, [vérifier les chemins](INSTALL.md#vérifier-les-chemins-sans-démarrer), puis [démarrer](INSTALL.md#démarrer).
Le guide détaillé donne les options du lanceur et le dépannage par symptôme.

## Utiliser les commandes du modèle

| Action | Accès | Limite |
|---|---|---|
| Ouvrir la verrière avant | **SW233 → Verrière / Canopy**, ou poignée rouge | Au sol ; porte arrière fixe. |
| Lire les listes de vérification | **SW233 → Checklists / Listes** | Choisir **FR / EN** pour changer de langue. |
| Régler les charges | **SW233 → Occupants et centrage** | Au sol ; utiliser un point pour les décimales. |
| Masquer les personnages ou la livrée | Menu **SW233** | Masquer un personnage ne change pas sa masse. |

Les fiches [verrière](docs/construction/26-ouverture-verriere.md), [listes](docs/construction/05-listes.md) et [occupants](docs/construction/11-occupants.md) détaillent les gestes.
Le pavé numérique de saisie des charges reste suivi sous AUD-01d.
La réinitialisation complète a fermé FlightGear sur la machine d’essai. Relancer le simulateur en attendant le diagnostic.

## Choisir un guide et consulter les preuves

| Votre objectif | Accès |
|---|---|
| Choisir entre apprendre, agir, consulter et comprendre | [Manuel en ligne](docs/README.md) |
| Apprendre dès 10 ans | [Atelier débutant](docs/atelier.md) et [tutoriel illustré](docs/construction/README.md) |
| Lire hors ligne | [Manuel FR/EN : PDF, HTML, man et Info](docs/dita/publishing/README.md), sept sujets ; ateliers complets encore séparés |
| Vérifier les dimensions | [Cotes du manuel](docs/construction/29-dimensions-et-fuselage.md) et [comparaison A12 récente](docs/construction/40-retouches-profil.md) |
| Examiner les contacts au sol | [Pneu sur sept rampes](docs/construction/33-pneu-pentes.md) et [roues d’aile](docs/construction/35-roues-aile.md) |
| Examiner les instruments | [Essais illustrés du tableau](docs/construction/06-peinture.md) |
| Retrouver les méthodes et traductions | [Validation](docs/validation.md) et [suivi FR/EN](docs/i18n/README.md) |

Pour reconstruire le manuel, suivre le [guide de publication DITA](docs/dita/publishing/README.md).
La commande `python -m tools.manual_pdf` produit les quatre formats ; le guide fournit ses options et ses prérequis.
Aucun moteur LaTeX n’est requis. La conversion complète des ateliers reste distincte.

Les cotes écrites du manuel ont priorité sur les mesures prises dans les images.
Une capture immobilisée ne prouve pas le comportement en vol ou au roulage.
Les anciens nombres de tests et images restent liés à leur version.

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

## Contribuer, signaler un problème et suivre les changements

- Pour signaler un problème ou proposer une fonction, ouvrir un [ticket GitHub](https://github.com/steveprudhomme/sw233-flightgear/issues).
- Pour envoyer une correction, lire [CONTRIBUTING](CONTRIBUTING.md), puis ouvrir une [proposition de modification](https://github.com/steveprudhomme/sw233-flightgear/pulls).
- Pour participer aux échanges, respecter le [code de conduite](CODE_OF_CONDUCT.md).
- Pour suivre le projet, consulter [CHANGELOG](CHANGELOG.md), les [publications](https://github.com/steveprudhomme/sw233-flightgear/releases) et les [responsables](MAINTAINERS.md).

Les discussions techniques se font dans les tickets et propositions de modification. Aucun autre canal communautaire n’est indiqué ici.
Dans un signalement, préciser la version, les étapes suivies et le résultat observé.

La documentation suit le [guide de rédaction accessible](docs/guide-redaction.md).
La traduction et la [révision bilingue du code](docs/developpement/revision-code.md) avancent par étapes.
La relecture ne remplace pas un audit d’accessibilité ni un essai avec des lecteurs débutants.

| Dossier | Contenu |
|---|---|
| `src/SW233/` | Fichiers du planeur |
| `docs/` | Tutoriels, références et résultats de validation |
| `tools/` | Recettes de construction et outils de contrôle |
| `tests/` | Essais automatisés |
| `build/` | Résultats générés, exclus du suivi Git |

Le projet utilise [SemVer](VERSIONING.md) et [GPL-3.0-only](LICENSE.md).
Les ressources historiques FlightGear et JSBSim ne sont pas redistribuées ni relicenciées ici.
Les versions diffusées sous MIT conservent leur [notice historique](LICENSES/MIT-historical.txt).
Les fichiers produits avec une assistance IA demandent aussi une revue humaine, notamment aéronautique.

[Séparation du panneau de porte](docs/construction/62-peau-porte.md).
