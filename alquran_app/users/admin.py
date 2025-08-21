from django.contrib import admin
from django.contrib.auth import admin as auth_admin
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.utils.translation import gettext_lazy as _
from unfold.admin import ModelAdmin
from unfold.forms import AdminPasswordChangeForm

from alquran_app.users.forms import UserAdminChangeForm, UserAdminCreationForm

User = get_user_model()


@admin.register(User)
class UserAdmin(ModelAdmin, auth_admin.UserAdmin):
    form = UserAdminChangeForm
    add_form = UserAdminCreationForm
    change_password_form = AdminPasswordChangeForm

    fieldsets = (
        (None, {"fields": ("username", "password")}),
        (_("Personal info"), {"fields": ("name", "email")}),
        (
            _("Permissions"),
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                ),
                "classes": ["collapse"],
            },
        ),
        (_("Important dates"), {"fields": ("last_login", "date_joined")}),
    )

    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("username", "email", "name", "password1", "password2"),
            },
        ),
        (
            _("Permissions"),
            {
                "fields": ("is_staff", "is_active"),
                "classes": ["collapse"],
            },
        ),
    )
    list_display = ["username", "name", "email", "is_staff", "is_active", "date_joined"]
    list_filter = ["is_staff", "is_superuser", "is_active", "date_joined"]
    search_fields = ["username", "name", "email"]
    ordering = ["-date_joined"]

    # Unfold specific configurations
    list_filter_submit = True
    list_fullwidth = True

    # Actions
    actions = ["activate_users", "deactivate_users"]

    def activate_users(self, request, queryset):
        """Activate selected users."""
        count = queryset.update(is_active=True)
        self.message_user(
            request,
            f"{count} users were successfully activated.",
        )
    activate_users.short_description = "Activate selected users"

    def deactivate_users(self, request, queryset):
        """Deactivate selected users."""
        count = queryset.update(is_active=False)
        self.message_user(
            request,
            f"{count} users were successfully deactivated.",
        )
    deactivate_users.short_description = "Deactivate selected users"


# Unregister and re-register Group with Unfold
admin.site.unregister(Group)


@admin.register(Group)
class GroupAdmin(ModelAdmin):
    search_fields = ("name",)
    ordering = ("name",)
    filter_horizontal = ("permissions",)

    fieldsets = (
        (None, {"fields": ("name", "permissions")}),
    )

    list_display = ["name"]
    list_filter = []

    # Unfold specific configurations
    list_filter_submit = True
    list_fullwidth = True
