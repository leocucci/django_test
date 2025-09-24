from django.db import models
from django.template.context_processors import request


class HXTintro(models.Model):
    intro_text = models.CharField(max_length=200)