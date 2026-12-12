from django.contrib import admin
from django.utils.translation import gettext_lazy as _

from .models import CustomUser


# Register your models here.
@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "avatar",
        "username",
        "email",
        "phone_number",
        "full_name",
        "gender",
        "birth_date",
        "date_joined",
        "date_update",
    )

    list_filter = (
        "gender",
        "birth_date",
        "date_joined",
        "date_update",
    )

    search_fields = (
        "username",
        "email",
        "phone_number",
        "full_name",
    )

    search_help_text = _(
        "search by 'user name' & 'email' & 'phone_number' & 'full_name' and ..."
    )

    list_select_related = True
    save_as = True
    save_on_top = True
    actions_on_bottom = True
