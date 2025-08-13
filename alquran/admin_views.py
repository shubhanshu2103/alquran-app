from django.contrib.admin import AdminSite
from django.shortcuts import render
from django.contrib.auth.decorators import staff_member_required
from django.utils.decorators import method_decorator
from django.views.generic import TemplateView
from alquran.models import Surah, Verse, Reciter, Bookmark


class AlQuranAdminSite(AdminSite):
    """Custom admin site for Al-Quran App with Islamic theming."""

    site_header = "Al-Quran App Administration"
    site_title = "Al-Quran Admin"
    index_title = "Welcome to Al-Quran App Administration"

    def index(self, request, extra_context=None):
        """Custom admin index with Islamic dashboard."""

        # Gather statistics
        stats = {
            'surahs_count': Surah.objects.count(),
            'verses_count': Verse.objects.count(),
            'reciters_count': Reciter.objects.count(),
            'active_reciters': Reciter.objects.filter(is_active=True).count(),
            'bookmarks_count': Bookmark.objects.count(),
        }

        # Recent activity (mock data for now)
        recent_activity = []

        if extra_context is None:
            extra_context = {}

        extra_context.update({
            'stats': stats,
            'recent_activity': recent_activity,
        })

        return super().index(request, extra_context)


@method_decorator(staff_member_required, name='dispatch')
class DashboardView(TemplateView):
    """Enhanced dashboard view with Al-Quran statistics."""
    template_name = 'admin/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # Gather comprehensive statistics
        context.update({
            'stats': {
                'surahs_count': Surah.objects.count(),
                'verses_count': Verse.objects.count(),
                'reciters_count': Reciter.objects.count(),
                'active_reciters': Reciter.objects.filter(is_active=True).count(),
                'bookmarks_count': Bookmark.objects.count(),
                'makki_surahs': Surah.objects.filter(revelation_type='makki').count(),
                'madani_surahs': Surah.objects.filter(revelation_type='madani').count(),
            },
            'recent_surahs': Surah.objects.order_by('-created_at')[:5],
            'recent_verses': Verse.objects.select_related('surah').order_by('-created_at')[:5],
            'featured_reciters': Reciter.objects.filter(is_active=True).order_by('-created_at')[:3],
        })

        return context
