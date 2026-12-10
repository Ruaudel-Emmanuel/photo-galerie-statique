# photo-galerie-statique

Site vitrine one-page pour un studio de photographie documentaire B2B.
HTML/CSS pur, aucune dépendance, déployable tel quel sur n'importe quel
hébergement statique (Caddy, nginx, GitHub Pages).

## Contenu

- `index.html` — page unique : accueil, galerie, tarifs, contact (anonymisé)
- `tests/` — tests de validation du HTML

## Déploiement

Copier `index.html` à la racine du site et servir le dossier `Photos/`
(à fournir séparément, non versionné pour des raisons de confidentialité).

```bash
python3 -m pytest tests/ -v
```

## Licence

MIT
