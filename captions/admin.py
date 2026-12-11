from django.contrib import admin
from .models import Caption


@admin.register(Caption)
class CaptionAdmin(admin.ModelAdmin):

    list_display = (
        'prompt',
        'platform',
        'tone',
        'created_at'
    )

    list_filter = ('platform', 'tone')

    search_fields = ('prompt', 'generated_caption')