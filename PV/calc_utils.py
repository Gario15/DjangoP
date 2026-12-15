from decimal import Decimal, InvalidOperation
from .models import Produkciya, Specifikaciya
from django.db.models import Sum

def calculate_material_need(tip_produkcii_id, material_id, quantity, brak_percent=0):
    """
    Расчёт потребности в материале.

    :param tip_produkcii_id: ID типа продукции (int)
    :param material_id: ID материала (int)
    :param quantity: количество единиц продукции (Decimal/int)
    :param brak_percent: процент брака (0..100)
    :return: Decimal — требуемое количество материала,
             либо -1 при некорректных данных.
    """
    # 1. Валидация входных данных
    try:
        tip_id = int(tip_produkcii_id)
        mat_id = int(material_id)
        qty = Decimal(str(quantity))
        brak = Decimal(str(brak_percent))
    except (ValueError, TypeError, InvalidOperation):
        return -1

    if tip_id <= 0 or mat_id <= 0 or qty <= 0:
        return -1
    if brak < 0 or brak > 100:
        return -1

    # 2. Поиск продукции по типу (берём первую подходящую) и строки спецификации
    try:
        produkciya = Produkciya.objects.filter(kod_tipa_produkcii_id=tip_id).first()
        if not produkciya:
            return -1

        spec = Specifikaciya.objects.filter(
            kod_produkcii=produkciya,
            kod_materiala_id=mat_id
        ).first()
        if not spec:
            return -1

        per_unit = Decimal(spec.kolichestvo_na_edinicu)
        if per_unit <= 0:
            return -1

        # 3. Расчёт: кол-во * норма на единицу * (1 + брак/100)
        base = qty * per_unit
        total = base * (Decimal('1') + brak / Decimal('100'))
        return total.quantize(Decimal('0.01'))
    except Exception:
        return -1

def calculate_partner_discount(partner_id):
    """
    Расчёт индивидуальной скидки партнёра по общему объёму
    реализованной продукции за весь период работы.

    Возвращает dict:
        total_sold    — общий объём реализованной продукции
        discount      — процент скидки (0, 5, 10 или 15)
    """
    from .models import PoziciyaZayavki

    total_sold = (
        PoziciyaZayavki.objects
        .filter(kod_zayavki__kod_partnera_id=partner_id)
        .aggregate(total=Sum('kolichestvo'))['total']
    ) or 0

    if total_sold < 10000:
        discount = 0
    elif total_sold < 50000:
        discount = 5
    elif total_sold < 300000:
        discount = 10
    else:
        discount = 15

    return {
        'total_sold': total_sold,
        'discount': discount,
    }