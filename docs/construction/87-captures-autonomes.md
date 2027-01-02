# 87 — Protéger une capture sans lanceur

[English](../en/construction/87-captures-autonomes.md) · [Sommaire](README.md)

## But

Public : personne qui utilise les outils de capture avec Python et FlightGear.
Une séance est une instance de FlightGear. Son PID est le numéro de son processus.
Le port est le numéro utilisé pour joindre son service local.

Les 30 commandes autonomes demandent maintenant un raccord explicite à une séance.
Une commande sans raccord s’arrête avant de modifier les réglages du simulateur.
Les anciennes commandes de capture doivent recevoir les deux options présentées ci-dessous.

## Préparer la séance

1. Lance une séance dédiée avec le port HTTP choisi.
2. Ajoute `--prop:/sim/sw233/test-session-id=vis126-standalone` aux options de lancement.
3. Remplace cet identifiant par une valeur unique pour chaque nouvelle séance.
4. Repère le PID de cette instance dans le Gestionnaire des tâches de Windows.
5. Garde une seule fenêtre FlightGear visible et non réduite pour ce processus.

Attends la fin du chargement. Le raccord ne change pas l’identifiant d’une séance existante.
Les outils modifient ensuite leurs réglages de test : utilise une séance sans vol personnel en cours.

## Lancer une capture

Depuis la racine du dépôt, remplace le PID et le port par ceux de ta séance.
Le dossier `work` doit exister pour recevoir le journal des refus.
Le journal conserve la raison d’un refus ; il ne contient pas de capture acceptée.

```powershell
New-Item -ItemType Directory -Force work
$fgPid = 12345
python tools/airspeed_bench.py work/captures-autonomes --port 18347 --capture-pid $fgPid --capture-session-id vis126-standalone --capture-rejections work/refus-autonomes.jsonl
```

Résultat attendu : quatre images JPEG dans `work/captures-autonomes` et un code de sortie nul.
L’outil laisse FlightGear ouvert. Ferme ensuite la séance dédiée quand tes essais sont terminés.

Le lanceur `tools.legacy_native_suite` fournit déjà le raccord dans l’environnement de sa commande enfant.
N’ajoute pas les options de raccord à cette commande enfant : remplacer un contexte hérité est refusé.
Les lanceurs qui créent leur propre processus conservent leur contrôle par PID.

## Comprendre un refus

| Symptôme | Action |
|---|---|
| Options manquantes | Fournis `--capture-pid` et `--capture-session-id`. |
| Séance étrangère | Vérifie le port et l’identifiant de la séance dédiée. |
| Fenêtre absente ou réduite | Vérifie le PID et restaure toi-même la fenêtre avant un nouvel essai. |
| Arrêt après quelques images | Conserve le dossier incomplet et le journal ; utilise un nouveau dossier pour le prochain essai. |

Le raccord est vérifié avant les réglages, puis avant chaque demande d’image.
L’outil ne restaure pas la fenêtre et ne recommence pas automatiquement une capture refusée.
Les appels de lecture ordinaires et le diagnostic brut gardent leur comportement existant.

## Résultats du lot VIS-81.15

Plan commité avant le code : `04fd901`. Essais locaux sous Windows avec FlightGear 2024.1 et le modèle alpha.33 inchangé.

| Essai | Résultat | Images conservées |
|---|---|---:|
| Options absentes | Refus avant les réglages | 0 |
| Identifiant étranger | Refus avant les réglages | 0 |
| PID inexistant | Refus avant les réglages | 0 |
| Commande JPEG autonome | Réussite | 4 |
| Premier essai PNG | Arrêt sur fenêtre réduite ; cause de la réduction non établie | 7 |
| Nouvel essai PNG, dossier distinct | Réussite | 20 |
| Réduction volontaire après la première image | Refus de la capture suivante | 1 |
| Commande avec contexte du lanceur | Réussite | 4 |

Les trois séances créées par le banc sont fermées. Chaque commande autonome a laissé sa séance ouverte pour le banc.
Les 36 images ont passé le contrôle de contenu et reçu une empreinte SHA-256.
Deux images ont été examinées visuellement ; elles restent sombres et ne permettent pas une revue détaillée du modèle.
Le banc restaure explicitement sa fenêtre avant chaque séance d’essai. Le code de production ne la restaure jamais.
Les 224 tests automatisés passent, ainsi que l’aide des 30 commandes et les 12 tests ciblés après la dernière extension.

![Instrument de vitesse visible dans une capture JPEG sombre.](../images/lot126/ias-40.jpg)

JPEG reçu par la commande autonome. Le nom du fichier ne prouve pas l’exactitude de la vitesse affichée.

![Vue oblique sombre montrant la verrière et la jonction des ailes.](../images/lot126/root-junction.png)

PNG reçu lors du nouvel essai. Cette image confirme une scène non uniforme, sans valider sa géométrie.

Preuves : [première tentative](../images/lot126/native/report.json), [nouvel essai](../images/lot126/native-followup/report.json),
[contexte hérité](../images/lot126/native-followup/inherited/airspeed_bench/report.json), [images et empreintes](../images/lot126/images.json),
[aide des commandes](../images/lot126/cli.json), [premier banc](../images/lot126/native.py.txt) et [banc suivant](../images/lot126/followup.py.txt).
Les scripts de banc archivés contiennent les chemins du poste d’essai ; ce ne sont pas des commandes portables.

## Vérifications ouvertes

Le contrôle natif de fenêtre concerne Windows. Sur les autres plateformes, cette vérification reste indisponible.
La fenêtre peut changer après son contrôle ; le contenu reçu reste donc vérifié séparément.
Le PID et l’identifiant sont des garde-fous de test, pas une authentification de sécurité.
La matrice des 30 commandes est maintenant vérifiée dans [l’atelier 88](88-matrice-autonome.md).
Les autres postes et l’essai débutant restent à vérifier.
Les dimensions, le comportement de vol et la conformité globale aux normes ne sont pas validés par cet essai.

