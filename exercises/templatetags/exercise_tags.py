from django import template

register = template.Library()


@register.filter
def get_item(mapping, key):
    """Read one key from a dict inside a template."""
    try:
        return mapping.get(key)
    except AttributeError:
        return None
