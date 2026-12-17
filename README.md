# Autonómne speleo RSS cez GitHub Actions

Tento balík patrí do repozitára `dankez/speleo-rss`.

## Ako to funguje
1. Muse pripraví nové položky do `rss-items.json`.
2. GitHub Actions spustí `generate_rss.py`.
3. Actions zapíše `boone-speleo-novinky.xml` späť do repozitára.
4. GitHub Pages zverejní RSS bez ďalšieho schvaľovania.

## Súbory
- `.github/workflows/update-rss.yml`
- `generate_rss.py`
- `rss-items.json`
- `boone-speleo-novinky.xml`

## Poznámka
Výber správ stále robí Muse. Actions len generuje a publikuje RSS, takže netreba token do chatu ani vlastný Linux.
