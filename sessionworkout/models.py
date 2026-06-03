from django.db import models
from django.contrib.auth.models import User
from exercise.models import Exercise

# Create your models here.

class Workoutsession(models.Model):
    status_choices=[
        ('planned','Planned'),('in_progress','In_Progress'),
        ('completed','Completed'),('skipped','Skipped'),

    ]
    member=models.ForeignKey(User,on_delete=models.CASCADE,related_name='workoutsessions')
    title=models.CharField(max_length=150,blank=True,help_text='e.g Monday Push Day')
    date=models.DateField()
    status=models.CharField(max_length=113,choices=status_choices,default='planned')
    notes=models.TextField(blank=True)
    rating=models.PositiveSmallIntegerField(null=True,help_text='1.5 how did it go?')
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)


    class Meta:
        ordering=['-date','-created_at']

    def __str__(self):
        return f"{self.member.username} - {self.title or 'Session'} ({self.date})"
    
@property
def total_exercises(self):
    return self.exercise_logs.count()

@property
def total_sets(self):
    return sum(log.set_logs.count() for log in self.exercise_logs.all())


class Exerciselog(models.Model):
    session=models.ForeignKey(Workoutsession,on_delete=models.CASCADE,related_name='exercise_logs')
    exercise=models.ForeignKey(Exercise,on_delete=models.CASCADE,related_name='exercise_logs')
    order=models.PositiveBigIntegerField(default=1)
    notes=models.TextField(blank=True)

    class Meta:
        ordering=['order']
        
    def __str__(self):
        return f"{self.exercise.name} in {self.session}"

class Setlog(models.Model):
    set_type_choice=[
        ('warmup','Warm-up'),('working','Working'),('drop','Drop_Set'),
          ]    
    
    exercise_log=models.ForeignKey(Exerciselog,on_delete=models.CASCADE,related_name='set_logs')
    set_number=models.PositiveSmallIntegerField()
    set_type=models.CharField(max_length=10,choices=set_type_choice,default='working')
    reps=models.PositiveSmallIntegerField(null=True,blank=True)
    weight_kg=models.DecimalField(max_digits=6,decimal_places=1,null=True,blank=True)
    duration_seconds=models.PositiveIntegerField(null=True,blank=True)
    is_completed=models.BooleanField(default=True)

    class Meta:
        ordering=['set_number']

    def __str__(self):
        if self.reps and self.weight_kg:
            return f"Set {self.set_number}:{set.reps} reps @ {self.weight_kg}kg"
        return f"Set{self.set_number}"