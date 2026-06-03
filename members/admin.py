from django.contrib import admin
from members.models import Memberprofile

# Register your models here.
@admin.register(Memberprofile)
class Memberprofileadmin(admin.ModelAdmin):
    list_display = ['user', 'fitness_level', 'goal', 'created_at']
    list_filter  = ['fitness_level', 'goal', 'gender']
    search_fields = ['user__username', 'user__email']