from django import template
from django.db.models import Count
from PV import models as m

register = template.Library()


# === 1. SIMPLE TAG — количество объектов ===
@register.simple_tag
def total_objects(model_name):
    """
    Возвращает количество объектов модели.
    Использование: {% total_objects 'Partner' %}
    """
    mapping = {
        'Partner': m.Partner,
        'Produkciya': m.Produkciya,
        'Material': m.Material,
        'Sotrudnik': m.Sotrudnik,
        'Zayavka': m.Zayavka,
        'PlanProizvodstva': m.PlanProizvodstva,
        'DvizhenieMateriala': m.DvizhenieMateriala,
    }
    model = mapping.get(model_name)
    return model.objects.count() if model else 0


# === 2. INCLUSION TAG — боковая панель ===
@register.inclusion_tag('PV/includes/sidebar.html', takes_context=True)
def sidebar_menu(context):
    """
    Рендерит боковую панель с навигацией и счётчиками.
    Использование: {% sidebar_menu %}
    """
    return {
        'counts': {
            'partners': m.Partner.objects.count(),
            'produkciya': m.Produkciya.objects.count(),
            'materials': m.Material.objects.count(),
            'sotrudniki': m.Sotrudnik.objects.count(),
            'zayavki': m.Zayavka.objects.count(),
        },
        'request': context.get('request'),
    }


# === 3. CUSTOM FILTER — форматирование валюты ===
@register.filter
def format_currency(value):
    """
    Форматирует число в валюту: 1234.5 -> '1 234,50 ₽'
    Использование: {{ partner.reyting|format_currency }}
    """
    try:
        num = float(value)
    except (TypeError, ValueError):
        return value
    formatted = f"{num:,.2f}".replace(',', ' ').replace('.', ',')
    return f"{formatted} ₽"


# === Дополнительный фильтр (по желанию) ===
@register.filter
def get_item(dictionary, key):
    """Позволяет получить значение словаря по ключу в шаблоне."""
    if hasattr(dictionary, 'get'):
        return dictionary.get(key)
    return None