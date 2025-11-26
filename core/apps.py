from django.apps import AppConfig

class CoreConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "core"
    path = '/home/formy/discrete-math-edu/core'  # явно указываем путь

    def ready(self):
        # при старте приложения импортируем модуль с сигналами
        import core.signals
