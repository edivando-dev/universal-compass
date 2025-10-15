# characters/models.py

from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

# ==============================================================================
# 1. DEFINITION MODELS (The World's Rulebook Encyclopedia)
# ==============================================================================

class Species(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField()
    base_hp = models.PositiveIntegerField(help_text="Base Health Points for this species.")
    special_traits = models.TextField(blank=True, help_text="Description of the species' innate abilities.")

    class Meta:
        verbose_name_plural = "Species"

    def __str__(self):
        return self.name

class CombatStyle(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField()
    hit_die = models.CharField(max_length=5, help_text="e.g., d8, d10, d12")
    primary_attribute = models.CharField(max_length=50)
    proficiencies = models.TextField(help_text="List of proficiencies in equipment, saving throws, skills.")

    def __str__(self):
        return self.name

class Profession(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField()
    special_skill = models.CharField(max_length=100)
    job_knowledge = models.TextField()
    
    class Meta:
        verbose_name_plural = "Professions"

    def __str__(self):
        return self.name

class Background(models.Model):
    name = models.CharField(max_length=50, unique=True)
    skill_proficiencies = models.TextField(help_text="Skills granted by this background.")
    attribute_increase = models.CharField(max_length=50)
    special_feature = models.TextField()

    def __str__(self):
        return self.name

class Quirk(models.Model): # Singularidades
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    def __str__(self): return self.name

class Flaw(models.Model): # Defeitos
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    def __str__(self): return self.name

# ==============================================================================
# 2. THE CHARACTER MODEL (The Final Sheet)
# ==============================================================================

class Character(models.Model):
    # --- Metadata ---
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="characters")
    name = models.CharField(max_length=100)
    level = models.PositiveIntegerField(default=1)

    # --- Core Choices ---
    species = models.ForeignKey(Species, on_delete=models.PROTECT)
    combat_style = models.ForeignKey(CombatStyle, on_delete=models.PROTECT)
    profession = models.ForeignKey(Profession, on_delete=models.PROTECT)
    background = models.ForeignKey(Background, on_delete=models.PROTECT)

    # --- Base Attributes (Final values, after bonuses) ---
    strength = models.PositiveIntegerField(default=8)
    dexterity = models.PositiveIntegerField(default=8)
    constitution = models.PositiveIntegerField(default=8)
    wisdom = models.PositiveIntegerField(default=8)
    willpower = models.PositiveIntegerField(default=8)
    presence = models.PositiveIntegerField(default=8)

    # --- Personality Details ---
    dream = models.TextField(blank=True)
    quirks = models.ManyToManyField(Quirk, blank=True)
    flaws = models.ManyToManyField(Flaw, blank=True)

    # --- AI Generated Fields ---
    backstory = models.TextField(blank=True)
    image_url = models.URLField(blank=True, max_length=500) # Aumentado o max_length

    # --- Timestamps ---
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} the {self.species.name} {self.combat_style.name}"

    # --- Calculated Properties (Derived Rules) ---
    @property
    def constitution_modifier(self):
        return (self.constitution - 10) // 2

    @property
    def hit_points(self):
        # Esta é uma lógica simplificada. A lógica real virá do CombatStyle.
        base_hp = 0
        if self.combat_style.name == 'Atirador' or self.combat_style.name == 'Ninja':
            base_hp = 8
        elif self.combat_style.name in ['Carateca', 'Espadachim', 'Okama Kenpo', 'Rokushiki']:
            base_hp = 10
        elif self.combat_style.name in ['Ciborgue', 'Lutador']:
            base_hp = 12
        
        return base_hp + self.constitution_modifier