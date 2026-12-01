# Kanji en français

Quiz de kanji : on écrit le sens en français. Catégorie « Composants » (radicaux et leurs formes selon la position), fiches avec radical, élément sonore et « on le retrouve dans », révisions espacées, série à retravailler, recherche par sens, lecture ou kanji collé, séries sur plusieurs niveaux, chrono par kanji avec pause, export et import de la progression. L'application fonctionne hors connexion une fois ajoutée à l'écran d'accueil de l'iPhone.

## Mise en ligne gratuite avec GitHub Pages

1. Crée un dépôt **public** sur GitHub, par exemple `kanji-fr`.
2. Envoie-y tous les fichiers de ce dossier, à la racine du dépôt.
3. Dans le dépôt, va dans **Settings > Pages**. Choisis **Source : Deploy from a branch**, puis la branche `main` et le dossier `/ (root)`, et enregistre.
4. Au bout d'une minute ou deux, le site est en ligne à l'adresse `https://<ton-pseudo>.github.io/kanji-fr/`.

## Installation sur iPhone

1. Ouvre l'adresse dans **Safari**, avec une connexion.
2. Touche **Partager**, puis **Sur l'écran d'accueil**.
3. Lance l'application une fois depuis l'icône pendant que tu as du réseau : c'est à ce moment-là qu'elle se met en cache.
4. Pour vérifier qu'elle marche hors connexion, passe en mode avion et relance-la.

L'application installée a son propre stockage, séparé de Safari et du site sur claude.ai. Pour récupérer ta progression, utilise **Copier mon code** sur l'ancien appareil, puis **Importer ce code** dans l'application.

## Mettre à jour l'application

1. Modifie les fichiers.
2. Change la valeur de `VERSION` dans `sw.js`, par exemple `kanji-fr-v2`.
3. Pousse les modifications sur GitHub.

Sur l'iPhone, la nouvelle version s'affiche au deuxième lancement avec du réseau : le premier lancement télécharge la mise à jour, le second l'affiche.

## Régénérer les données de radicaux et composants

Les composants et les informations ajoutées aux fiches sont produits par `tools/build_data.py`, qui les injecte dans `index.html` entre les marqueurs `// <données générées>`.

```bash
python tools/build_data.py <kanjium>/data/source_files <jisho-data>/data/kanjidic2.xml
```

Les sens, explications et histoires sont écrits à la main : composants dans le script, kanji de 1re année dans `index.html`, kanji de 2e année dans `tools/annee2.txt`. Les lectures de la 2e année viennent de KANJIDIC2.

## Sources et licence des données

- [kanjium](https://github.com/mvf/kanjium) : radicaux, formes selon la position, éléments sonores, décomposition des kanji. Licence [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
- [KANJIDIC2](https://www.edrdg.org/wiki/index.php/KANJIDIC_Project), de l'Electronic Dictionary Research and Development Group (EDRDG) : liste des kanji usuels et sens en français des exemples (traductions d'Alain Thierion). Licence [CC BY-SA 4.0](https://www.edrdg.org/edrdg/licence.html), copie utilisée : [jisho-data](https://github.com/Kimtaro/jisho-data).

Les données générées dans `index.html` sont donc diffusées sous la même licence CC BY-SA 4.0.
