from django import template

register = template.Library()


@register.filter
def in_groups(user, group_names: str) -> bool:
    """
    Usage: {% if user|in_groups:"Admin,Manager" %}
    Superusers always pass.
    """
    if not user.is_authenticated:
        return False
    if user.is_superuser:
        return True
    names = [name.strip() for name in group_names.split(",") if name.strip()]
    return user.groups.filter(name__in=names).exists()

