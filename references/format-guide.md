# Recipe Format Guide

## Mealie JSON Format (Input)

### Required Fields
```json
{
  "@context": "https://schema.org",
  "@type": "Recipe",
  "name": "Rezeptname",
  "description": "Kurze Beschreibung",
  "prepTime": "PT10M",
  "recipeIngredient": [
    "200g Zutat 1",
    "100g Zutat 2"
  ],
  "recipeInstructions": "Schritt 1\nSchritt 2\nSchritt 3",
  "nutrition": {
    "calories": "412",
    "carbohydrateContent": "55.2g",
    "proteinContent": "20.6g",
    "fatContent": "14.0g"
  }
}
```

### Optional Fields
- `keywords`: Comma-separated tags (used for categorization)
- `fiberContent`: Ballaststoffe (if available)

## Recipe-Database.md Format (Output)

### Structure
```markdown
# Whole Food Challenge Rezept-Datenbank

## FRÜHSTÜCK

### Rezeptname
**Portion: 1 Person | Kalorien: ~XXX | Protein: ~XXg | Prep: XX Min**

**Beschreibung:** Kurze Beschreibung (optional)

**Zutaten:**
- Menge Zutat 1
- Menge Zutat 2

**Zubereitung:**
1. Schritt 1
2. Schritt 2

**Nährwerte:**
- Kalorien: XXX kcal
- Protein: XXg
- Kohlenhydrate: XXg
- Fett: XXg
- Ballaststoffe: XXg (optional)

**Meal Prep:** Hinweise zur Vorbereitung und Lagerung

---
```

## Categories

### Auto-Detection Rules

**FRÜHSTÜCK**
- Trigger words in name: overnight, oats, frühstück, porridge, müsli, granola, chia, pudding
- Keyword: frühstück

**MITTAGESSEN & ABENDESSEN** (Default)
- All main meals (curry, bowl, salat, suppe, etc.)

**DRESSINGS & SAUCEN**
- Trigger words: dressing, sauce, vinaigrette, tahini, pesto, hummus

**SNACKS & EXTRAS**
- Trigger words: snack, riegel, balls, bites, geröstet
- Keyword: snack

## Formatting Guidelines

### Ingredient Format
- Use German measurements: g, ml, EL, TL
- Include preparation hints: "gewürfelt", "gehackt", "geröstet"
- Format: `Menge Zutat (Vorbereitung)`

### Instruction Format
- Numbered list (1., 2., 3.)
- Clear, actionable steps
- Include temperatures and times
- Mention equipment if specific

### Nutrition Format
- Always include: Kalorien, Protein, Kohlenhydrate, Fett
- Optional: Ballaststoffe
- Use "~" for approximate values in header
- Exact values in Nährwerte section

### Meal Prep Notes
- Default template: "Komponenten können X Tage im Kühlschrank gelagert werden"
- Consider adding:
  - Vorbereitung im Voraus
  - Aufwärm-Tipps
  - Batch-Größen
  - Haltbarkeit spezifischer Komponenten

## Conversion Best Practices

### Manual Review Checklist
After conversion, review:
- [ ] Category correct?
- [ ] Meal prep details specific enough?
- [ ] Nutritional values plausible?
- [ ] Challenge rules compliant? (no forbidden ingredients)
- [ ] Instructions complete and clear?
- [ ] Ingredients have proper measurements?

### Common Adjustments
- **Prep time**: Convert PT10M → 10 Min, PT1H30M → 1 Std 30 Min
- **Portions**: Mealie often shows total, convert to "1 Person"
- **Meal prep**: Generic placeholder needs customization
- **Description**: Add if missing from Mealie JSON

## Integration with whole-food-meal-planner

### Compatibility Requirements
- Must follow exact format for parsing
- Category names must match exactly
- Separator: `---` between recipes
- Header format must be consistent

### Validation
After import, use whole-food-meal-planner verification:
```bash
python3 /mnt/skills/user/whole-food-meal-planner/scripts/verify_nutrition.py
```
