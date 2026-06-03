import os
from django.apps import AppConfig
from django.conf import settings


class ExerciseConfig(AppConfig):
    name = 'exercise'
def ready(self):
        os.makedirs(os.path.join(settings.MEDIA_ROOT, 'exercises'), exist_ok=True)