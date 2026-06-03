from django import forms
from sessionworkout.models import Workoutsession,Exerciselog,Setlog

class Workoutsessionform(forms.ModelForm):
    class Meta:
        model=Workoutsession
        fields=['title','date','status','notes','rating']
        widgets={
            'date':forms.DateInput(attrs={"type":'date'}),
            'notes':forms.Textarea(attrs={'rows':2}),
            'rating':forms.NumberInput(attrs={'min':1,'max':5}),
        }


class Exerciselogform(forms.ModelForm):
    class Meta:
        model=Exerciselog
        fields=['exercise','order','notes']
        widget={'notes':forms.Textarea(attrs={'rows':1}),
                }


class Setlogform(forms.ModelForm):
    class Meta:
        model=Setlog
        fields=['set_number','set_type','reps','weight_kg','duration_seconds','is_completed']
        