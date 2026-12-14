# -*- coding: utf-8 -*-
"""
Скрипт заполнения БД тестовыми данными для ИС «Электрика» / «Мастер пол».
Запуск: python manage.py shell < fill_test_data.py
"""
from decimal import Decimal
from datetime import date, timedelta, datetime
from django.contrib.auth.models import User, Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.utils import timezone

from PV import models as m

print("⏳ Очистка старых данных...")
# Внимание: порядок удаления важен из-за внешних ключей (PROTECT).
# Сначала удаляем зависимые таблицы.
m.ZhurnalDostupa.objects.all().delete()
m.KartaDostupa.objects.all().delete()
m.DopuskKOborudovaniyu.objects.all().delete()
m.PlanProizvodstva.objects.all().delete()
m.DvizhenieMateriala.objects.all().delete()
m.Oplata.objects.all().delete()
m.PoziciyaZayavki.objects.all().delete()
m.Zayavka.objects.all().delete()
m.IstoriyaReytinga.objects.all().delete()
m.SkidkaPartnera.objects.all().delete()
m.Specifikaciya.objects.all().delete()
m.IstoriyaCen.objects.all().delete()
m.Produkciya.objects.all().delete()
m.IstoriyaPostavok.objects.all().delete()
m.Material.objects.all().delete()
m.Sotrudnik.objects.all().delete()
m.Partner.objects.all().delete()
m.Postavshik.objects.all().delete()
m.Oborudovanie.objects.all().delete()
m.Ceh.objects.all().delete()
m.Dolzhnost.objects.all().delete()
m.Otdel.objects.all().delete()
m.StatusZayavki.objects.all().delete()
m.TipPartnera.objects.all().delete()
m.TipMateriala.objects.all().delete()
m.EdinicaIzmereniya.objects.all().delete()
m.TipOperacii.objects.all().delete()
m.TipProdukcii.objects.all().delete()

print("✅ Старые данные удалены.")

# ============================================================
# 1. СПРАВОЧНИКИ
# ============================================================
print("📚 Создание справочников...")

tip_partner_opt = m.TipPartnera.objects.create(naimenovanie_tipa='Оптовый покупатель')
tip_partner_roz = m.TipPartnera.objects.create(naimenovanie_tipa='Розничный покупатель')
tip_partner_new = m.TipPartnera.objects.create(naimenovanie_tipa='Новый партнёр')

tip_mat_glue = m.TipMateriala.objects.create(naimenovanie_tipa='Клей')
tip_mat_wood = m.TipMateriala.objects.create(naimenovanie_tipa='Древесина')
tip_mat_varnish = m.TipMateriala.objects.create(naimenovanie_tipa='Лак')
tip_mat_pack = m.TipMateriala.objects.create(naimenovanie_tipa='Упаковка')

ed_upak = m.EdinicaIzmereniya.objects.create(naimenovanie_edinicy='упак.')
ed_m2 = m.EdinicaIzmereniya.objects.create(naimenovanie_edinicy='м²')
ed_l = m.EdinicaIzmereniya.objects.create(naimenovanie_edinicy='л')
ed_sht = m.EdinicaIzmereniya.objects.create(naimenovanie_edinicy='шт.')

op_prihod = m.TipOperacii.objects.create(naimenovanie_operacii='Поступление')
op_spisanie = m.TipOperacii.objects.create(naimenovanie_operacii='Списание')
op_rezerv = m.TipOperacii.objects.create(naimenovanie_operacii='Резерв')

tip_prod_parket = m.TipProdukcii.objects.create(naimenovanie_tipa='Паркет')
tip_prod_laminat = m.TipProdukcii.objects.create(naimenovanie_tipa='Ламинат')
tip_prod_plinth = m.TipProdukcii.objects.create(naimenovanie_tipa='Плинтус')

ceh1 = m.Ceh.objects.create(nomer_ceha='1', naimenovanie_ceha='Цех №1 (Паркет)')
ceh2 = m.Ceh.objects.create(nomer_ceha='2', naimenovanie_ceha='Цех №2 (Ламинат)')

dol_manager = m.Dolzhnost.objects.create(naimenovanie_dolzhnosti='Менеджер')
dol_master = m.Dolzhnost.objects.create(naimenovanie_dolzhnosti='Мастер цеха')
dol_sklad = m.Dolzhnost.objects.create(naimenovanie_dolzhnosti='Кладовщик')
dol_analitik = m.Dolzhnost.objects.create(naimenovanie_dolzhnosti='Аналитик')

otd_prodazh = m.Otdel.objects.create(naimenovanie_otdela='Отдел продаж')
otd_ceh = m.Otdel.objects.create(naimenovanie_otdela='Цех №1')
otd_sklad = m.Otdel.objects.create(naimenovanie_otdela='Склад')
otd_analitika = m.Otdel.objects.create(naimenovanie_otdela='Аналитика')

obor1 = m.Oborudovanie.objects.create(kod_ceha=ceh1, naimenovanie='Станок для распила')
obor2 = m.Oborudovanie.objects.create(kod_ceha=ceh1, naimenovanie='Пресс для склейки')
obor3 = m.Oborudovanie.objects.create(kod_ceha=ceh2, naimenovanie='Линия ламинации')

st_ozhidaet = m.StatusZayavki.objects.create(naimenovanie_statusa='Ожидает предоплаты')
st_proizv = m.StatusZayavki.objects.create(naimenovanie_statusa='В производстве')
st_gotova = m.StatusZayavki.objects.create(naimenovanie_statusa='Готова')
st_vypolnena = m.StatusZayavki.objects.create(naimenovanie_statusa='Выполнена')
st_otmenena = m.StatusZayavki.objects.create(naimenovanie_statusa='Отменена')

print("✅ Справочники созданы.")

# ============================================================
# 2. ПОСТАВЩИКИ И МАТЕРИАЛЫ
# ============================================================
print("🏭 Поставщики и материалы...")

post1 = m.Postavshik.objects.create(tip_postavshika='ООО', naimenovanie='ООО "ХимПром"', inn='7701111111')
post2 = m.Postavshik.objects.create(tip_postavshika='ИП', naimenovanie='ИП Лес', inn='500222222222')
post3 = m.Postavshik.objects.create(tip_postavshika='ООО', naimenovanie='ООО "УпакСервис"', inn='7703333333')

mat_glue = m.Material.objects.create(
    kod_tipa_materiala=tip_mat_glue, kod_postavshika=post1, kod_edinicy=ed_upak,
    naimenovanie='Клей ПВА (10л)', kolichestvo_v_upakovke=10,
    opisanie='Универсальный клей для паркета', cena=Decimal('450.00'),
    tekushiy_ostatok=Decimal('15'), minimalniy_ostatok=Decimal('20')
)
mat_wood = m.Material.objects.create(
    kod_tipa_materiala=tip_mat_wood, kod_postavshika=post2, kod_edinicy=ed_m2,
    naimenovanie='Дубовый шпон', kolichestvo_v_upakovke=1,
    opisanie='Натуральный дубовый шпон', cena=Decimal('800.00'),
    tekushiy_ostatok=Decimal('120'), minimalniy_ostatok=Decimal('50')
)
mat_varnish = m.Material.objects.create(
    kod_tipa_materiala=tip_mat_varnish, kod_postavshika=post1, kod_edinicy=ed_upak,
    naimenovanie='Лак полиуретановый', kolichestvo_v_upakovke=5,
    opisanie='Износостойкий лак', cena=Decimal('1200.00'),
    tekushiy_ostatok=Decimal('55'), minimalniy_ostatok=Decimal('50')
)
mat_pack = m.Material.objects.create(
    kod_tipa_materiala=tip_mat_pack, kod_postavshika=post3, kod_edinicy=ed_sht,
    naimenovanie='Короб картонный', kolichestvo_v_upakovke=20,
    opisanie='Гофрокороб для упаковки', cena=Decimal('90.00'),
    tekushiy_ostatok=Decimal('300'), minimalniy_ostatok=Decimal('100')
)

print("✅ Материалы созданы.")

# ============================================================
# 3. ПАРТНЁРЫ
# ============================================================
print("🤝 Партнёры...")

p1 = m.Partner.objects.create(
    kod_tipa_partnera=tip_partner_opt, naimenovanie='ООО "Паркет-Сервис"',
    yuridicheskiy_adres='г. Москва, ул. Лесная, 10', inn='7701234567',
    fio_direktora='Иванов И.И.', telefon='+7 (999) 123-45-67',
    email='partner@example.ru', reyting=Decimal('4.8'),
    mesta_prodazh='Розничные магазины Москвы'
)
p2 = m.Partner.objects.create(
    kod_tipa_partnera=tip_partner_roz, naimenovanie='ИП Смирнов А.В.',
    yuridicheskiy_adres='г. Тверь, ул. Мира, 5', inn='5001987654',
    fio_direktora='Смирнов А.В.', telefon='+7 (999) 765-43-21',
    email='smirnov@example.ru', reyting=Decimal('3.2'),
    mesta_prodazh='Оптовые магазины Твери'
)
p3 = m.Partner.objects.create(
    kod_tipa_partnera=tip_partner_opt, naimenovanie='ООО "Полы"',
    yuridicheskiy_adres='г. Санкт-Петербург, Невский пр., 1', inn='7809876543',
    fio_direktora='Петров П.П.', telefon='+7 (999) 321-12-34',
    email='poly@example.ru', reyting=Decimal('4.1'),
    mesta_prodazh='Сеть магазинов СПб'
)

# Скидки
m.SkidkaPartnera.objects.create(kod_partnera=p1, obem_ot=0, obem_do=100000, procent_skidki=5)
m.SkidkaPartnera.objects.create(kod_partnera=p1, obem_ot=100000, obem_do=500000, procent_skidki=10)
m.SkidkaPartnera.objects.create(kod_partnera=p2, obem_ot=0, obem_do=50000, procent_skidki=3)

print("✅ Партнёры созданы.")

# ============================================================
# 4. ПРОДУКЦИЯ
# ============================================================
print("📦 Продукция...")

prod1 = m.Produkciya.objects.create(
    kod_tipa_produkcii=tip_prod_parket, kod_ceha=ceh1, artikul='PR-001',
    naimenovanie='Паркет "Классик"', opisanie='Классический паркет из дуба',
    min_cena_dlya_partnera=Decimal('1200.00'),
    dlina_upakovki=1000, shirina_upakovki=150, vysota_upakovki=20,
    ves_bez_upakovki=Decimal('12.00'), ves_s_upakovkoy=Decimal('13.00'),
    nomer_standarta='ГОСТ 862.1-85', vremya_izgotovleniya_dn=5,
    sebestoimost=Decimal('900.00'), kol_vo_personala=4
)
prod2 = m.Produkciya.objects.create(
    kod_tipa_produkcii=tip_prod_laminat, kod_ceha=ceh2, artikul='PR-002',
    naimenovanie='Ламинат 33 класс', opisanie='Износостойкий ламинат',
    min_cena_dlya_partnera=Decimal('450.00'),
    dlina_upakovki=1200, shirina_upakovki=200, vysota_upakovki=8,
    ves_bez_upakovki=Decimal('8.00'), ves_s_upakovkoy=Decimal('9.00'),
    nomer_standarta='ГОСТ 32304-2013', vremya_izgotovleniya_dn=3,
    sebestoimost=Decimal('350.00'), kol_vo_personala=3
)
prod3 = m.Produkciya.objects.create(
    kod_tipa_produkcii=tip_prod_parket, kod_ceha=ceh1, artikul='PR-003',
    naimenovanie='Паркет "Премиум"', opisanie='Премиальный паркет',
    min_cena_dlya_partnera=Decimal('2500.00'),
    dlina_upakovki=1000, shirina_upakovki=150, vysota_upakovki=22,
    ves_bez_upakovki=Decimal('14.00'), ves_s_upakovkoy=Decimal('15.00'),
    nomer_standarta='ГОСТ 862.1-85', vremya_izgotovleniya_dn=7,
    sebestoimost=Decimal('2000.00'), kol_vo_personala=5
)

# История цен
m.IstoriyaCen.objects.create(kod_produkcii=prod1, staraya_cena=Decimal('1100.00'), novaya_cena=Decimal('1200.00'), data_izmeneniya=date.today() - timedelta(days=30))
m.IstoriyaCen.objects.create(kod_produkcii=prod2, staraya_cena=Decimal('420.00'), novaya_cena=Decimal('450.00'), data_izmeneniya=date.today() - timedelta(days=15))

# Спецификация
m.Specifikaciya.objects.create(kod_produkcii=prod1, kod_materiala=mat_glue, kolichestvo_na_edinicu=Decimal('0.5'))
m.Specifikaciya.objects.create(kod_produkcii=prod1, kod_materiala=mat_wood, kolichestvo_na_edinicu=Decimal('2.0'))
m.Specifikaciya.objects.create(kod_produkcii=prod1, kod_materiala=mat_varnish, kolichestvo_na_edinicu=Decimal('0.2'))
m.Specifikaciya.objects.create(kod_produkcii=prod2, kod_materiala=mat_pack, kolichestvo_na_edinicu=Decimal('1.0'))

print("✅ Продукция создана.")

# ============================================================
# 5. СОТРУДНИКИ
# ============================================================
print("👥 Сотрудники...")

s1 = m.Sotrudnik.objects.create(
    kod_dolzhnosti=dol_manager, kod_otdela=otd_prodazh, fio='Иванов Иван Иванович',
    data_rozhdeniya=date(1985, 5, 15), seriya_pasporta='4500', nomer_pasporta='123456',
    bankovskiy_schet='40817810000000000001', semeynoe_polozhenie='Женат',
    sostoyanie_zdorovya='Здоров', telefon='+7(999)111-22-33',
    email='ivanov@masterpol.ru', data_priema=date(2020, 1, 10), status='Активен'
)
s2 = m.Sotrudnik.objects.create(
    kod_dolzhnosti=dol_master, kod_otdela=otd_ceh, fio='Петров Пётр Петрович',
    data_rozhdeniya=date(1980, 3, 22), seriya_pasporta='4501', nomer_pasporta='654321',
    bankovskiy_schet='40817810000000000002', semeynoe_polozhenie='Женат',
    sostoyanie_zdorovya='Здоров', telefon='+7(999)444-55-66',
    email='petrov@masterpol.ru', data_priema=date(2018, 6, 1), status='Активен'
)
s3 = m.Sotrudnik.objects.create(
    kod_dolzhnosti=dol_sklad, kod_otdela=otd_sklad, fio='Сидоров Сидор Сидорович',
    data_rozhdeniya=date(1990, 7, 10), seriya_pasporta='4502', nomer_pasporta='111222',
    bankovskiy_schet='40817810000000000003', semeynoe_polozhenie='Холост',
    sostoyanie_zdorovya='Здоров', telefon='+7(999)777-88-99',
    email='sidorov@masterpol.ru', data_priema=date(2021, 9, 15), status='Отпуск'
)
s4 = m.Sotrudnik.objects.create(
    kod_dolzhnosti=dol_analitik, kod_otdela=otd_analitika, fio='Смирнова Анна Павловна',
    data_rozhdeniya=date(1992, 11, 25), seriya_pasporta='4503', nomer_pasporta='333444',
    bankovskiy_schet='40817810000000000004', semeynoe_polozhenie='Замужем',
    sostoyanie_zdorovya='Здоров', telefon='+7(999)000-11-22',
    email='smirnova@masterpol.ru', data_priema=date(2019, 2, 1), status='Активен'
)

# Допуски к оборудованию
m.DopuskKOborudovaniyu.objects.create(kod_sotrudnika=s2, kod_oborudovaniya=obor1, data_dopuska=date(2021, 1, 1))
m.DopuskKOborudovaniyu.objects.create(kod_sotrudnika=s2, kod_oborudovaniya=obor2, data_dopuska=date(2021, 1, 1))
m.DopuskKOborudovaniyu.objects.create(kod_sotrudnika=s1, kod_oborudovaniya=obor3, data_dopuska=date(2022, 3, 15))

# Карты доступа и журнал
karta1 = m.KartaDostupa.objects.create(kod_sotrudnika=s1, nomer_karty='CARD-001', data_vydachi=date(2022, 1, 1), status='Активна')
karta2 = m.KartaDostupa.objects.create(kod_sotrudnika=s2, nomer_karty='CARD-002', data_vydachi=date(2021, 1, 1), status='Активна')

m.ZhurnalDostupa.objects.create(kod_karty=karta1, kod_turniketa='T-01', napravlenie='Вход', vremya_sobytiya=timezone.now() - timedelta(hours=2))
m.ZhurnalDostupa.objects.create(kod_karty=karta2, kod_turniketa='T-01', napravlenie='Вход', vremya_sobytiya=timezone.now() - timedelta(hours=1))

print("✅ Сотрудники созданы.")

# ============================================================
# 6. ЗАЯВКИ И ПРОИЗВОДСТВО
# ============================================================
print("📋 Заявки и производство...")

z1 = m.Zayavka.objects.create(
    kod_partnera=p1, kod_sotrudnika=s1, kod_statusa=st_ozhidaet,
    itogovaya_summa=Decimal('150000.00'),
    srok_predoplaty=date.today() + timedelta(days=3),
    sposob_dostavki='Доставка', kommentariy='Срочно'
)
m.PoziciyaZayavki.objects.create(kod_zayavki=z1, kod_produkcii=prod1, kolichestvo=100, cena_za_edinicu=Decimal('1200.00'), planovaya_data_izgotovleniya=date.today() + timedelta(days=10))
m.PoziciyaZayavki.objects.create(kod_zayavki=z1, kod_produkcii=prod3, kolichestvo=15, cena_za_edinicu=Decimal('2000.00'), planovaya_data_izgotovleniya=date.today() + timedelta(days=10))

z2 = m.Zayavka.objects.create(
    kod_partnera=p2, kod_sotrudnika=s1, kod_statusa=st_vypolnena,
    itogovaya_summa=Decimal('45000.00'),
    sposob_dostavki='Самовывоз'
)
m.PoziciyaZayavki.objects.create(kod_zayavki=z2, kod_produkcii=prod2, kolichestvo=100, cena_za_edinicu=Decimal('450.00'))
m.Oplata.objects.create(kod_zayavki=z2, tip_oplaty='Полная', summa=Decimal('45000.00'), data_oplaty=date.today() - timedelta(days=1))

z3 = m.Zayavka.objects.create(
    kod_partnera=p3, kod_sotrudnika=s1, kod_statusa=st_proizv,
    itogovaya_summa=Decimal('320000.00'),
    srok_predoplaty=date.today() + timedelta(days=2),
    sposob_dostavki='Доставка'
)
poz3_1 = m.PoziciyaZayavki.objects.create(kod_zayavki=z3, kod_produkcii=prod1, kolichestvo=200, cena_za_edinicu=Decimal('1200.00'), planovaya_data_izgotovleniya=date.today() + timedelta(days=5))
poz3_2 = m.PoziciyaZayavki.objects.create(kod_zayavki=z3, kod_produkcii=prod2, kolichestvo=200, cena_za_edinicu=Decimal('450.00'), planovaya_data_izgotovleniya=date.today() + timedelta(days=5))

m.PlanProizvodstva.objects.create(
    kod_pozicii=poz3_1, kod_ceha=ceh1, data_nachala=date.today() - timedelta(days=1),
    planovaya_data_okonchaniya=date.today() + timedelta(days=4), status_proizvodstva='В работе'
)
m.PlanProizvodstva.objects.create(
    kod_pozicii=poz3_2, kod_ceha=ceh2, data_nachala=date.today() - timedelta(days=1),
    planovaya_data_okonchaniya=date.today() + timedelta(days=2), status_proizvodstva='В работе'
)

print("✅ Заявки и производство созданы.")

# ============================================================
# 7. ДВИЖЕНИЕ МАТЕРИАЛОВ И ИСТОРИЯ РЕЙТИНГА
# ============================================================
print("📦 Движение материалов...")

m.DvizhenieMateriala.objects.create(
    kod_materiala=mat_glue, kod_tipa_operacii=op_prihod, kod_pozicii_zayavki=None,
    kod_sotrudnika=s3, kolichestvo=50, ostatok_posle=65,
    data_operacii=timezone.now() - timedelta(days=2), dokument_osnovanie='Накладная №12'
)
m.DvizhenieMateriala.objects.create(
    kod_materiala=mat_wood, kod_tipa_operacii=op_spisanie, kod_pozicii_zayavki=poz3_1,
    kod_sotrudnika=s3, kolichestvo=30, ostatok_posle=90,
    data_operacii=timezone.now() - timedelta(days=1), dokument_osnovanie='Заявка №3'
)
m.DvizhenieMateriala.objects.create(
    kod_materiala=mat_varnish, kod_tipa_operacii=op_rezerv, kod_pozicii_zayavki=poz3_1,
    kod_sotrudnika=s3, kolichestvo=20, ostatok_posle=35,
    data_operacii=timezone.now() - timedelta(hours=12), dokument_osnovanie='Заявка №3'
)

m.IstoriyaReytinga.objects.create(
    kod_partnera=p1, kod_sotrudnika=s1,
    staryy_reyting=Decimal('4.5'), novyy_reyting=Decimal('4.8'),
    data_izmeneniya=timezone.now() - timedelta(days=30),
    prichina='Объём продаж увеличен'
)

print("✅ Движение и история рейтинга созданы.")

# ============================================================
# 8. ПОЛЬЗОВАТЕЛИ И РОЛИ
# ============================================================
print("👤 Пользователи и роли...")

# Группы
admin_group, _ = Group.objects.get_or_create(name='admin')
manager_group, _ = Group.objects.get_or_create(name='manager')

# Права менеджеру (view)
for model in [m.Partner, m.Produkciya, m.Material, m.Sotrudnik,
              m.Zayavka, m.PlanProizvodstva, m.DvizhenieMateriala]:
    ct = ContentType.objects.get_for_model(model)
    perms = Permission.objects.filter(content_type=ct, codename__startswith='view_')
    manager_group.permissions.add(*perms)

# Пользователь admin (если нет)
admin_user, created = User.objects.get_or_create(username='admin')
if created:
    admin_user.set_password('admin123')
    admin_user.is_superuser = True
    admin_user.is_staff = True
    admin_user.first_name = 'Администратор'
    admin_user.save()

# Пользователь manager
manager_user, created = User.objects.get_or_create(username='manager')
if created:
    manager_user.set_password('manager123')
    manager_user.is_staff = False
    manager_user.first_name = 'Менеджер'
    manager_user.save()
manager_user.groups.add(manager_group)

print("\n🎉 ВСЁ ГОТОВО!")
print("Пользователи для входа:")
print("  admin    / admin123    (администратор — все права)")
print("  manager  / manager123  (менеджер — только просмотр)")
print(f"Партнёры: {m.Partner.objects.count()}")
print(f"Продукция: {m.Produkciya.objects.count()}")
print(f"Материалы: {m.Material.objects.count()}")
print(f"Сотрудники: {m.Sotrudnik.objects.count()}")
print(f"Заявки: {m.Zayavka.objects.count()}")