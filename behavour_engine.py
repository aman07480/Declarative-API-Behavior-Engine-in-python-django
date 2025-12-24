# behavior_engine.py
from .models import ApiBehaviorRule

def get_behavior(api_name, rule_type):
    rule = ApiBehaviorRule.objects.filter(
        api_name=api_name,
        rule_type=rule_type,
        is_active=True
    ).first()

    return rule.rule_config if rule else {}
