from functools import wraps
from django.core.exceptions import PermissionDenied


def is_admin(user):
    return user.is_superuser or user.groups.filter(name='admin').exists()


def is_manager(user):
    return user.groups.filter(name='manager').exists()


def admin_required(view_func):
    """Разрешает доступ только администратору."""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not is_admin(request.user):
            raise PermissionDenied("Доступ запрещён: требуется роль администратора.")
        return view_func(request, *args, **kwargs)
    return wrapper