from django.contrib.auth.decorators import user_passes_test
from django.http import HttpResponseForbidden
from functools import wraps

def student_required(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return HttpResponseForbidden("Требуется авторизация")
        if not request.user.is_student():
            return HttpResponseForbidden("Доступ только для студентов")
        return view_func(request, *args, **kwargs)
    return _wrapped_view

def instructor_required(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return HttpResponseForbidden("Требуется авторизация")
        if not (request.user.is_instructor() or request.user.is_admin()):
            return HttpResponseForbidden("Доступ только для преподавателей и администраторов")
        return view_func(request, *args, **kwargs)
    return _wrapped_view

def admin_required(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return HttpResponseForbidden("Требуется авторизация")
        if not request.user.is_admin():
            return HttpResponseForbidden("Доступ только для администраторов")
        return view_func(request, *args, **kwargs)
    return _wrapped_view

# Универсальный декоратор для проверки нескольких ролей
def role_required(allowed_roles):
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            if not request.user.is_authenticated:
                return HttpResponseForbidden("Требуется авторизация")
            if request.user.role not in allowed_roles:
                return HttpResponseForbidden("Недостаточно прав")
            return view_func(request, *args, **kwargs)
        return _wrapped_view
    return decorator

def test_taking_allowed(view_func):
    """Разрешает прохождение тестов студентам, преподавателям и администраторам"""
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return HttpResponseForbidden("Требуется авторизация")
        if not (request.user.is_student() or request.user.is_instructor() or request.user.is_admin()):
            return HttpResponseForbidden("Доступ запрещен")
        return view_func(request, *args, **kwargs)
    return _wrapped_view

def content_management_allowed(view_func):
    """Разрешает управление контентом преподавателям и администраторам"""
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return HttpResponseForbidden("Требуется авторизация")
        if not (request.user.is_instructor() or request.user.is_admin()):
            return HttpResponseForbidden("Доступ только для преподавателей и администраторов")
        return view_func(request, *args, **kwargs)
    return _wrapped_view

from django.contrib.auth.decorators import user_passes_test
from django.http import HttpResponseForbidden
from functools import wraps
from .models import Course, LearningTopic, Lesson

def learning_access_required(view_func):
    """Разрешает доступ к обучению студентам, преподавателям и администраторам"""
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return HttpResponseForbidden("Требуется авторизация")
        if not (request.user.is_student() or request.user.is_instructor() or request.user.is_admin()):
            return HttpResponseForbidden("Доступ к обучению запрещен")
        return view_func(request, *args, **kwargs)
    return _wrapped_view

def instructor_learning_access(view_func):
    """Доступ для преподавателей и администраторов к управлению обучением"""
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return HttpResponseForbidden("Требуется авторизация")
        if not (request.user.is_instructor() or request.user.is_admin()):
            return HttpResponseForbidden("Доступ только для преподавателей и администраторов")
        return view_func(request, *args, **kwargs)
    return _wrapped_view

def admin_learning_access(view_func):
    """Доступ только для администраторов к системным функциям обучения"""
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return HttpResponseForbidden("Требуется авторизация")
        if not request.user.is_admin():
            return HttpResponseForbidden("Доступ только для администраторов")
        return view_func(request, *args, **kwargs)
    return _wrapped_view
