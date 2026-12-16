from django.contrib import admin

from .models import WiadomoscDoDziekanatu


@admin.register(WiadomoscDoDziekanatu)
class WiadomoscAdmin(admin.ModelAdmin):
    list_display = ('temat', 'nadawca', 'powod', 'data_wyslania', 'wyslano')
    list_filter = ('powod', 'wyslano', 'data_wyslania')
    search_fields = ('temat', 'tresc', 'nadawca__username', 'nadawca__last_name', 'nadawca__nr_albumu')
    readonly_fields = ('nadawca', 'data_wyslania', 'wyslano')
    date_hierarchy = 'data_wyslania'
