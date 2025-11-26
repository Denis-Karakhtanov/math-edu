from django import template

register = template.Library()

@register.filter
def get_item(dictionary, key):
    """Безопасно получает значение из словаря по ключу"""
    return dictionary.get(str(key), '')
