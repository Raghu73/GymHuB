from django.contrib import admin
from sessionworkout.models import Workoutsession,Exerciselog,Setlog
# Register your models here.

@admin.register(Workoutsession)
class Sessionworkoutadmin(admin.ModelAdmin):
    list_display=['member','title','date','status','rating']
    list_filter=['status']
    search_fields=['member__username','title']
    ordering=['-date']


@admin.register(Setlog)
class Setlogadmin(admin.ModelAdmin):
    list_display  = ['exercise_log', 'set_number', 'set_type', 'reps', 'weight_kg']
    list_filter   = ['set_type']



@admin.register(Exerciselog)
class Exerciselogadmin(admin.ModelAdmin):
    list_display  = ['session', 'exercise', 'order']
    search_fields = ['exercise__name']
