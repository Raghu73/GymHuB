from django.db import models
from django.contrib.auth.models import User
from django.dispatch import receiver
from django.db.models.signals import post_save

# Create your models here.
class Memberprofile(models.Model):
    GENDER_CHOICES = [('male','Male'), ('female','Female'), ('other','Other')]
    GOAL_CHOICES   = [
        ('weight_loss','Weight Loss'), ('muscle_gain','Muscle Gain'),
        ('endurance','Endurance'),     ('general','General Fitness'),
    ]
    LEVEL_CHOICES  = [('beginner','Beginner'), ('intermediate','Intermediate'), ('advanced','Advanced')]

    user=models.OneToOneField(User,on_delete=models.CASCADE,related_name='profile')
    phone = models.CharField(max_length=15, blank=True)
    gender= models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    height_cm = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True)
    weight_kg = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True)
    fitness_level = models.CharField(max_length=15, choices=LEVEL_CHOICES, default='beginner')
    goal = models.CharField(max_length=20, choices=GOAL_CHOICES, default='general')
    bio = models.TextField(blank=True)
    created_at= models.DateTimeField(auto_now_add=True)
    updated_at= models.DateTimeField(auto_now=True)

    class Meta:
        ordering=['-created_at']

    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username}"
    
    @property
    def bmi(self):
        if self.height_cm and self.weight_kg:
            h=float(self.height_cm)/100
            return round(float(self.weight_kg)/(h*2),1)
        return None
    
    @property
    def total_session(self):
        return self.user.workout_sessions.count()
    
    @property
    def completed_sessions(self):
        return self.user.workout_sessions.filter(status="completed").count()
    
    @receiver(post_save,sender=User)
    def create_profile(sender,instance,created, **kwargs):
        "auto create  memberprofile  when a new uswr is created"
        if created:
            Memberprofile.objects.create(user=instance)

    @receiver(post_save,sender=User)
    def save_profile(sender,instance,**kwargs):
        if hasattr(instance,'profile'):
            instance.profile.save()    



