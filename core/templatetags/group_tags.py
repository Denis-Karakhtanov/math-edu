from django import template

register = template.Library()

@register.filter
def has_group(user, group_name):
    """
    Возвращает True, если пользователь в группе group_name.
    Использование в шаблоне: {% if request.user|has_group:"instructor" %}
    """
    try:
        if not user or user.is_anonymous:
            return False
        return user.groups.filter(name=group_name).exists()
    except Exception:
        return False
