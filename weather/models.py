from django.db import models

class CropInfo(models.Model):
    name = models.CharField(max_length=100, unique=True)
    
    # 1️⃣ Crop Info
    recommended_varieties = models.TextField()
    planting_season = models.CharField(max_length=100)
    harvesting_season = models.CharField(max_length=100)
    growth_duration = models.CharField(max_length=100)
    
    # 2️⃣ Soil & Nutrients
    soil_type = models.CharField(max_length=200)
    npk_levels = models.CharField(max_length=100)
    ph_range = models.CharField(max_length=100)
    fertilizer_schedule = models.TextField()
    
    # 3️⃣ Weather & Irrigation
    irrigation_method = models.CharField(max_length=200)
    
    # 4️⃣ Pest & Disease Info
    common_pests = models.TextField()
    preventive_measures = models.TextField()
    treatment_methods = models.TextField()
    resource_links = models.TextField(help_text="Comma-separated URLs", blank=True)
    
    # 5️⃣ Market Info
    market_price = models.CharField(max_length=100)
    selling_tips = models.TextField()

    def __str__(self):
        return self.name
