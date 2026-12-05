"""``{% load yaml_filters %}`` — ``{{ value|yaml_print }}`` renders block YAML."""
import yaml
from django import template

register = template.Library()


@register.filter(name="yaml_print")
def yaml_print(value):
    """Block-style YAML of ``value``; the value itself if it cannot be dumped."""
    try:
        return yaml.dump(value, allow_unicode=True, default_flow_style=False)
    except Exception:
        return value
