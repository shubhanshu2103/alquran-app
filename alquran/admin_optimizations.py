"""
Additional Admin Performance Optimizations for Al-Quran App
==========================================================

Add these custom admin mixins and configurations for better performance.
"""

from django.contrib import admin
from django.db import models
from django.core.paginator import Paginator
from django.core.cache import cache
from django.utils.functional import cached_property


class CachedCountPaginator(Paginator):
    """
    Custom paginator that caches the count query for better performance.
    """

    @cached_property
    def count(self):
        cache_key = f"admin_count_{self.object_list.model._meta.label}_{hash(str(self.object_list.query))}"
        count = cache.get(cache_key)

        if count is None:
            count = super().count
            cache.set(cache_key, count, 300)  # Cache for 5 minutes

        return count


class OptimizedModelAdminMixin:
    """
    Mixin to optimize admin performance with pagination and query optimization.
    """

    # Use custom paginator
    paginator = CachedCountPaginator

    # Show fewer items per page for better performance
    list_per_page = 50

    # Limit search results
    search_results_per_page = 25

    def get_queryset(self, request):
        """
        Override to add performance optimizations.
        """
        qs = super().get_queryset(request)

        # Add select_related for foreign keys in list_display
        if hasattr(self, 'list_select_related') and self.list_select_related:
            qs = qs.select_related(*self.list_select_related)

        # Add prefetch_related for many-to-many fields
        if hasattr(self, 'list_prefetch_related') and self.list_prefetch_related:
            qs = qs.prefetch_related(*self.list_prefetch_related)

        return qs

    def get_search_results(self, request, queryset, search_term):
        """
        Optimize search results.
        """
        queryset, use_distinct = super().get_search_results(request, queryset, search_term)

        # Limit search results for performance
        if search_term:
            queryset = queryset[:self.search_results_per_page]

        return queryset, use_distinct


# Performance monitoring decorator
def monitor_queries(func):
    """
    Decorator to monitor database queries in admin methods.
    """
    def wrapper(*args, **kwargs):
        from django.db import connection, reset_queries
        from django.conf import settings

        if settings.DEBUG:
            reset_queries()
            result = func(*args, **kwargs)
            print(f"{func.__name__}: {len(connection.queries)} queries")
            return result
        else:
            return func(*args, **kwargs)
    return wrapper


# Custom admin site configuration
class OptimizedAdminSite(admin.AdminSite):
    """
    Custom admin site with performance optimizations.
    """

    def each_context(self, request):
        """
        Optimize admin context.
        """
        context = super().each_context(request)

        # Cache available apps for better performance
        cache_key = f"admin_apps_{request.user.id}"
        available_apps = cache.get(cache_key)

        if available_apps is None:
            available_apps = context.get('available_apps', [])
            cache.set(cache_key, available_apps, 300)  # Cache for 5 minutes

        context['available_apps'] = available_apps
        return context


# Query optimization utilities
class QueryOptimizer:
    """
    Utility class for common query optimizations.
    """

    @staticmethod
    def optimize_verse_queryset(queryset):
        """
        Optimize verse queryset with proper joins and annotations.
        """
        return queryset.select_related('surah').prefetch_related('themes').annotate(
            themes_count=models.Count('themes')
        )

    @staticmethod
    def optimize_surah_queryset(queryset):
        """
        Optimize surah queryset with verse count annotation.
        """
        return queryset.annotate(
            actual_verse_count=models.Count('verses')
        )

    @staticmethod
    def optimize_bookmark_queryset(queryset):
        """
        Optimize bookmark queryset with user and verse data.
        """
        return queryset.select_related('user', 'verse', 'verse__surah')

    @staticmethod
    def optimize_theme_queryset(queryset):
        """
        Optimize theme queryset with verse count.
        """
        return queryset.annotate(
            verses_count_annotated=models.Count('verses')
        )


# Usage example:
"""
To use these optimizations, update your admin classes:

from .admin_optimizations import OptimizedModelAdminMixin, QueryOptimizer

class VerseAdmin(OptimizedModelAdminMixin, ModelAdmin):
    list_select_related = ['surah']
    list_prefetch_related = ['themes']

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return QueryOptimizer.optimize_verse_queryset(qs)
"""
