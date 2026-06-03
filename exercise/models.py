from django.db import models

# Create your models here.

class Musclegroup(models.Model):
    name=models.CharField( max_length=50,unique=True)
    description=models.TextField(blank=True)

    class Meta:
        ordering=['name']
    def __str__(self):
        return self.name
    
class Exercise(models.Model):

    DIFFICULTY_CHOICES = [
        ('beginner','Beginner'), ('intermediate','Intermediate'), ('advanced','Advanced')
    ]
    CATEGORY_CHOICES = [
        ('strength','Strength'), ('cardio','Cardio'),
        ('flexibility','Flexibility'), ('functional','Functional'),
    ]
    EQUIPMENT_CHOICES = [
        ('none','Bodyweight'), ('dumbbell','Dumbbell'), ('barbell','Barbell'),
        ('machine','Machine'), ('cable','Cable'), ('kettlebell','Kettlebell'),
        ('resistance_band','Resistance Band'), ('treadmill','Treadmill'), ('other','Other'),
    ]

    name=models.CharField(max_length=50,unique=True)
    description      = models.TextField(blank=True)
    category         = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='strength')
    difficulty       = models.CharField(max_length=15, choices=DIFFICULTY_CHOICES, default='beginner')
    equipment        = models.CharField(max_length=20, choices=EQUIPMENT_CHOICES, default='none')
    instructions     = models.TextField(blank=True)
    calories_per_min = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True)
    is_active        = models.BooleanField(default=True)
    created_at       = models.DateTimeField(auto_now_add=True)
    primary_muscles=models.ManyToManyField(Musclegroup,related_name='primary_exercises',blank=True)



    class Meta:
        ordering =['name']
    
    def __str__(self):
        return f"{self.name} ({self.get_category_display()})"
    
