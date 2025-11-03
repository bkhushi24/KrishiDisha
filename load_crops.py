import json
from weather.models import CropInfo

def run():
    try:
        with open('crops.json', 'r', encoding='utf-8') as file:
            crops = json.load(file)
    except FileNotFoundError:
        print("❌ crops.json file not found. Make sure it's in the same folder as manage.py")
        return

    print("🌾 Importing crop data...")

    for crop in crops:
        obj, created = CropInfo.objects.update_or_create(
            name=crop["name"],
            defaults=crop
        )
        if created:
            print(f"✅ Added new crop: {crop['name']}")
        else:
            print(f"🔁 Updated existing crop: {crop['name']}")

    print(f"\n🎉 Done! Total crops processed: {len(crops)}")
