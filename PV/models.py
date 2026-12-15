from django.db import models


# ============================================================
# СПРАВОЧНИКИ-КЛАССИФИКАТОРЫ
# ============================================================

class TipPartnera(models.Model):
    kod_tipa_partnera = models.AutoField(primary_key=True)
    naimenovanie_tipa = models.CharField(max_length=100, verbose_name="Наименование типа")

    class Meta:
        db_table = 'tip_partnera'
        verbose_name = 'Тип партнёра'
        verbose_name_plural = 'Типы партнёров'

    def __str__(self):
        return self.naimenovanie_tipa


class TipMateriala(models.Model):
    kod_tipa_materiala = models.AutoField(primary_key=True)
    naimenovanie_tipa = models.CharField(max_length=100, verbose_name="Наименование типа")

    class Meta:
        db_table = 'tip_materiala'
        verbose_name = 'Тип материала'
        verbose_name_plural = 'Типы материалов'

    def __str__(self):
        return self.naimenovanie_tipa


class EdinicaIzmereniya(models.Model):
    kod_edinicy = models.AutoField(primary_key=True)
    naimenovanie_edinicy = models.CharField(max_length=50, verbose_name="Наименование единицы")

    class Meta:
        db_table = 'edinica_izmereniya'
        verbose_name = 'Единица измерения'
        verbose_name_plural = 'Единицы измерения'

    def __str__(self):
        return self.naimenovanie_edinicy


class TipOperacii(models.Model):
    kod_tipa_operacii = models.AutoField(primary_key=True)
    naimenovanie_operacii = models.CharField(max_length=100, verbose_name="Наименование операции")

    class Meta:
        db_table = 'tip_operacii'
        verbose_name = 'Тип операции'
        verbose_name_plural = 'Типы операций'

    def __str__(self):
        return self.naimenovanie_operacii


class TipProdukcii(models.Model):
    kod_tipa_produkcii = models.AutoField(primary_key=True)
    naimenovanie_tipa = models.CharField(max_length=100, verbose_name="Наименование типа")

    class Meta:
        db_table = 'tip_produkcii'
        verbose_name = 'Тип продукции'
        verbose_name_plural = 'Типы продукции'

    def __str__(self):
        return self.naimenovanie_tipa


class Ceh(models.Model):
    kod_ceha = models.AutoField(primary_key=True)
    nomer_ceha = models.CharField(max_length=20, verbose_name="Номер цеха")
    naimenovanie_ceha = models.CharField(max_length=200, verbose_name="Наименование цеха")

    class Meta:
        db_table = 'ceh'
        verbose_name = 'Цех'
        verbose_name_plural = 'Цеха'

    def __str__(self):
        return f"Цех №{self.nomer_ceha} — {self.naimenovanie_ceha}"


class Dolzhnost(models.Model):
    kod_dolzhnosti = models.AutoField(primary_key=True)
    naimenovanie_dolzhnosti = models.CharField(max_length=200, verbose_name="Наименование должности")

    class Meta:
        db_table = 'dolzhnost'
        verbose_name = 'Должность'
        verbose_name_plural = 'Должности'

    def __str__(self):
        return self.naimenovanie_dolzhnosti


class Otdel(models.Model):
    kod_otdela = models.AutoField(primary_key=True)
    naimenovanie_otdela = models.CharField(max_length=200, verbose_name="Наименование отдела")

    class Meta:
        db_table = 'otdel'
        verbose_name = 'Отдел'
        verbose_name_plural = 'Отделы'

    def __str__(self):
        return self.naimenovanie_otdela


class Oborudovanie(models.Model):
    kod_oborudovaniya = models.AutoField(primary_key=True)
    kod_ceha = models.ForeignKey(Ceh, on_delete=models.PROTECT, db_column='kod_ceha', verbose_name="Цех")
    naimenovanie = models.CharField(max_length=200, verbose_name="Наименование оборудования")

    class Meta:
        db_table = 'oborudovanie'
        verbose_name = 'Оборудование'
        verbose_name_plural = 'Оборудование'

    def __str__(self):
        return self.naimenovanie


class StatusZayavki(models.Model):
    kod_statusa = models.AutoField(primary_key=True)
    naimenovanie_statusa = models.CharField(max_length=100, verbose_name="Наименование статуса")

    class Meta:
        db_table = 'status_zayavki'
        verbose_name = 'Статус заявки'
        verbose_name_plural = 'Статусы заявок'

    def __str__(self):
        return self.naimenovanie_statusa


# ============================================================
# ПАРТНЁРЫ
# ============================================================

class Partner(models.Model):
    kod_partnera = models.AutoField(primary_key=True)
    kod_tipa_partnera = models.ForeignKey(TipPartnera, on_delete=models.PROTECT, db_column='kod_tipa_partnera',
                                          verbose_name="Тип партнёра")
    naimenovanie = models.CharField(max_length=300, verbose_name="Наименование")
    yuridicheskiy_adres = models.TextField(verbose_name="Юридический адрес")
    inn = models.CharField(max_length=12, verbose_name="ИНН")
    fio_direktora = models.CharField(max_length=200, verbose_name="ФИО директора")
    telefon = models.CharField(max_length=30, verbose_name="Телефон")
    email = models.EmailField(verbose_name="Email")
    put_k_logotipu = models.CharField(max_length=500, blank=True, verbose_name="Путь к логотипу")
    reyting = models.DecimalField(max_digits=3, decimal_places=1, default=0, verbose_name="Рейтинг")
    mesta_prodazh = models.TextField(blank=True, verbose_name="Места продаж")
    data_sozdaniya = models.DateField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        db_table = 'partner'
        verbose_name = 'Партнёр'
        verbose_name_plural = 'Партнёры'

    def __str__(self):
        return self.naimenovanie


class SkidkaPartnera(models.Model):
    kod_skidki = models.AutoField(primary_key=True)
    kod_partnera = models.ForeignKey(Partner, on_delete=models.CASCADE, db_column='kod_partnera',
                                     verbose_name="Партнёр")
    obem_ot = models.DecimalField(max_digits=15, decimal_places=2, verbose_name="Объём от")
    obem_do = models.DecimalField(max_digits=15, decimal_places=2, verbose_name="Объём до")
    procent_skidki = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Процент скидки")

    class Meta:
        db_table = 'skidka_partnera'
        verbose_name = 'Скидка партнёра'
        verbose_name_plural = 'Скидки партнёров'

    def __str__(self):
        return f"{self.kod_partnera}: {self.obem_ot}–{self.obem_do} → {self.procent_skidki}%"


# ============================================================
# ПОСТАВЩИКИ И МАТЕРИАЛЫ
# ============================================================

class Postavshik(models.Model):
    kod_postavshika = models.AutoField(primary_key=True)
    tip_postavshika = models.CharField(max_length=100, verbose_name="Тип поставщика")
    naimenovanie = models.CharField(max_length=300, verbose_name="Наименование")
    inn = models.CharField(max_length=12, verbose_name="ИНН")
    data_sozdaniya = models.DateField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        db_table = 'postavshik'
        verbose_name = 'Поставщик'
        verbose_name_plural = 'Поставщики'

    def __str__(self):
        return self.naimenovanie


class Material(models.Model):
    kod_materiala = models.AutoField(primary_key=True)
    kod_tipa_materiala = models.ForeignKey(TipMateriala, on_delete=models.PROTECT, db_column='kod_tipa_materiala',
                                           verbose_name="Тип материала")
    kod_postavshika = models.ForeignKey(Postavshik, on_delete=models.PROTECT, db_column='kod_postavshika',
                                        verbose_name="Поставщик")
    kod_edinicy = models.ForeignKey(EdinicaIzmereniya, on_delete=models.PROTECT, db_column='kod_edinicy',
                                    verbose_name="Единица измерения")
    naimenovanie = models.CharField(max_length=300, verbose_name="Наименование")
    kolichestvo_v_upakovke = models.DecimalField(max_digits=10, decimal_places=2,
                                                  verbose_name="Количество в упаковке")
    opisanie = models.TextField(blank=True, verbose_name="Описание")
    put_k_izobrazheniyu = models.CharField(max_length=500, blank=True, verbose_name="Путь к изображению")
    cena = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Цена")
    tekushiy_ostatok = models.DecimalField(max_digits=12, decimal_places=2, default=0,
                                           verbose_name="Текущий остаток")
    minimalniy_ostatok = models.DecimalField(max_digits=12, decimal_places=2, default=0,
                                             verbose_name="Минимальный остаток")

    class Meta:
        db_table = 'material'
        verbose_name = 'Материал'
        verbose_name_plural = 'Материалы'

    def __str__(self):
        return self.naimenovanie


class IstoriyaPostavok(models.Model):
    kod_postavki = models.AutoField(primary_key=True)
    kod_postavshika = models.ForeignKey(Postavshik, on_delete=models.CASCADE, db_column='kod_postavshika',
                                        verbose_name="Поставщик")
    kod_materiala = models.ForeignKey(Material, on_delete=models.CASCADE, db_column='kod_materiala',
                                      verbose_name="Материал")
    kolichestvo = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Количество")
    data_postavki = models.DateField(verbose_name="Дата поставки")
    ocenka_kachestva = models.DecimalField(max_digits=3, decimal_places=1, null=True, blank=True,
                                           verbose_name="Оценка качества")

    class Meta:
        db_table = 'istoriya_postavok'
        verbose_name = 'История поставок'
        verbose_name_plural = 'История поставок'

    def __str__(self):
        return f"Поставка №{self.kod_postavki} от {self.data_postavki}"


# ============================================================
# ПРОДУКЦИЯ
# ============================================================

class Produkciya(models.Model):
    kod_produkcii = models.AutoField(primary_key=True)
    kod_tipa_produkcii = models.ForeignKey(TipProdukcii, on_delete=models.PROTECT, db_column='kod_tipa_produkcii',
                                           verbose_name="Тип продукции")
    kod_ceha = models.ForeignKey(Ceh, on_delete=models.PROTECT, db_column='kod_ceha', verbose_name="Цех")
    artikul = models.CharField(max_length=50, unique=True, verbose_name="Артикул")
    naimenovanie = models.CharField(max_length=300, verbose_name="Наименование")
    opisanie = models.TextField(blank=True, verbose_name="Описание")
    put_k_izobrazheniyu = models.CharField(max_length=500, blank=True, verbose_name="Путь к изображению")
    min_cena_dlya_partnera = models.DecimalField(max_digits=12, decimal_places=2,
                                                  verbose_name="Мин. цена для партнёра")
    dlina_upakovki = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Длина упаковки")
    shirina_upakovki = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Ширина упаковки")
    vysota_upakovki = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Высота упаковки")
    ves_bez_upakovki = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Вес без упаковки")
    ves_s_upakovkoy = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Вес с упаковкой")
    put_k_sertifikatu = models.CharField(max_length=500, blank=True, verbose_name="Путь к сертификату")
    nomer_standarta = models.CharField(max_length=100, blank=True, verbose_name="Номер стандарта")
    vremya_izgotovleniya_dn = models.PositiveIntegerField(verbose_name="Время изготовления (дн.)")
    sebestoimost = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Себестоимость")
    kol_vo_personala = models.PositiveIntegerField(verbose_name="Кол-во персонала")

    class Meta:
        db_table = 'produkciya'
        verbose_name = 'Продукция'
        verbose_name_plural = 'Продукция'

    def __str__(self):
        return f"{self.artikul} — {self.naimenovanie}"


class IstoriyaCen(models.Model):
    kod_zapisi = models.AutoField(primary_key=True)
    kod_produkcii = models.ForeignKey(Produkciya, on_delete=models.CASCADE, db_column='kod_produkcii',
                                      verbose_name="Продукция")
    staraya_cena = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Старая цена")
    novaya_cena = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Новая цена")
    data_izmeneniya = models.DateField(verbose_name="Дата изменения")

    class Meta:
        db_table = 'istoriya_cen'
        verbose_name = 'История цен'
        verbose_name_plural = 'История цен'


class Specifikaciya(models.Model):
    kod_stroki = models.AutoField(primary_key=True)
    kod_produkcii = models.ForeignKey(Produkciya, on_delete=models.CASCADE, db_column='kod_produkcii',
                                      verbose_name="Продукция")
    kod_materiala = models.ForeignKey(Material, on_delete=models.PROTECT, db_column='kod_materiala',
                                      verbose_name="Материал")
    kolichestvo_na_edinicu = models.DecimalField(max_digits=12, decimal_places=2,
                                                  verbose_name="Количество на единицу")

    class Meta:
        db_table = 'specifikaciya'
        verbose_name = 'Спецификация'
        verbose_name_plural = 'Спецификация'
        unique_together = ('kod_produkcii', 'kod_materiala')


# ============================================================
# СОТРУДНИКИ
# ============================================================

class Sotrudnik(models.Model):
    kod_sotrudnika = models.AutoField(primary_key=True)
    kod_dolzhnosti = models.ForeignKey(Dolzhnost, on_delete=models.PROTECT, db_column='kod_dolzhnosti',
                                       verbose_name="Должность")
    kod_otdela = models.ForeignKey(Otdel, on_delete=models.PROTECT, db_column='kod_otdela',
                                   verbose_name="Отдел")
    fio = models.CharField(max_length=300, verbose_name="ФИО")
    data_rozhdeniya = models.DateField(verbose_name="Дата рождения")
    seriya_pasporta = models.CharField(max_length=10, verbose_name="Серия паспорта")
    nomer_pasporta = models.CharField(max_length=20, verbose_name="Номер паспорта")
    bankovskiy_schet = models.CharField(max_length=30, verbose_name="Банковский счёт")
    semeynoe_polozhenie = models.CharField(max_length=100, blank=True, verbose_name="Семейное положение")
    sostoyanie_zdorovya = models.TextField(blank=True, verbose_name="Состояние здоровья")
    telefon = models.CharField(max_length=30, verbose_name="Телефон")
    email = models.EmailField(verbose_name="Email")
    data_priema = models.DateField(verbose_name="Дата приёма")
    status = models.CharField(max_length=50, default='Активен', verbose_name="Статус")

    class Meta:
        db_table = 'sotrudnik'
        verbose_name = 'Сотрудник'
        verbose_name_plural = 'Сотрудники'

    def __str__(self):
        return self.fio


class DopuskKOborudovaniyu(models.Model):
    kod_dopuska = models.AutoField(primary_key=True)
    kod_sotrudnika = models.ForeignKey(Sotrudnik, on_delete=models.CASCADE, db_column='kod_sotrudnika',
                                       verbose_name="Сотрудник")
    kod_oborudovaniya = models.ForeignKey(Oborudovanie, on_delete=models.CASCADE, db_column='kod_oborudovaniya',
                                          verbose_name="Оборудование")
    data_dopuska = models.DateField(verbose_name="Дата допуска")

    class Meta:
        db_table = 'dopusk_k_oborudovaniyu'
        verbose_name = 'Допуск к оборудованию'
        verbose_name_plural = 'Допуски к оборудованию'
        unique_together = ('kod_sotrudnika', 'kod_oborudovaniya')


class KartaDostupa(models.Model):
    kod_karty = models.AutoField(primary_key=True)
    kod_sotrudnika = models.ForeignKey(Sotrudnik, on_delete=models.CASCADE, db_column='kod_sotrudnika',
                                       verbose_name="Сотрудник")
    nomer_karty = models.CharField(max_length=50, unique=True, verbose_name="Номер карты")
    data_vydachi = models.DateField(verbose_name="Дата выдачи")
    status = models.CharField(max_length=50, default='Активна', verbose_name="Статус")

    class Meta:
        db_table = 'karta_dostupa'
        verbose_name = 'Карта доступа'
        verbose_name_plural = 'Карты доступа'

    def __str__(self):
        return f"Карта {self.nomer_karty} — {self.kod_sotrudnika.fio}"


class ZhurnalDostupa(models.Model):
    kod_zapisi = models.AutoField(primary_key=True)
    kod_karty = models.ForeignKey(KartaDostupa, on_delete=models.CASCADE, db_column='kod_karty',
                                  verbose_name="Карта")
    kod_turniketa = models.CharField(max_length=50, verbose_name="Код турникета")
    napravlenie = models.CharField(max_length=10, verbose_name="Направление")
    vremya_sobytiya = models.DateTimeField(verbose_name="Время события")

    class Meta:
        db_table = 'zhurnal_dostupa'
        verbose_name = 'Журнал доступа'
        verbose_name_plural = 'Журнал доступа'


# ============================================================
# ЗАЯВКИ
# ============================================================

class Zayavka(models.Model):
    kod_zayavki = models.AutoField(primary_key=True)
    kod_partnera = models.ForeignKey(Partner, on_delete=models.PROTECT, db_column='kod_partnera',
                                     verbose_name="Партнёр")
    kod_sotrudnika = models.ForeignKey(Sotrudnik, on_delete=models.PROTECT, db_column='kod_sotrudnika',
                                       verbose_name="Менеджер")
    kod_statusa = models.ForeignKey(StatusZayavki, on_delete=models.PROTECT, db_column='kod_statusa',
                                    verbose_name="Статус")
    data_zayavki = models.DateField(auto_now_add=True, verbose_name="Дата заявки")
    itogovaya_summa = models.DecimalField(max_digits=15, decimal_places=2, default=0,
                                          verbose_name="Итоговая сумма")
    srok_predoplaty = models.DateField(null=True, blank=True, verbose_name="Срок предоплаты")
    sposob_dostavki = models.CharField(max_length=50, blank=True, verbose_name="Способ доставки")
    kommentariy = models.TextField(blank=True, verbose_name="Комментарий")

    class Meta:
        db_table = 'zayavka'
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'

    def __str__(self):
        return f"Заявка №{self.kod_zayavki} — {self.kod_partnera.naimenovanie}"


class PoziciyaZayavki(models.Model):
    kod_pozicii = models.AutoField(primary_key=True)
    kod_zayavki = models.ForeignKey(Zayavka, on_delete=models.CASCADE, db_column='kod_zayavki',
                                    verbose_name="Заявка")
    kod_produkcii = models.ForeignKey(Produkciya, on_delete=models.PROTECT, db_column='kod_produkcii',
                                      verbose_name="Продукция")
    kolichestvo = models.PositiveIntegerField(verbose_name="Количество")
    cena_za_edinicu = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Цена за единицу")
    planovaya_data_izgotovleniya = models.DateField(null=True, blank=True,
                                                    verbose_name="Плановая дата изготовления")

    class Meta:
        db_table = 'poziciya_zayavki'
        verbose_name = 'Позиция заявки'
        verbose_name_plural = 'Позиции заявок'


class Oplata(models.Model):
    kod_oplaty = models.AutoField(primary_key=True)
    kod_zayavki = models.ForeignKey(Zayavka, on_delete=models.CASCADE, db_column='kod_zayavki',
                                    verbose_name="Заявка")
    tip_oplaty = models.CharField(max_length=50, verbose_name="Тип оплаты")
    summa = models.DecimalField(max_digits=15, decimal_places=2, verbose_name="Сумма")
    data_oplaty = models.DateField(verbose_name="Дата оплаты")

    class Meta:
        db_table = 'oplata'
        verbose_name = 'Оплата'
        verbose_name_plural = 'Оплаты'


# ============================================================
# ПРОИЗВОДСТВО
# ============================================================

class PlanProizvodstva(models.Model):
    kod_plana = models.AutoField(primary_key=True)
    kod_pozicii = models.ForeignKey(PoziciyaZayavki, on_delete=models.CASCADE, db_column='kod_pozicii',
                                    verbose_name="Позиция заявки")
    kod_ceha = models.ForeignKey(Ceh, on_delete=models.PROTECT, db_column='kod_ceha', verbose_name="Цех")
    data_nachala = models.DateField(verbose_name="Дата начала")
    planovaya_data_okonchaniya = models.DateField(verbose_name="Плановая дата окончания")
    fakticheskaya_data_okonchaniya = models.DateField(null=True, blank=True,
                                                      verbose_name="Фактическая дата окончания")
    status_proizvodstva = models.CharField(max_length=50, default='Ожидает', verbose_name="Статус производства")

    class Meta:
        db_table = 'plan_proizvodstva'
        verbose_name = 'План производства'
        verbose_name_plural = 'Планы производства'


# ============================================================
# ДВИЖЕНИЕ МАТЕРИАЛОВ (СКЛАД)
# ============================================================

class DvizhenieMateriala(models.Model):
    kod_dvizheniya = models.AutoField(primary_key=True)
    kod_materiala = models.ForeignKey(Material, on_delete=models.PROTECT, db_column='kod_materiala',
                                      verbose_name="Материал")
    kod_tipa_operacii = models.ForeignKey(TipOperacii, on_delete=models.PROTECT, db_column='kod_tipa_operacii',
                                          verbose_name="Тип операции")
    kod_pozicii_zayavki = models.ForeignKey(PoziciyaZayavki, on_delete=models.SET_NULL, null=True, blank=True,
                                            db_column='kod_pozicii_zayavki', verbose_name="Позиция заявки")
    kod_sotrudnika = models.ForeignKey(Sotrudnik, on_delete=models.PROTECT, db_column='kod_sotrudnika',
                                       verbose_name="Сотрудник")
    kolichestvo = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Количество")
    ostatok_posle = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Остаток после")
    data_operacii = models.DateTimeField(verbose_name="Дата операции")
    dokument_osnovanie = models.CharField(max_length=300, blank=True, verbose_name="Документ-основание")

    class Meta:
        db_table = 'dvizhenie_materiala'
        verbose_name = 'Движение материала'
        verbose_name_plural = 'Движения материалов'


class IstoriyaReytinga(models.Model):
    kod_zapisi = models.AutoField(primary_key=True)
    kod_partnera = models.ForeignKey(Partner, on_delete=models.CASCADE, db_column='kod_partnera',
                                     verbose_name="Партнёр")
    kod_sotrudnika = models.ForeignKey(Sotrudnik, on_delete=models.PROTECT, db_column='kod_sotrudnika',
                                       verbose_name="Сотрудник")
    staryy_reyting = models.DecimalField(max_digits=3, decimal_places=1, verbose_name="Старый рейтинг")
    novyy_reyting = models.DecimalField(max_digits=3, decimal_places=1, verbose_name="Новый рейтинг")
    data_izmeneniya = models.DateTimeField(verbose_name="Дата изменения")
    prichina = models.TextField(blank=True, verbose_name="Причина")

    class Meta:
        db_table = 'istoriya_reytinga'
        verbose_name = 'История рейтинга'
        verbose_name_plural = 'История рейтинга'

class AdminLoginLog(models.Model):
    """Лог входов в админку. Без внешних ключей (без связей с другими таблицами)."""
    username = models.CharField(max_length=150, verbose_name="Логин")
    ip_address = models.GenericIPAddressField(null=True, blank=True, verbose_name="IP-адрес")
    user_agent = models.TextField(blank=True, verbose_name="User-Agent")
    login_time = models.DateTimeField(auto_now_add=True, verbose_name="Время входа")
    is_success = models.BooleanField(default=True, verbose_name="Успешно")

    class Meta:
        db_table = 'admin_login_log'
        verbose_name = 'Лог входа в админку'
        verbose_name_plural = 'Логи входов в админку'
        ordering = ['-login_time']

    def __str__(self):
        return f"{self.username} — {self.login_time:%d.%m.%Y %H:%M} — {'OK' if self.is_success else 'FAIL'}"