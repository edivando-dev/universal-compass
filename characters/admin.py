from django.contrib import admin
from .models import (
    Species,
    CombatStyle,
    Profession,
    Background,
    Quirk,
    Flaw,
    Character
)

# Register your models here.

@admin.register(Character)
class CharacterAdmin(admin.ModelAdmin):
    list_display = ("name", "user", "species", "combat_style", "profession", "level")
    list_filter = ("species", "combat_style", "profession", "user")
    search_fields = ("name", "user__username")
    
@admin.register(Species)
class SpeciesAdmin(admin.ModelAdmin):
    list_display = ("name","base_hp")
    
    
    
@admin.register(CombatStyle)
class CombatStyleAdmin(admin.ModelAdmin):
    list_display = ("name", "hit_die", "primary_attribute")
    
admin.site.register(Profession)
admin.site.register(Background)
admin.site.register(Quirk)
admin.site.register(Flaw)



    
