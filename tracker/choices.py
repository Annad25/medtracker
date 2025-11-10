from django.db import models


class InjectionSite(models.TextChoices):
    LEFT_ARM = 'LEFT_ARM', 'Left Arm'
    RIGHT_ARM = 'RIGHT_ARM', 'Right Arm'
    LEFT_THIGH = 'LEFT_THIGH', 'Left Thigh'
    RIGHT_THIGH = 'RIGHT_THIGH', 'Right Thigh'
    ABDOMEN = 'ABDOMEN', 'Abdomen'