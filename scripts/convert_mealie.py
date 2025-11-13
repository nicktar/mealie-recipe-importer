#!/usr/bin/env python3
"""
Convert Mealie JSON recipes to recipe-database.md format.

Usage:
    python3 scripts/convert_mealie.py input.json [--output recipe-database.md] [--append]
"""

import json
import sys
import argparse
from pathlib import Path
from typing import Dict, Optional


def parse_prep_time(prep_time: str) -> str:
    """Convert ISO 8601 duration (PT10M) to readable format (10 Min)."""
    if not prep_time or not prep_time.startswith("PT"):
        return "15 Min"
    
    # Remove PT prefix
    time_str = prep_time[2:]
    
    # Parse hours and minutes
    hours = 0
    minutes = 0
    
    if "H" in time_str:
        hours_str, time_str = time_str.split("H")
        hours = int(hours_str)
    
    if "M" in time_str:
        minutes = int(time_str.replace("M", ""))
    
    # Format output
    if hours > 0:
        if minutes > 0:
            return f"{hours} Std {minutes} Min"
        return f"{hours} Std"
    return f"{minutes} Min"


def categorize_recipe(recipe: Dict) -> str:
    """
    Determine recipe category based on keywords and name.
    Returns: 'FRÜHSTÜCK', 'MITTAGESSEN & ABENDESSEN', 'DRESSINGS & SAUCEN', or 'SNACKS & EXTRAS'
    """
    name = recipe.get("name", "").lower()
    keywords = recipe.get("keywords", "").lower()
    
    # Check for breakfast indicators
    breakfast_terms = ["overnight", "oats", "frühstück", "porridge", "müsli", "granola", "chia", "pudding"]
    if any(term in name for term in breakfast_terms) or "frühstück" in keywords:
        return "FRÜHSTÜCK"
    
    # Check for dressings/sauces
    sauce_terms = ["dressing", "sauce", "vinaigrette", "tahini", "pesto", "hummus"]
    if any(term in name for term in sauce_terms):
        return "DRESSINGS & SAUCEN"
    
    # Check for snacks
    snack_terms = ["snack", "riegel", "balls", "bites", "geröstet"]
    if any(term in name for term in snack_terms) or "snack" in keywords:
        return "SNACKS & EXTRAS"
    
    # Default: main meal
    return "MITTAGESSEN & ABENDESSEN"


def format_ingredients(ingredients: list) -> str:
    """Format ingredients list for markdown."""
    if not ingredients:
        return ""
    
    formatted = []
    for ingredient in ingredients:
        # Clean up ingredient string
        ingredient = ingredient.strip()
        if ingredient:
            formatted.append(f"- {ingredient}")
    
    return "\n".join(formatted)


def format_instructions(instructions: str) -> str:
    """Format recipe instructions as numbered list."""
    if not instructions:
        return ""
    
    # Split by newlines and filter empty lines
    steps = [step.strip() for step in instructions.split("\n") if step.strip()]
    
    # Format as numbered list
    formatted = []
    for i, step in enumerate(steps, 1):
        formatted.append(f"{i}. {step}")
    
    return "\n".join(formatted)


def convert_mealie_to_recipe_db(mealie_json: Dict, category: Optional[str] = None) -> str:
    """Convert a single Mealie JSON recipe to recipe-database.md format."""
    
    # Extract basic info
    name = mealie_json.get("name", "Unbenanntes Rezept")
    description = mealie_json.get("description", "")
    prep_time = parse_prep_time(mealie_json.get("prepTime", ""))
    
    # Extract nutrition
    nutrition = mealie_json.get("nutrition", {})
    calories = nutrition.get("calories", "0")
    protein = nutrition.get("proteinContent", "0g").replace("g", "")
    carbs = nutrition.get("carbohydrateContent", "0g").replace("g", "")
    fat = nutrition.get("fatContent", "0g").replace("g", "")
    
    # Auto-categorize if not provided
    if category is None:
        category = categorize_recipe(mealie_json)
    
    # Extract ingredients and instructions
    ingredients = format_ingredients(mealie_json.get("recipeIngredient", []))
    instructions = format_instructions(mealie_json.get("recipeInstructions", ""))
    
    # Build recipe markdown
    recipe_md = f"""### {name}
**Portion: 1 Person | Kalorien: ~{calories} | Protein: ~{protein}g | Prep: {prep_time}**

{f'**Beschreibung:** {description}' if description else ''}

**Zutaten:**
{ingredients}

**Zubereitung:**
{instructions}

**Nährwerte:**
- Kalorien: {calories} kcal
- Protein: {protein}g
- Kohlenhydrate: {carbs}g
- Fett: {fat}g

**Meal Prep:** Komponenten können X Tage im Kühlschrank gelagert werden

---
"""
    
    return recipe_md, category


def main():
    parser = argparse.ArgumentParser(description="Convert Mealie JSON to recipe-database.md format")
    parser.add_argument("input", help="Input Mealie JSON file")
    parser.add_argument("--output", default="recipe-database.md", help="Output file (default: recipe-database.md)")
    parser.add_argument("--append", action="store_true", help="Append to existing file instead of overwrite")
    parser.add_argument("--category", choices=["FRÜHSTÜCK", "MITTAGESSEN & ABENDESSEN", "DRESSINGS & SAUCEN", "SNACKS & EXTRAS"],
                       help="Force specific category (otherwise auto-detect)")
    
    args = parser.parse_args()
    
    # Read Mealie JSON
    input_path = Path(args.input)
    if not input_path.exists():
        print(f"❌ Error: Input file '{args.input}' not found", file=sys.stderr)
        sys.exit(1)
    
    try:
        with open(input_path, 'r', encoding='utf-8') as f:
            mealie_json = json.load(f)
    except json.JSONDecodeError as e:
        print(f"❌ Error: Invalid JSON in '{args.input}': {e}", file=sys.stderr)
        sys.exit(1)
    
    # Convert recipe
    recipe_md, detected_category = convert_mealie_to_recipe_db(mealie_json, args.category)
    category = args.category or detected_category
    
    print(f"✅ Converted recipe: {mealie_json.get('name')}")
    print(f"   Category: {category}")
    
    # Handle output
    output_path = Path(args.output)
    
    if args.append and output_path.exists():
        # Read existing content
        with open(output_path, 'r', encoding='utf-8') as f:
            existing_content = f.read()
        
        # Find category section or create it
        category_marker = f"## {category}"
        
        if category_marker in existing_content:
            # Insert at end of category section (before next ## or end)
            parts = existing_content.split(category_marker)
            before_category = parts[0] + category_marker
            after_category = parts[1]
            
            # Find next category or end
            next_category_pos = after_category.find("\n## ")
            if next_category_pos != -1:
                category_content = after_category[:next_category_pos]
                remaining = after_category[next_category_pos:]
                new_content = before_category + category_content + "\n" + recipe_md + remaining
            else:
                # Append at end of file
                new_content = existing_content + "\n" + recipe_md
        else:
            # Category doesn't exist, append at end
            new_content = existing_content + f"\n\n## {category}\n\n" + recipe_md
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        print(f"✅ Appended to {output_path}")
    else:
        # Create new or overwrite
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(f"# Whole Food Challenge Rezept-Datenbank\n\n")
            f.write(f"## {category}\n\n")
            f.write(recipe_md)
        
        print(f"✅ Created {output_path}")
    
    print(f"\n💡 Tip: Review and adjust:")
    print(f"   - Meal prep details")
    print(f"   - Category placement")
    print(f"   - Nutritional values if needed")


if __name__ == "__main__":
    main()
