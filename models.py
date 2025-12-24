# models.py
from django.db import models

class ApiBehaviorRule(models.Model):
    api_name = models.CharField(max_length=100)
    rule_type = models.CharField(max_length=50)
    rule_config = models.JSONField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.api_name} - {self.rule_type}"
