from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView, View
)
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib import messages
from django.db import models
from django.db.models import Q
from django.contrib.auth.models import User
from django.http import JsonResponse

from .models import (
    Partner, Produkciya, TipProdukcii, Ceh,
    Material,
    DvizhenieMateriala,
    Sotrudnik, 
    Zayavka, StatusZayavki, PlanProizvodstva,
)
from .forms import (
    PartnerForm, ProdukciyaForm, SotrudnikForm, MaterialForm,
    ZayavkaForm, UserRoleForm, MaterialCalcForm,
)
from .decorators import is_admin
from .calc_utils import calculate_material_need, calculate_partner_discount
from .export_utils import export_rows_to_csv, make_export_filename
from django.contrib.auth.decorators import login_required

# ============================================================
# МИКСИНЫ
# ============================================================
class AdminRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """Доступ только администратору."""
    def test_func(self):
        return is_admin(self.request.user)

    def handle_no_permission(self):
        messages.error(self.request, 'Доступ запрещён: требуется роль администратора.')
        return redirect('PV:home')


class AdminContextMixin:
    """Добавляет is_admin в контекст шаблона."""
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['is_admin'] = is_admin(self.request.user)
        return context


# ============================================================
# ГЛАВНАЯ
# ============================================================
class HomeView(LoginRequiredMixin, AdminContextMixin, TemplateView):
    template_name = 'PV/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update({
            'user_fio': self.request.user.get_full_name() or self.request.user.username,
            'aktivnye_zayavki': Zayavka.objects.exclude(
                kod_statusa__naimenovanie_statusa__in=['Выполнена', 'Отменена']
            ).count(),
            'materialy_nizhe_normy': Material.objects.filter(
                tekushiy_ostatok__lt=models.F('minimalniy_ostatok')
            ).count(),
            'sotrudnikov_v_cehu': Sotrudnik.objects.filter(
                kod_otdela__naimenovanie_otdela__icontains='цех', status='Активен'
            ).count(),
            'partnerov_v_baze': Partner.objects.count(),
        })
        return context


class LogoutConfirmView(LoginRequiredMixin, TemplateView):
    template_name = 'PV/logout.html'


# ============================================================
# ПАРТНЁРЫ
# ============================================================
class PartnerListView(LoginRequiredMixin, AdminContextMixin, ListView):
    model = Partner
    template_name = 'PV/partner_list.html'
    context_object_name = 'partners'
    paginate_by = 10

    def get_queryset(self):
        qs = Partner.objects.select_related('kod_tipa_partnera').order_by('kod_partnera')
        query = self.request.GET.get('q', '')
        if query:
            qs = qs.filter(Q(naimenovanie__icontains=query) | Q(inn__icontains=query))
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        context['total_partners'] = Partner.objects.count()
        return context


class PartnerDetailView(LoginRequiredMixin, AdminContextMixin, DetailView):
    model = Partner
    template_name = 'PV/partner_detail.html'
    context_object_name = 'partner'

    def get_queryset(self):
        return Partner.objects.select_related('kod_tipa_partnera').prefetch_related(
            'skidkapartnera_set', 'zayavka_set'
        )


class PartnerCreateView(AdminRequiredMixin, CreateView):
    model = Partner
    form_class = PartnerForm
    template_name = 'PV/partner_form.html'
    success_url = reverse_lazy('PV:partner_list')

    def form_valid(self, form):
        messages.success(self.request, 'Партнер успешно добавлен!')
        return super().form_valid(form)


class PartnerUpdateView(AdminRequiredMixin, UpdateView):
    model = Partner
    form_class = PartnerForm
    template_name = 'PV/partner_form.html'
    success_url = reverse_lazy('PV:partner_list')

    def form_valid(self, form):
        messages.success(self.request, 'Партнер обновлён!')
        return super().form_valid(form)


class PartnerDeleteView(AdminRequiredMixin, DeleteView):
    model = Partner
    template_name = 'PV/partner_confirm_delete.html'
    success_url = reverse_lazy('PV:partner_list')

    def form_valid(self, form):
        messages.success(self.request, 'Партнер удалён!')
        return super().form_valid(form)


# ============================================================
# ПРОДУКЦИЯ
# ============================================================
class ProdukciyaListView(LoginRequiredMixin, AdminContextMixin, ListView):
    model = Produkciya
    template_name = 'PV/produkciya_list.html'
    context_object_name = 'produkcii'
    paginate_by = 10

    def get_queryset(self):
        qs = Produkciya.objects.select_related('kod_tipa_produkcii', 'kod_ceha')
        query = self.request.GET.get('q', '')
        tip = self.request.GET.get('tip', '')
        if query:
            qs = qs.filter(Q(artikul__icontains=query) | Q(naimenovanie__icontains=query))
        if tip:
            qs = qs.filter(kod_tipa_produkcii_id=tip)
        return qs.order_by('kod_produkcii')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tipy'] = TipProdukcii.objects.all()
        context['query'] = self.request.GET.get('q', '')
        context['selected_tip'] = self.request.GET.get('tip', '')
        return context


class ProdukciyaDetailView(LoginRequiredMixin, AdminContextMixin, DetailView):
    model = Produkciya
    template_name = 'PV/produkciya_detail.html'
    context_object_name = 'produkciya'

    def get_queryset(self):
        return Produkciya.objects.select_related(
            'kod_tipa_produkcii', 'kod_ceha'
        ).prefetch_related('specifikaciya_set', 'istoriyacen_set')


class ProdukciyaCreateView(AdminRequiredMixin, CreateView):
    model = Produkciya
    form_class = ProdukciyaForm
    template_name = 'PV/produkciya_form.html'
    success_url = reverse_lazy('PV:produkciya_list')

    def form_valid(self, form):
        messages.success(self.request, 'Продукция добавлена!')
        return super().form_valid(form)


class ProdukciyaUpdateView(AdminRequiredMixin, UpdateView):
    model = Produkciya
    form_class = ProdukciyaForm
    template_name = 'PV/produkciya_form.html'
    success_url = reverse_lazy('PV:produkciya_list')

    def form_valid(self, form):
        messages.success(self.request, 'Продукция обновлена!')
        return super().form_valid(form)


class ProdukciyaDeleteView(AdminRequiredMixin, DeleteView):
    model = Produkciya
    template_name = 'PV/produkciya_confirm_delete.html'
    success_url = reverse_lazy('PV:produkciya_list')

    def form_valid(self, form):
        messages.success(self.request, 'Продукция удалена!')
        return super().form_valid(form)


# ============================================================
# СКЛАД
# ============================================================
class SkladListView(LoginRequiredMixin, AdminContextMixin, ListView):
    model = Material
    template_name = 'PV/sklad_list.html'
    context_object_name = 'materials'
    paginate_by = 10

    def get_queryset(self):
        qs = Material.objects.select_related(
            'kod_edinicy', 'kod_postavshika', 'kod_tipa_materiala'
        )
        query = self.request.GET.get('q', '')
        if query:
            qs = qs.filter(naimenovanie__icontains=query)
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        context['nizhe_normy'] = Material.objects.filter(
            tekushiy_ostatok__lt=models.F('minimalniy_ostatok')
        ).count()
        return context


class SkladCreateView(AdminRequiredMixin, CreateView):
    model = Material
    form_class = MaterialForm
    template_name = 'PV/sklad_form.html'
    success_url = reverse_lazy('PV:sklad_list')

    def form_valid(self, form):
        messages.success(self.request, 'Материал добавлен!')
        return super().form_valid(form)


class SkladUpdateView(AdminRequiredMixin, UpdateView):
    model = Material
    form_class = MaterialForm
    template_name = 'PV/sklad_form.html'
    success_url = reverse_lazy('PV:sklad_list')

    def form_valid(self, form):
        messages.success(self.request, 'Материал обновлён!')
        return super().form_valid(form)


class SkladDeleteView(AdminRequiredMixin, DeleteView):
    model = Material
    template_name = 'PV/sklad_confirm_delete.html'
    success_url = reverse_lazy('PV:sklad_list')

    def form_valid(self, form):
        messages.success(self.request, 'Материал удалён!')
        return super().form_valid(form)


class SkladHistoryView(LoginRequiredMixin, AdminContextMixin, ListView):
    model = DvizhenieMateriala
    template_name = 'PV/sklad_history.html'
    context_object_name = 'movements'
    paginate_by = 20

    def get_queryset(self):
        return DvizhenieMateriala.objects.select_related(
            'kod_materiala', 'kod_tipa_operacii', 'kod_sotrudnika'
        ).order_by('-data_operacii')


# ============================================================
# ПРОИЗВОДСТВО
# ============================================================
class ProizvodstvoListView(LoginRequiredMixin, AdminContextMixin, ListView):
    model = PlanProizvodstva
    template_name = 'PV/proizvodstvo_list.html'
    context_object_name = 'plans'
    paginate_by = 10

    def get_queryset(self):
        return PlanProizvodstva.objects.select_related(
            'kod_pozicii__kod_produkcii', 'kod_ceha'
        ).order_by('-kod_plana')


# ============================================================
# СОТРУДНИКИ
# ============================================================
class SotrudnikListView(LoginRequiredMixin, AdminContextMixin, ListView):
    model = Sotrudnik
    template_name = 'PV/sotrudnik_list.html'
    context_object_name = 'sotrudniki'
    paginate_by = 10

    def get_queryset(self):
        qs = Sotrudnik.objects.select_related('kod_dolzhnosti', 'kod_otdela')
        query = self.request.GET.get('q', '')
        if query:
            qs = qs.filter(fio__icontains=query)
        return qs.order_by('kod_sotrudnika')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        return context


class SotrudnikDetailView(LoginRequiredMixin, AdminContextMixin, DetailView):
    model = Sotrudnik
    template_name = 'PV/sotrudnik_detail.html'
    context_object_name = 'sotrudnik'

    def get_queryset(self):
        return Sotrudnik.objects.select_related(
            'kod_dolzhnosti', 'kod_otdela'
        ).prefetch_related('dopusk_k_oborudovaniyu_set', 'karta_dostupa_set')


class SotrudnikCreateView(AdminRequiredMixin, CreateView):
    model = Sotrudnik
    form_class = SotrudnikForm
    template_name = 'PV/sotrudnik_form.html'
    success_url = reverse_lazy('PV:sotrudnik_list')

    def form_valid(self, form):
        messages.success(self.request, 'Сотрудник добавлен!')
        return super().form_valid(form)


class SotrudnikUpdateView(AdminRequiredMixin, UpdateView):
    model = Sotrudnik
    form_class = SotrudnikForm
    template_name = 'PV/sotrudnik_form.html'
    success_url = reverse_lazy('PV:sotrudnik_list')

    def form_valid(self, form):
        messages.success(self.request, 'Данные сотрудника обновлены!')
        return super().form_valid(form)


class SotrudnikDeleteView(AdminRequiredMixin, DeleteView):
    model = Sotrudnik
    template_name = 'PV/sotrudnik_confirm_delete.html'
    success_url = reverse_lazy('PV:sotrudnik_list')

    def form_valid(self, form):
        messages.success(self.request, 'Сотрудник удалён!')
        return super().form_valid(form)


# ============================================================
# ЗАЯВКИ
# ============================================================
class ZayavkaListView(LoginRequiredMixin, AdminContextMixin, ListView):
    model = Zayavka
    template_name = 'PV/zayavka_list.html'
    context_object_name = 'zayavki'
    paginate_by = 10

    def get_queryset(self):
        qs = Zayavka.objects.select_related(
            'kod_partnera', 'kod_statusa', 'kod_sotrudnika'
        ).order_by('-data_zayavki')
        query = self.request.GET.get('q', '')
        status_id = self.request.GET.get('status', '')
        if query:
            qs = qs.filter(kod_partnera__naimenovanie__icontains=query)
        if status_id:
            qs = qs.filter(kod_statusa_id=status_id)
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['statusy'] = StatusZayavki.objects.all()
        context['query'] = self.request.GET.get('q', '')
        context['selected_status'] = self.request.GET.get('status', '')
        return context


class ZayavkaDetailView(LoginRequiredMixin, AdminContextMixin, DetailView):
    model = Zayavka
    template_name = 'PV/zayavka_detail.html'
    context_object_name = 'zayavka'

    def get_queryset(self):
        return Zayavka.objects.select_related(
            'kod_partnera', 'kod_statusa', 'kod_sotrudnika'
        ).prefetch_related('poziciyazayavki_set__kod_produkcii', 'oplata_set')


class ZayavkaCreateView(AdminRequiredMixin, CreateView):
    model = Zayavka
    form_class = ZayavkaForm
    template_name = 'PV/zayavka_form.html'
    success_url = reverse_lazy('PV:zayavka_list')

    def form_valid(self, form):
        messages.success(self.request, 'Заявка создана!')
        return super().form_valid(form)


class ZayavkaUpdateView(AdminRequiredMixin, UpdateView):
    model = Zayavka
    form_class = ZayavkaForm
    template_name = 'PV/zayavka_form.html'
    success_url = reverse_lazy('PV:zayavka_list')

    def form_valid(self, form):
        messages.success(self.request, 'Заявка обновлена!')
        return super().form_valid(form)


class ZayavkaDeleteView(AdminRequiredMixin, DeleteView):
    model = Zayavka
    template_name = 'PV/zayavka_confirm_delete.html'
    success_url = reverse_lazy('PV:zayavka_list')

    def form_valid(self, form):
        messages.success(self.request, 'Заявка удалена!')
        return super().form_valid(form)


# ============================================================
# ПОЛЬЗОВАТЕЛИ (админ)
# ============================================================
class UserListView(AdminRequiredMixin, ListView):
    model = User
    template_name = 'PV/user_list.html'
    context_object_name = 'users'

    def get_queryset(self):
        return User.objects.all().prefetch_related('groups').order_by('username')


class UserRoleEditView(AdminRequiredMixin, UpdateView):
    model = User
    form_class = UserRoleForm
    template_name = 'PV/user_role_form.html'
    context_object_name = 'user_obj'
    success_url = reverse_lazy('PV:user_list')

    def form_valid(self, form):
        user_obj = form.save(commit=False)
        role_group = form.cleaned_data['role']
        user_obj.groups.clear()
        if role_group:
            user_obj.groups.add(role_group)
        user_obj.save()
        messages.success(self.request, f'Роль пользователя {user_obj.username} обновлена!')
        return redirect(self.success_url)


# ============================================================
# РАСЧЁТ МАТЕРИАЛА (FBV оставляем, т.к. это не CRUD)
# ============================================================
@login_required
def material_calc(request):
    result = None
    error = None
    if request.method == 'POST':
        form = MaterialCalcForm(request.POST)
        if form.is_valid():
            tip_id = form.cleaned_data['tip_produkcii'].kod_tipa_produkcii
            mat_id = form.cleaned_data['material'].kod_materiala
            qty = form.cleaned_data['quantity']
            brak = form.cleaned_data['brak_percent'] or 0
            res = calculate_material_need(tip_id, mat_id, qty, brak)
            if res == -1:
                error = 'Ошибка расчета: проверьте корректность введенных ID и параметров'
            else:
                result = {
                    'amount': res, 'brak': brak,
                    'tip': form.cleaned_data['tip_produkcii'].naimenovanie_tipa,
                    'material': form.cleaned_data['material'].naimenovanie,
                    'quantity': qty,
                }
        else:
            error = 'Ошибка расчета: проверьте корректность введенных ID и параметров'
    else:
        form = MaterialCalcForm()
    return render(request, 'PV/material_calc.html', {
        'form': form, 'result': result, 'error': error,
        'is_admin': is_admin(request.user),
    })


# ============================================================
# ЭКСПОРТ CSV (оставляем FBV)
# ============================================================
@login_required
def partner_export_csv(request):
    query = request.GET.get('q', '')
    qs = Partner.objects.select_related('kod_tipa_partnera').order_by('kod_partnera')
    if query:
        qs = qs.filter(Q(naimenovanie__icontains=query) | Q(inn__icontains=query))

    headers = ['№', 'Наименование', 'ИНН', 'Тип', 'Рейтинг', 'Телефон', 'Email', 'Адрес']
    rows = [[p.kod_partnera, p.naimenovanie, p.inn,
             p.kod_tipa_partnera.naimenovanie_tipa, str(p.reyting),
             p.telefon, p.email, p.yuridicheskiy_adres] for p in qs]

    path, error = export_rows_to_csv(headers, rows, make_export_filename('partners'))
    if error:
        messages.error(request, error)
    else:
        messages.success(request, f'Список партнёров сохранён: {path}')
    return redirect('PV:partner_list')


@login_required
def sklad_history_export_csv(request):
    movements = DvizhenieMateriala.objects.select_related(
        'kod_materiala', 'kod_tipa_operacii', 'kod_sotrudnika'
    ).order_by('-data_operacii')[:500]

    headers = ['Дата', 'Материал', 'Операция', 'Кол-во', 'Остаток после', 'Основание', 'Сотрудник']
    rows = [[mv.data_operacii.strftime('%d.%m.%Y %H:%M') if mv.data_operacii else '',
             mv.kod_materiala.naimenovanie, mv.kod_tipa_operacii.naimenovanie_operacii,
             str(mv.kolichestvo), str(mv.ostatok_posle), mv.dokument_osnovanie,
             mv.kod_sotrudnika.fio] for mv in movements]

    path, error = export_rows_to_csv(headers, rows, make_export_filename('material_history'))
    if error:
        messages.error(request, error)
    else:
        messages.success(request, f'История движения сохранена: {path}')
    return redirect('PV:sklad_history')

class PartnerDetailView(LoginRequiredMixin, AdminContextMixin, DetailView):
    model = Partner
    template_name = 'PV/partner_detail.html'
    context_object_name = 'partner'

    def get_queryset(self):
        return Partner.objects.select_related('kod_tipa_partnera').prefetch_related(
            'skidkapartnera_set', 'zayavka_set'
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['discount_info'] = calculate_partner_discount(self.object.pk)
        return context