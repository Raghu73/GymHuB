from django import forms
from exercise.models import Exercise,Musclegroup


class Exerciseform(forms.ModelForm):
    primary_muscles=forms.ModelMultipleChoiceField(
        queryset=Musclegroup.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
    )
    
    class Meta:
        model = Exercise
        fields=['name','description','category','difficulty','equipment',
                  'primary_muscles','instructions','calories_per_min']
        widgets={
            'description'  : forms.Textarea(attrs={'rows': 2}),
            'instructions' : forms.Textarea(attrs={'rows': 3}),
        }
        
