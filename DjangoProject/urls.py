from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from PV import views as pv_views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Вход
    path('accounts/login/',
         auth_views.LoginView.as_view(template_name='PV/login.html'),
         name='login'),

    # Выход (только POST)
    path('accounts/logout/',
         auth_views.LogoutView.as_view(next_page='login'),
         name='logout'),

    # Страница подтверждения выхода — теперь CBV!
    path('accounts/logout-confirm/',
         pv_views.LogoutConfirmView.as_view(),
         name='logout_confirm'),

    # Все маршруты приложения PV
    path('', include('PV.urls')),
]