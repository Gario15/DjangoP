from django.contrib.auth.signals import user_logged_in
from django.dispatch import receiver
from django.utils import timezone
from django.contrib.auth.models import User
from django.contrib.auth.signals import user_login_failed
from .models import AdminLoginLog


def _get_client_ip(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        return x_forwarded_for.split(',')[0].strip()
    return request.META.get('REMOTE_ADDR')


@receiver(user_logged_in)
def log_admin_login(sender, request, user, **kwargs):
    """
    Пишем в лог ТОЛЬКО если пользователь входит в админку:
      - user.is_superuser или user.is_staff;
      - либо путь запроса начинается с /admin/.
    """
    if not request:
        return

    path = request.path or ''
    is_admin_path = path.startswith('/admin/')
    is_admin_user = user.is_superuser or user.is_staff

    if not (is_admin_path or is_admin_user):
        return

    AdminLoginLog.objects.create(
        username=user.username,
        ip_address=_get_client_ip(request),
        user_agent=request.META.get('HTTP_USER_AGENT', '')[:500],
        login_time=timezone.now(),
        is_success=True,
    )

@receiver(user_login_failed)
def log_admin_login_failed(sender, credentials, request=None, **kwargs):
    if not request:
        return
    path = request.path or ''
    if not path.startswith('/admin/'):
        return
    AdminLoginLog.objects.create(
        username=credentials.get('username', '')[:150],
        ip_address=_get_client_ip(request),
        user_agent=request.META.get('HTTP_USER_AGENT', '')[:500],
        login_time=timezone.now(),
        is_success=False,
    )