# Vérifier la fenêtre avant une capture

[English](../en/construction/84-fenetre-capture.md) · [Parcours](README.md)

**Public :** personnes qui utilisent les bancs de vérification.
**But :** arrêter un essai avant une capture si sa fenêtre est réduite ou inutilisable.
**Prérequis :** Windows, FlightGear 2024.1.7, le paquet SW233 alpha.33 et Python avec les dépendances du projet.

## Ce qui change

Le [diagnostic précédent](83-diagnostic-captures.md) a reproduit les images 1 × 1 lorsque la fenêtre FlightGear était réduite.
Le contrôle partagé lit maintenant les fenêtres du processus créé par le lanceur.
Un processus est une instance du programme en cours d’exécution. Son identifiant est appelé PID.

Le contrôle exige une seule fenêtre visible, non réduite, d’au moins 320 × 180 pixels.
Il refuse une fenêtre absente, ambiguë, réduite ou trop petite. Il ne restaure et n’active aucune fenêtre.
Le message explique le refus en français et en anglais. Le lanceur ferme sa séance et conserve le constat.
Une capture refusée n’est jamais reprise silencieusement.

| Outil | Contrôle ajouté |
|---|---|
| `legacy_native_suite` | Avant le démarrage de chacun des outils enfants |
| `cable_bench` et `aerotow_bench` | Avant le scénario, puis avant chaque capture de leur séance |
| `rolling_session` | Après la fin du chargement, puis avant les captures initiale et finale |
| `Session(port, capture_pid=...)` | Avant chaque requête d’image de cette séance liée à un processus |

Les quatre lanceurs demandent une fenêtre normale sans activation au démarrage.
Cette demande ne garantit pas son état ultérieur : le contrôle reste nécessaire.
Le roulement attend désormais `initialized` et `sceneryloaded` avant de poursuivre.

Une séance sans `capture_pid` garde le contrôle des images reçues, mais ne reçoit pas ce contrôle Windows supplémentaire.
Les anciens outils enfants ont un contrôle préalable au lancement, pas un contrôle de fenêtre avant chacune de leurs requêtes directes.
Une réduction après ce contrôle peut donc encore provoquer un refus par le garde-fou des images.
Sur une autre plateforme, le rapport indique `unsupported` ; le contrôle des images reste actif.

## Lancer un essai

1. Ouvrir PowerShell à la racine du dépôt.
2. Choisir un dossier de sortie qui n’existe pas encore.
3. Adapter les chemins de cette commande à votre installation.
4. Lancer la commande.

```powershell
python -m tools.legacy_native_suite `
  --fgfs "C:/Program Files/FlightGear 2024.1/bin/fgfs.exe" `
  --fg-root C:/Users/steve/FlightGear/Downloads/fgdata_2024_1 `
  --package D:/SW233-work/vis116/package `
  --scenery C:/Users/steve/FlightGear/Downloads/TerraSync `
  --output D:/SW233-work/vis123/replay `
  --only visual_demo
```

5. Garder la fenêtre de test visible et non réduite pendant l’essai.
6. Attendre la fermeture de cette séance.
7. Ouvrir `visual_demo/report.json` dans le dossier de sortie.
8. Vérifier `window_preflight.status`, `passed` et `session_closed`.

`ready` signifie que la fenêtre était utilisable au moment du contrôle.
`rejected` indique un refus. Le rapport conserve le PID, les dimensions et l’état des fenêtres observées.
Le lancement d’un outil enfant n’a pas lieu si le contrôle préalable refuse la fenêtre.
`session_closed: true` confirme la fermeture du processus créé par ce lanceur.

## Comprendre un refus

| Message | Action suivante |
|---|---|
| `Fenêtre réduite / Minimized window` | Conserver le rapport ; garder la fenêtre non réduite lors d’un nouvel essai identifié séparément |
| `Fenêtre absente ou ambiguë / Missing or ambiguous window` | Vérifier que le processus possède une seule fenêtre visible avant un nouvel essai |
| `Fenêtre trop petite / Window too small` | Prévoir une fenêtre d’au moins 320 × 180 pixels pour le prochain essai |
| `unsupported` | Consulter les dimensions des images ; le contrôle Windows n’a pas été exécuté |

Le lanceur ferme sa séance après un refus. Le nouvel essai doit utiliser un autre dossier.
Ne pas remplacer le rapport refusé par un résultat réussi.
Le diagnostic `capture_diagnosis` conserve son accès brut : il doit pouvoir reproduire les défauts.

## Vérifications effectuées

Le plan VIS-81.12 a été commité avant réalisation : `347a130`.
Huit séances FlightGear ont été créées puis fermées. Les [conditions d’essai](../images/lot123/method.json) distinguent les interventions du banc.

| Essai | Résultat observé |
|---|---|
| Cycle normal, réduit, restauré | Respectivement 1, 0 et 1 requête HTTP ; le refus précède la requête d’image |
| Lanceur avec réduction provoquée | Refus avant le démarrage de l’outil enfant ; aucune image |
| Lanceur sans intervention | Fenêtre réduite constatée ; refus conservé, aucune image |
| `visual_demo`, fenêtre préparée | Sept scènes, 224 images valides ; réglages restaurés |
| Câble au sol, fenêtre préparée | Scénario terminé, quatre images valides |
| Câble aérien avec cible artificielle au sol | Scénario terminé, six images valides ; aucun vol remorqué qualifié |
| Roulement initial | Refus de fenêtre conservé ; aucun résultat physique accepté |
| Roulement après attente d’initialisation | Scénario terminé, deux images valides et 180 échantillons |

Dans les quatre scénarios positifs, le banc restaure explicitement la fenêtre avant le contrôle pour fixer la condition d’essai.
Cette intervention ne fait pas partie du code de production. Elle ne transforme pas les essais précédents en réussites.
Les fenêtres ambiguës, absentes ou trop petites sont testées automatiquement, sans reproduction native de ces trois cas.

![Cockpit et instruments visibles lors de la capture normale du cycle contrôlé.](../images/lot123/window-cycle/normal.jpg)

Fenêtre normale : une requête d’image, suivie d’une capture valide.

![Cockpit visible après la restauration explicitement demandée par le banc de test.](../images/lot123/window-cycle/restored.jpg)

Après restauration par le banc : une nouvelle requête réussit. Entre ces deux images, le refus n’a envoyé aucune requête d’image.

Consulter le [rapport du cycle](../images/lot123/window-cycle/report.json), le [refus préalable](../images/lot123/launcher-minimized/visual_demo/report.json)
et le [rapport des sept scènes](../images/lot123/launcher-restored/visual_demo/report.json).
Au total, 238 images passent les contrôles automatiques. Sept images sont examinées et [publiées avec leurs empreintes](../images/lot123/selection.json).
Les autres images et journaux complets restent dans `D:/SW233-work/vis123` sur le poste d’essai.
Les rapports natifs précèdent une reformulation du conseil final dans le message d’erreur ; la raison du refus reste identique.

## Limites et suite

L’origine des réductions spontanées au lancement reste inconnue. Une demande de fenêtre normale n’a pas empêché tous les refus observés.
L’état peut changer entre le contrôle et la capture ; le garde-fou des images reste donc indispensable.
L’extension du contrôle à chaque requête directe des anciens outils reste à faire.
La reproduction sur un autre poste, l’attribution des anciens refus et l’essai avec un lecteur débutant restent ouverts.
La revue vidéo complète et les validations physiques restent ouvertes. La version de l’appareil reste **0.1.0-alpha.33**.

Les 212 tests automatisés réussissent. Le contrôle des traductions vérifie 68 paires FR/EN.
