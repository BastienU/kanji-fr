# Kanji en français

Quiz de kanji : on écrit le sens en français. Révisions espacées, série à retravailler, recherche par sens, lecture ou kanji collé, export et import de la progression. L'application fonctionne hors connexion une fois ajoutée à l'écran d'accueil de l'iPhone.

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
