from django.contrib import admin
from exercise.models import Exercise,Musclegroup


# Register your models here.

@admin.register(Musclegroup)
class Musclesgroupadmin(admin.ModelAdmin):
    list_display=['name']

@admin.register(Exercise)
class Exerciseadmin(admin.ModelAdmin):
    list_display=['name', 'category', 'difficulty', 'equipment', 'is_active']
    list_filter=['category','difficulty','equipment']
    search_fields=['name']

