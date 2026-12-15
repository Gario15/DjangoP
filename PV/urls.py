from django.urls import path
from . import views

app_name = 'PV'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('calc/', views.material_calc, name='material_calc'),

    # Партнёры
    path('partners/', views.PartnerListView.as_view(), name='partner_list'),
    path('partners/add/', views.PartnerCreateView.as_view(), name='partner_add'),
    path('partners/<int:pk>/', views.PartnerDetailView.as_view(), name='partner_detail'),
    path('partners/<int:pk>/edit/', views.PartnerUpdateView.as_view(), name='partner_edit'),
    path('partners/<int:pk>/delete/', views.PartnerDeleteView.as_view(), name='partner_delete'),
    path('partners/export/', views.partner_export_csv, name='partner_export_csv'),

    # Продукция
    path('produkciya/', views.ProdukciyaListView.as_view(), name='produkciya_list'),
    path('produkciya/add/', views.ProdukciyaCreateView.as_view(), name='produkciya_add'),
    path('produkciya/<int:pk>/', views.ProdukciyaDetailView.as_view(), name='produkciya_detail'),
    path('produkciya/<int:pk>/edit/', views.ProdukciyaUpdateView.as_view(), name='produkciya_edit'),
    path('produkciya/<int:pk>/delete/', views.ProdukciyaDeleteView.as_view(), name='produkciya_delete'),

    # Склад
    path('sklad/', views.SkladListView.as_view(), name='sklad_list'),
    path('sklad/add/', views.SkladCreateView.as_view(), name='sklad_add'),
    path('sklad/<int:pk>/edit/', views.SkladUpdateView.as_view(), name='sklad_edit'),
    path('sklad/<int:pk>/delete/', views.SkladDeleteView.as_view(), name='sklad_delete'),
    path('sklad/history/', views.SkladHistoryView.as_view(), name='sklad_history'),
    path('sklad/history/export/', views.sklad_history_export_csv, name='sklad_history_export_csv'),

    # Производство
    path('proizvodstvo/', views.ProizvodstvoListView.as_view(), name='proizvodstvo_list'),

    # Сотрудники
    path('sotrudniki/', views.SotrudnikListView.as_view(), name='sotrudnik_list'),
    path('sotrudniki/add/', views.SotrudnikCreateView.as_view(), name='sotrudnik_add'),
    path('sotrudniki/<int:pk>/', views.SotrudnikDetailView.as_view(), name='sotrudnik_detail'),
    path('sotrudniki/<int:pk>/edit/', views.SotrudnikUpdateView.as_view(), name='sotrudnik_edit'),
    path('sotrudniki/<int:pk>/delete/', views.SotrudnikDeleteView.as_view(), name='sotrudnik_delete'),

    # Заявки
    path('zayavki/', views.ZayavkaListView.as_view(), name='zayavka_list'),
    path('zayavki/add/', views.ZayavkaCreateView.as_view(), name='zayavka_add'),
    path('zayavki/<int:pk>/', views.ZayavkaDetailView.as_view(), name='zayavka_detail'),
    path('zayavki/<int:pk>/edit/', views.ZayavkaUpdateView.as_view(), name='zayavka_edit'),
    path('zayavki/<int:pk>/delete/', views.ZayavkaDeleteView.as_view(), name='zayavka_delete'),

    # Пользователи (админ)
    path('users/', views.UserListView.as_view(), name='user_list'),
    path('users/<int:pk>/role/', views.UserRoleEditView.as_view(), name='user_role_edit'),
]