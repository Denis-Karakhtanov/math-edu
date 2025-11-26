import json
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User, Group
from django.contrib.auth.hashers import make_password
from .models import Student, Instructor

@receiver(post_save, sender=Student)
def create_user_for_student(sender, instance: Student, created, **kwargs):
    """
    После добавления нового студента в таблицу Student
    автоматически создаём учётку User.
    """
    if not created:
        return

    # если пользователь уже существует — пропускаем
    if User.objects.filter(username=instance.email).exists():
        return

    # используем поле password_hash как raw-пароль? 
    # лучше — положить туда уже Django-хэш или использовать фиксированную 
    # временную заглушку и отправить письмо со сменой пароля.
    raw_password = instance.password_hash  # или какое-то default
    
    user = User.objects.create(
        username=instance.email,
        email=instance.email,
        password=make_password(raw_password),
        first_name=instance.first_name,
        last_name=instance.last_name,
    )
    group = Group.objects.get(name="student")
    user.groups.add(group)

@receiver(post_save, sender=Instructor)
def create_user_for_instructor(sender, instance, created, **kwargs):
    if not created:
        return
    if User.objects.filter(username=instance.email).exists():
        return

    raw_password = instance.password_hash
    user = User.objects.create(
        username=instance.email,
        email=instance.email,
        password=make_password(raw_password),
        first_name=instance.first_name,
        last_name=instance.last_name,
    )
    group = Group.objects.get(name="instructor")
    user.groups.add(group)
