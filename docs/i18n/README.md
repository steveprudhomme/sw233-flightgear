# Traductions du projet / Project translations

**Public :** contributeurs. **But :** garder les deux langues cohérentes.
**Audience:** contributors. **Goal:** keep both languages consistent.

## Organisation / Layout

Conserver les pages françaises à leur emplacement actuel. Ajouter `.en` avant `.md` pour les guides de la racine.
Keep French pages in their current locations. Add `.en` before `.md` for root-level English guides.

Placer les futurs chapitres anglais sous `docs/en/`. Ajouter des liens réciproques entre les deux langues.
Place future English chapters under `docs/en/`. Add links between both language versions.

Les recettes exécutables restent dans `docs/construction/`. Ne pas y placer une copie traduite des blocs exécutés.
Executable recipes remain in `docs/construction/`. Do not place translated copies of executed blocks there.

Les identifiants, chemins, propriétés et commandes restent inchangés. Traduire les explications, les légendes et les textes alternatifs.
Keep identifiers, paths, properties and commands unchanged. Translate explanations, captions and alternative text.

## Guides disponibles / Available guides

| Sujet / Subject | Français | English |
|---|---|---|
| Accueil / Project overview | [Accueil](../../README.md) | [Overview](../../README.en.md) |
| Installation / Installation | [Installer](../../INSTALL.md) | [Install](../../INSTALL.en.md) |
| Conduite / Conduct | [Conduite](../../CODE_OF_CONDUCT.md) | [Conduct](../../CODE_OF_CONDUCT.en.md) |
| Responsables / Maintainers | [Responsables](../../MAINTAINERS.md) | [Maintainers](../../MAINTAINERS.en.md) |
| Contribution / Contribution | [Contribuer](../../CONTRIBUTING.md) | [Contribute](../../CONTRIBUTING.en.md) |
| Versionnage / Versioning | [SemVer](../../VERSIONING.md) | [SemVer](../../VERSIONING.en.md) |
| Architecture / Architecture | [Architecture](../architecture.md) | [Architecture](../en/architecture.md) |
| Rédaction / Writing | [Guide](../guide-redaction.md) | [Guide](../en/guide-redaction.md) |
| Sommaire du tutoriel / Tutorial contents | [Sommaire](../construction/README.md) | [Contents](../en/construction/README.md) |
| Roulage en pente / Slope rolling | [Atelier34](../construction/34-roulage-pentes.md) | [Workshop34](../en/construction/34-roulage-pentes.md) |
| Résultats du roulage / Rolling results | [Rapport55](../validation/roulage-pentes-lot55.md) | [Report55](../en/validation/roulage-pentes-lot55.md) |
| Roues d’aile / Wing-tip wheels | [Atelier35](../construction/35-roues-aile.md) | [Workshop35](../en/construction/35-roues-aile.md) |

Les autres pages et le tutoriel complet ne sont pas encore traduits.
The remaining pages and the complete tutorial are not yet translated.

[Glossaire du train / Landing-gear glossary](glossaire.md) : premiers termes relus dans le manuel / initial terms reviewed against the manual.

## Inventaire / Inventory

L’[inventaire](inventaire.json) recense les fichiers suivis qui peuvent contenir du texte. Il ne prouve pas que chaque message a été examiné.
The [inventory](inventaire.json) lists tracked files that may contain text. It does not prove that every message has been reviewed.

Les images annotées doivent être examinées visuellement. Le texte incorporé dans une image peut échapper à l’inventaire.
Annotated images require visual review. Text embedded in an image may not appear in the inventory.

## Suivre une traduction / Track a translation

Le manifeste `traductions.json` associe chaque traduction à une empreinte du texte source.
The `traductions.json` manifest associates each translation with a source-text fingerprint.

Une empreinte est un nombre calculé à partir du texte. Un changement rend la traduction à vérifier ; il ne prouve pas qu’elle est incorrecte.
A fingerprint is a value calculated from the text. A change flags the translation for review; it does not prove it is wrong.

1. Modifier la page source. / Edit the source page.
2. Réviser sa traduction. / Review its translation.
3. Comparer les commandes et les liens. / Compare commands and links.
4. Actualiser l’empreinte seulement après relecture. / Update the fingerprint only after review.
5. Exécuter le contrôle. / Run the check.

```powershell
python -m tools.translations
```

**Résultat attendu :** aucune traduction suivie périmée, commande modifiée ou cible locale manquante.
**Expected result:** no tracked stale translation, changed command or missing local target.

Si un contrôle échoue, relire les deux pages. Ne pas actualiser seulement l’empreinte pour masquer une traduction oubliée.
If a check fails, review both pages. Do not only update the fingerprint to hide a missed translation.

Le contrôle ne valide pas la qualité linguistique, les ancres de titres ni les sites externes. La relecture humaine reste nécessaire.
The check does not validate language quality, heading anchors or external sites. Human review remains necessary.

Les règles de langage clair sont décrites dans le [guide français](../guide-redaction.md) et leur [adaptation anglaise](../en/guide-redaction.md).
Plain-language rules are described in the [French guide](../guide-redaction.md) and its [English adaptation](../en/guide-redaction.md).

Essai avec les lecteurs et audit des pages publiées : non réalisés. Ne pas annoncer une conformité globale.
Reader testing and published-page audits: not performed. Do not claim overall compliance.
