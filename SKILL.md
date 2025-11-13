---
name: mealie-recipe-importer
description: Import recipes from Mealie JSON format or text into recipe-database.md for the whole-food-meal-planner skill. Use when importing recipes from Mealie, converting recipe formats, adding new recipes to the database, or migrating recipes from other sources. Supports automatic categorization, nutrition parsing, and format validation.
---

# Mealie Recipe Importer

Konvertiert Mealie JSON-Rezepte (Schema.org Recipe format) in das recipe-database.md Format für den whole-food-meal-planner skill.

## Quick Start

**Standard-Import:**
```bash
# Einzelnes Rezept importieren
python3 scripts/convert_mealie.py input.json

# An bestehende Datenbank anhängen
python3 scripts/convert_mealie.py input.json --append

# Kategorie manuell festlegen
python3 scripts/convert_mealie.py input.json --category "FRÜHSTÜCK" --append
```

**Workflow:**
1. Mealie JSON exportieren oder bereitstellen
2. Conversion-Script ausführen
3. Output überprüfen und ggf. anpassen (Meal Prep Details)
4. In recipe-database.md integrieren

## Features

### Automatische Konvertierung
- **JSON → Markdown:** Vollständige Formatkonvertierung
- **Kategorisierung:** Auto-Erkennung basierend auf Keywords
- **Nährwerte:** Extraktion und Formatierung
- **Zubereitungszeit:** ISO 8601 → Lesbar (PT10M → 10 Min)

### Kategorien

**Auto-Detection:**
- **FRÜHSTÜCK:** overnight, oats, porridge, chia, pudding
- **MITTAGESSEN & ABENDESSEN:** Default für Hauptgerichte
- **DRESSINGS & SAUCEN:** dressing, sauce, vinaigrette, tahini
- **SNACKS & EXTRAS:** snack, riegel, geröstet

**Manuelle Override möglich via `--category` Flag**

### Integration mit whole-food-meal-planner

Der Output ist direkt kompatibel mit:
- External recipe database support (`recipe-database.md` in Project)
- Bundled recipe database (`references/recipe-database.md`)
- Nährwert-Verifikation via `verify_nutrition.py`
- Meal Plan Generation

## Script Reference

### convert_mealie.py

**Parameters:**
```
input              Input Mealie JSON file (required)
--output FILE      Output file (default: recipe-database.md)
--append           Append to existing file
--category CAT     Force category (optional)
```

**Examples:**
```bash
# Neu erstellen
python3 scripts/convert_mealie.py recipe.json

# Anhängen an bestehende DB
python3 scripts/convert_mealie.py recipe.json --append --output /path/to/recipe-database.md

# Kategorie überschreiben
python3 scripts/convert_mealie.py dessert.json --category "SNACKS & EXTRAS" --append
```

## Post-Conversion Review

**Checkliste nach Import:**
1. **Meal Prep Details:** Generic placeholder anpassen
   - Haltbarkeit spezifizieren
   - Lagerungshinweise hinzufügen
   - Aufwärm-Tipps ergänzen

2. **Challenge-Konformität prüfen:**
   - Keine ausgeschlossenen Zutaten (Auberginen, Dicke Bohnen, Grünkohl, Rosenkohl, Wirsing, Rosinen)
   - Keine tierischen Produkte
   - Keine verarbeiteten Lebensmittel

3. **Nährwerte validieren:**
   - Kalorien plausibel?
   - Protein ausreichend (15-30g Frühstück, 25-45g Hauptmahlzeiten)?
   - Bei Bedarf mit whole-food-meal-planner verify_nutrition.py prüfen

4. **Format-Konsistenz:**
   - Zutaten haben Mengenangaben
   - Instruktionen nummeriert und klar
   - Kategorie korrekt

## Format-Details

Siehe `references/format-guide.md` für:
- Mealie JSON Schema
- recipe-database.md Format-Spezifikation
- Kategorisierungs-Regeln
- Formatierungs-Guidelines

## Multiple Recipes Import

**Für mehrere Rezepte:**
1. Jedes Rezept einzeln konvertieren mit `--append`
2. Oder: Batch-Processing mit Shell-Loop

```bash
# Beispiel: Alle JSON-Dateien in Verzeichnis importieren
for file in recipes/*.json; do
    python3 scripts/convert_mealie.py "$file" --append --output recipe-database.md
done
```

## Troubleshooting

**Problem: Kategorie falsch erkannt**
→ `--category` Flag verwenden

**Problem: Nährwerte fehlen im JSON**
→ Script setzt Defaults (0), manuell nachpflegen

**Problem: Prep-Zeit ungültig**
→ Script setzt "15 Min" default, manuell korrigieren

**Problem: Instruktionen nicht formatiert**
→ Mealie-Export prüfen, evtl. manuell nacharbeiten

## Best Practices

1. **Backup vor Append:** Immer recipe-database.md sichern
2. **Single Source of Truth:** Mealie oder recipe-database.md - nicht beides gleichzeitig pflegen
3. **Validation:** Nach Import whole-food-meal-planner verify_nutrition.py nutzen
4. **Documentation:** Meal Prep Details immer spezifisch anpassen
5. **Version Control:** recipe-database.md in Git tracken
