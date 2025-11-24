from django import template

register = template.Library()

@register.filter
def safe_image(obj, field_name):
    """Safely returns image URL if exists, else None."""
    field = getattr(obj, field_name, None)
    if not field:
        return None
    try:
        return field.url
    except ValueError:
        return None
