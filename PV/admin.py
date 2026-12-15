from django.contrib import admin
from .models import *

# Регистрируем все модели в админке с русскими названиями
admin.site.register(TipPartnera)
admin.site.register(TipMateriala)
admin.site.register(EdinicaIzmereniya)
admin.site.register(TipOperacii)
admin.site.register(TipProdukcii)
admin.site.register(Ceh)
admin.site.register(Dolzhnost)
admin.site.register(Otdel)
admin.site.register(Oborudovanie)
admin.site.register(StatusZayavki)
admin.site.register(Partner)
admin.site.register(SkidkaPartnera)
admin.site.register(Postavshik)
admin.site.register(Material)
admin.site.register(IstoriyaPostavok)
admin.site.register(Produkciya)
admin.site.register(IstoriyaCen)
admin.site.register(Specifikaciya)
admin.site.register(Sotrudnik)
admin.site.register(DopuskKOborudovaniyu)
admin.site.register(KartaDostupa)
admin.site.register(ZhurnalDostupa)
admin.site.register(Zayavka)
admin.site.register(PoziciyaZayavki)
admin.site.register(Oplata)
admin.site.register(PlanProizvodstva)
admin.site.register(DvizhenieMateriala)
admin.site.register(IstoriyaReytinga)

@admin.register(AdminLoginLog)
class AdminLoginLogAdmin(admin.ModelAdmin):
    list_display = ('username', 'ip_address', 'login_time', 'is_success')
    list_filter = ('is_success', 'login_time')
    search_fields = ('username', 'ip_address')
    readonly_fields = ('username', 'ip_address', 'user_agent', 'login_time', 'is_success')
    ordering = ('-login_time',)

    def has_add_permission(self, request):
        return False  # логи только добавляются сигналом

    def has_change_permission(self, request, obj=None):
        return False  # запрет редактирования

    def has_delete_permission(self, request, obj=None):
        return True
