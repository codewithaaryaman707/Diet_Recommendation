import re

def clean_food_preference(text):
    text = text.lower()
    if "veg" in text:
        return "Veg"
    if "non" in text or "non-veg" in text:
        return "Non-Veg"
    return "Veg"   # default
