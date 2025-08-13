from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from unfold.admin import ModelAdmin, TabularInline
from unfold.contrib.filters.admin import RangeDateFilter
from unfold.decorators import display

from .models import Surah, Verse, Reciter, Bookmark


class VerseInline(TabularInline):
    """Inline admin for verses within a Surah."""
    model = Verse
    extra = 0
    fields = ['number', 'text_arabic', 'translation_english', 'audio_file']
    readonly_fields = ['created_at', 'updated_at']

    def get_queryset(self, request):
        return super().get_queryset(request).select_related('surah')


@admin.register(Surah)
class SurahAdmin(ModelAdmin):
    """Enhanced admin for Surah model with django-unfold."""

    list_display = [
        'number',
        'display_name_with_flag',
        'revelation_type_badge',
        'verse_count',
        'verses_progress',
        'created_at'
    ]
    list_filter = [
        'revelation_type',
        ('created_at', RangeDateFilter),
    ]
    search_fields = ['name_arabic', 'name_english', 'name_indonesian', 'description']
    ordering = ['number']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        (_('Basic Information'), {
            'fields': ('number', 'name_arabic', 'name_english', 'name_indonesian'),
            'classes': ('tab',),
        }),
        (_('Details'), {
            'fields': ('revelation_type', 'verse_count', 'description'),
            'classes': ('tab',),
        }),
        (_('Metadata'), {
            'fields': ('created_at', 'updated_at'),
            'classes': ('tab', 'collapse'),
        }),
    )

    inlines = [VerseInline]

    # Unfold specific settings
    list_filter_submit = True
    list_fullwidth = True

    @display(description=_('Name'), ordering='name_arabic')
    def display_name_with_flag(self, obj):
        """Display name with Islamic symbol."""
        return format_html(
            '☪ <strong>{}</strong><br><small>{}</small>',
            obj.name_arabic,
            obj.name_english
        )

    @display(description=_('Type'), ordering='revelation_type')
    def revelation_type_badge(self, obj):
        """Display revelation type with colored badge."""
        color = '#2D5A27' if obj.revelation_type == 'makki' else '#1B365D'
        return format_html(
            '<span style="background-color: {}; color: white; padding: 4px 8px; '
            'border-radius: 4px; font-size: 0.8em;">{}</span>',
            color,
            obj.get_revelation_type_display()
        )

    @display(description=_('Verses Progress'))
    def verses_progress(self, obj):
        """Show verse completion progress."""
        verse_count = obj.verses.count()
        total_verses = obj.verse_count
        percentage = (verse_count / total_verses * 100) if total_verses > 0 else 0

        return format_html(
            '<div style="width: 100px; background: #f0f0f0; border-radius: 10px; overflow: hidden;">'
            '<div style="width: {}%; background: #2D5A27; height: 20px; border-radius: 10px;"></div>'
            '</div><small>{}/{} verses</small>',
            percentage,
            verse_count,
            total_verses
        )

    def get_queryset(self, request):
        return super().get_queryset(request).prefetch_related('verses')


@admin.register(Verse)
class VerseAdmin(ModelAdmin):
    """Enhanced admin for Verse model with django-unfold."""

    list_display = [
        'display_reference',
        'display_arabic_preview',
        'display_translation_preview',
        'has_audio',
        'created_at'
    ]
    list_filter = [
        'surah',
        ('created_at', RangeDateFilter),
        'audio_file',
    ]
    search_fields = [
        'text_arabic',
        'translation_english',
        'translation_indonesian',
        'text_transliteration',
        'tafsir'
    ]
    ordering = ['surah__number', 'number']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        (_('Reference'), {
            'fields': ('surah', 'number'),
            'classes': ('tab',),
        }),
        (_('Arabic Text'), {
            'fields': ('text_arabic', 'text_transliteration'),
            'classes': ('tab',),
        }),
        (_('Translations'), {
            'fields': ('translation_english', 'translation_indonesian'),
            'classes': ('tab',),
        }),
        (_('Commentary & Media'), {
            'fields': ('tafsir', 'audio_file'),
            'classes': ('tab',),
        }),
        (_('Metadata'), {
            'fields': ('created_at', 'updated_at'),
            'classes': ('tab', 'collapse'),
        }),
    )

    # Unfold specific settings
    list_filter_submit = True
    list_fullwidth = True

    @display(description=_('Reference'), ordering='surah__number')
    def display_reference(self, obj):
        """Display verse reference with link to Surah."""
        surah_url = reverse('admin:alquran_surah_change', args=[obj.surah.pk])
        return format_html(
            '<a href="{}" style="color: #2D5A27; font-weight: bold;">{}</a>:{}',
            surah_url,
            obj.surah.number,
            obj.number
        )

    @display(description=_('Arabic Text'))
    def display_arabic_preview(self, obj):
        """Display truncated Arabic text."""
        text = obj.text_arabic
        if len(text) > 50:
            text = text[:50] + '...'
        return format_html(
            '<div style="font-family: \'Amiri\', serif; font-size: 1.1em; '
            'direction: rtl; text-align: right;">{}</div>',
            text
        )

    @display(description=_('Translation'))
    def display_translation_preview(self, obj):
        """Display truncated translation."""
        translation = obj.translation_english or obj.translation_indonesian or ''
        if len(translation) > 80:
            translation = translation[:80] + '...'
        return format_html('<div style="font-style: italic;">{}</div>', translation)

    @display(description=_('Audio'), boolean=True)
    def has_audio(self, obj):
        """Show if verse has audio file."""
        return bool(obj.audio_file)

    def get_queryset(self, request):
        return super().get_queryset(request).select_related('surah')


@admin.register(Reciter)
class ReciterAdmin(ModelAdmin):
    """Enhanced admin for Reciter model with django-unfold."""

    list_display = [
        'display_name_with_photo',
        'country',
        'recitations_count',
        'is_active_badge',
        'created_at'
    ]
    list_filter = [
        'is_active',
        'country',
        ('created_at', RangeDateFilter),
    ]
    search_fields = ['name', 'name_arabic', 'country', 'biography']
    ordering = ['name']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        (_('Basic Information'), {
            'fields': ('name', 'name_arabic', 'country'),
            'classes': ('tab',),
        }),
        (_('Details'), {
            'fields': ('biography', 'photo'),
            'classes': ('tab',),
        }),
        (_('Status'), {
            'fields': ('is_active',),
            'classes': ('tab',),
        }),
        (_('Metadata'), {
            'fields': ('created_at', 'updated_at'),
            'classes': ('tab', 'collapse'),
        }),
    )

    # Unfold specific settings
    list_filter_submit = True
    list_fullwidth = True

    actions = ['activate_reciters', 'deactivate_reciters']

    @display(description=_('Reciter'), ordering='name')
    def display_name_with_photo(self, obj):
        """Display reciter name with photo thumbnail."""
        photo_html = ''
        if obj.photo:
            photo_html = format_html(
                '<img src="{}" style="width: 40px; height: 40px; '
                'border-radius: 50%; object-fit: cover; margin-right: 10px;">',
                obj.photo.url
            )

        arabic_name = f'<br><small>{obj.name_arabic}</small>' if obj.name_arabic else ''

        return format_html(
            '<div style="display: flex; align-items: center;">'
            '{}<div><strong>{}</strong>{}</div></div>',
            photo_html,
            obj.name,
            arabic_name
        )

    @display(description=_('Recitations'))
    def recitations_count(self, obj):
        """Show number of recitations by this reciter."""
        # This would need the Recitation model which we haven't created yet
        return format_html(
            '<span style="background: #f0f0f0; padding: 2px 6px; '
            'border-radius: 10px; font-size: 0.9em;">0 recitations</span>'
        )

    @display(description=_('Status'), boolean=True)
    def is_active_badge(self, obj):
        """Display active status as badge."""
        return obj.is_active

    def activate_reciters(self, request, queryset):
        """Activate selected reciters."""
        count = queryset.update(is_active=True)
        self.message_user(
            request,
            f"{count} reciters were successfully activated.",
        )
    activate_reciters.short_description = _("Activate selected reciters")

    def deactivate_reciters(self, request, queryset):
        """Deactivate selected reciters."""
        count = queryset.update(is_active=False)
        self.message_user(
            request,
            f"{count} reciters were successfully deactivated.",
        )
    deactivate_reciters.short_description = _("Deactivate selected reciters")


@admin.register(Bookmark)
class BookmarkAdmin(ModelAdmin):
    """Enhanced admin for Bookmark model with django-unfold."""

    list_display = [
        'display_user_verse',
        'display_tags',
        'is_favorite_badge',
        'created_at'
    ]
    list_filter = [
        'user',
        'verse__surah',
        'is_favorite',
        ('created_at', RangeDateFilter),
    ]
    search_fields = [
        'user__username',
        'user__email',
        'verse__text_arabic',
        'verse__translation_english',
        'notes',
        'tags'
    ]
    ordering = ['-created_at']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        (_('Bookmark Details'), {
            'fields': ('user', 'verse'),
            'classes': ('tab',),
        }),
        (_('Personal Notes'), {
            'fields': ('notes', 'tags', 'is_favorite'),
            'classes': ('tab',),
        }),
        (_('Metadata'), {
            'fields': ('created_at', 'updated_at'),
            'classes': ('tab', 'collapse'),
        }),
    )

    # Unfold specific settings
    list_filter_submit = True
    list_fullwidth = True

    @display(description=_('User & Verse'), ordering='user__username')
    def display_user_verse(self, obj):
        """Display user and verse reference."""
        user_url = reverse('admin:users_user_change', args=[obj.user.pk])
        return format_html(
            '<div><a href="{}" style="color: #2D5A27; font-weight: bold;">{}</a></div>'
            '<div style="font-size: 0.9em; color: #666;">📖 {}</div>',
            user_url,
            obj.user.username,
            obj.verse
        )

    @display(description=_('Tags'))
    def display_tags(self, obj):
        """Display tags as badges."""
        if not obj.tags:
            return '-'

        tags = [tag.strip() for tag in obj.tags.split(',') if tag.strip()]
        tag_html = []

        for tag in tags[:3]:  # Show only first 3 tags
            tag_html.append(
                format_html(
                    '<span style="background: #2D5A27; color: white; '
                    'padding: 2px 6px; border-radius: 10px; font-size: 0.8em; '
                    'margin-right: 4px;">{}</span>',
                    tag
                )
            )

        if len(tags) > 3:
            tag_html.append(f'<small>+{len(tags)-3} more</small>')

        return mark_safe(''.join(tag_html))

    @display(description=_('Favorite'), boolean=True)
    def is_favorite_badge(self, obj):
        """Display favorite status."""
        return obj.is_favorite

    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user', 'verse', 'verse__surah')
