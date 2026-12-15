from django import forms
from .models import (
    Partner, Produkciya, Material, Sotrudnik,
    Zayavka, PoziciyaZayavki, DvizhenieMateriala, TipProdukcii
)
from django.contrib.auth.models import User, Group


class PartnerForm(forms.ModelForm):
    class Meta:
        model = Partner
        fields = [
            'kod_tipa_partnera', 'naimenovanie', 'inn',
            'yuridicheskiy_adres', 'fio_direktora',
            'telefon', 'email', 'reyting', 'mesta_prodazh'
        ]
        widgets = {
            'kod_tipa_partnera': forms.Select(attrs={'class': 'form-select'}),
            'naimenovanie': forms.TextInput(attrs={'class': 'form-select'}),
            'inn': forms.TextInput(attrs={'class': 'form-select'}),
            'yuridicheskiy_adres': forms.Textarea(attrs={'class': 'form-select', 'rows': 2}),
            'fio_direktora': forms.TextInput(attrs={'class': 'form-select'}),
            'telefon': forms.TextInput(attrs={'class': 'form-select'}),
            'email': forms.EmailInput(attrs={'class': 'form-select'}),
            'reyting': forms.NumberInput(attrs={'class': 'form-select', 'step': '0.1', 'min': '0', 'max': '5'}),
            'mesta_prodazh': forms.Textarea(attrs={'class': 'form-select', 'rows': 2}),
        }


class ProdukciyaForm(forms.ModelForm):
    class Meta:
        model = Produkciya
        fields = [
            'kod_tipa_produkcii', 'kod_ceha', 'artikul', 'naimenovanie',
            'opisanie', 'min_cena_dlya_partnera',
            'dlina_upakovki', 'shirina_upakovki', 'vysota_upakovki',
            'ves_bez_upakovki', 'ves_s_upakovkoy',
            'nomer_standarta', 'vremya_izgotovleniya_dn',
            'sebestoimost', 'kol_vo_personala'
        ]
        widgets = {
            'kod_tipa_produkcii': forms.Select(attrs={'class': 'form-select'}),
            'kod_ceha': forms.Select(attrs={'class': 'form-select'}),
            'artikul': forms.TextInput(attrs={'class': 'form-select'}),
            'naimenovanie': forms.TextInput(attrs={'class': 'form-select'}),
            'opisanie': forms.Textarea(attrs={'class': 'form-select', 'rows': 2}),
            'min_cena_dlya_partnera': forms.NumberInput(attrs={'class': 'form-select', 'step': '0.01'}),
            'dlina_upakovki': forms.NumberInput(attrs={'class': 'form-select', 'step': '0.01'}),
            'shirina_upakovki': forms.NumberInput(attrs={'class': 'form-select', 'step': '0.01'}),
            'vysota_upakovki': forms.NumberInput(attrs={'class': 'form-select', 'step': '0.01'}),
            'ves_bez_upakovki': forms.NumberInput(attrs={'class': 'form-select', 'step': '0.01'}),
            'ves_s_upakovkoy': forms.NumberInput(attrs={'class': 'form-select', 'step': '0.01'}),
            'nomer_standarta': forms.TextInput(attrs={'class': 'form-select'}),
            'vremya_izgotovleniya_dn': forms.NumberInput(attrs={'class': 'form-select', 'min': '0'}),
            'sebestoimost': forms.NumberInput(attrs={'class': 'form-select', 'step': '0.01'}),
            'kol_vo_personala': forms.NumberInput(attrs={'class': 'form-select', 'min': '0'}),
        }


class SotrudnikForm(forms.ModelForm):
    class Meta:
        model = Sotrudnik
        fields = [
            'kod_dolzhnosti', 'kod_otdela', 'fio', 'data_rozhdeniya',
            'seriya_pasporta', 'nomer_pasporta', 'bankovskiy_schet',
            'semeynoe_polozhenie', 'sostoyanie_zdorovya',
            'telefon', 'email', 'data_priema', 'status'
        ]
        widgets = {f: forms.TextInput(attrs={'class': 'form-select'}) for f in fields}
        widgets['kod_dolzhnosti'] = forms.Select(attrs={'class': 'form-select'})
        widgets['kod_otdela'] = forms.Select(attrs={'class': 'form-select'})
        widgets['data_rozhdeniya'] = forms.DateInput(attrs={'class': 'form-select', 'type': 'date'})
        widgets['data_priema'] = forms.DateInput(attrs={'class': 'form-select', 'type': 'date'})
        widgets['sostoyanie_zdorovya'] = forms.Textarea(attrs={'class': 'form-select', 'rows': 2})


class MaterialForm(forms.ModelForm):
    class Meta:
        model = Material
        fields = [
            'kod_tipa_materiala', 'kod_postavshika', 'kod_edinicy',
            'naimenovanie', 'kolichestvo_v_upakovke', 'opisanie',
            'cena', 'tekushiy_ostatok', 'minimalniy_ostatok'
        ]
        widgets = {f: forms.NumberInput(attrs={'class': 'form-select', 'step': '0.01'})
                   for f in ['kolichestvo_v_upakovke', 'cena', 'tekushiy_ostatok', 'minimalniy_ostatok']}
        widgets['kod_tipa_materiala'] = forms.Select(attrs={'class': 'form-select'})
        widgets['kod_postavshika'] = forms.Select(attrs={'class': 'form-select'})
        widgets['kod_edinicy'] = forms.Select(attrs={'class': 'form-select'})
        widgets['naimenovanie'] = forms.TextInput(attrs={'class': 'form-select'})
        widgets['opisanie'] = forms.Textarea(attrs={'class': 'form-select', 'rows': 2})


class ZayavkaForm(forms.ModelForm):
    class Meta:
        model = Zayavka
        fields = ['kod_partnera', 'kod_sotrudnika', 'kod_statusa',
                  'srok_predoplaty', 'sposob_dostavki', 'kommentariy']
        widgets = {
            'kod_partnera': forms.Select(attrs={'class': 'form-select'}),
            'kod_sotrudnika': forms.Select(attrs={'class': 'form-select'}),
            'kod_statusa': forms.Select(attrs={'class': 'form-select'}),
            'srok_predoplaty': forms.DateInput(attrs={'class': 'form-select', 'type': 'date'}),
            'sposob_dostavki': forms.TextInput(attrs={'class': 'form-select'}),
            'kommentariy': forms.Textarea(attrs={'class': 'form-select', 'rows': 2}),
        }

class UserRoleForm(forms.ModelForm):
    role = forms.ModelChoiceField(
        queryset=Group.objects.all(),
        required=True,
        label='Роль',
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'is_active']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-select'}),
            'first_name': forms.TextInput(attrs={'class': 'form-select'}),
            'last_name': forms.TextInput(attrs={'class': 'form-select'}),
            'email': forms.EmailInput(attrs={'class': 'form-select'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            # Показываем текущую группу пользователя
            group = self.instance.groups.first()
            if group:
                self.fields['role'].initial = group

class MaterialCalcForm(forms.Form):
    tip_produkcii = forms.ModelChoiceField(
        queryset=TipProdukcii.objects.all(),
        label='Тип продукции',
        empty_label='— выберите тип —',
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    material = forms.ModelChoiceField(
        queryset=Material.objects.all(),
        label='Материал',
        empty_label='— выберите материал —',
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    quantity = forms.DecimalField(
        label='Количество продукции',
        min_value=0.01,
        max_digits=12,
        decimal_places=2,
        widget=forms.NumberInput(attrs={'class': 'form-select', 'step': '0.01', 'min': '0.01'})
    )
    brak_percent = forms.DecimalField(
        label='Процент брака (%)',
        min_value=0,
        max_value=100,
        max_digits=5,
        decimal_places=2,
        required=False,
        initial=0,
        widget=forms.NumberInput(attrs={'class': 'form-select', 'step': '0.1', 'min': '0', 'max': '100'})
    )