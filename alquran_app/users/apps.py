from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class UsersConfig(AppConfig):
    name = "alquran_app.users"
    verbose_name = _("Users")

    def ready(self):
        try:
            import alquran_app.users.signals  # noqa F401
        except ImportError:
            pass
