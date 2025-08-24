"""
Django management command to analyze admin performance
"""
from django.core.management.base import BaseCommand
from django.db import connection, reset_queries, models
from django.contrib.auth import get_user_model
from django.test.client import Client
from django.contrib.admin.sites import site
from alquran.models import Verse, Surah, Bookmark, Theme

User = get_user_model()


class Command(BaseCommand):
    help = 'Analyze Django admin performance'

    def add_arguments(self, parser):
        parser.add_argument(
            '--model',
            type=str,
            help='Specific model to analyze (verse, surah, bookmark, theme)',
        )

    def handle(self, *args, **options):
        self.stdout.write("=== ADMIN PERFORMANCE ANALYSIS ===\n")

        # Database stats
        self.stdout.write("📊 Database Statistics:")
        self.stdout.write(f"  Surahs: {Surah.objects.count()}")
        self.stdout.write(f"  Verses: {Verse.objects.count()}")
        self.stdout.write(f"  Themes: {Theme.objects.count()}")
        self.stdout.write(f"  Bookmarks: {Bookmark.objects.count()}")
        self.stdout.write(f"  Users: {User.objects.count()}\n")

        # Query analysis
        model_name = options.get('model')

        if not model_name or model_name == 'verse':
            self.analyze_verse_performance()

        if not model_name or model_name == 'surah':
            self.analyze_surah_performance()

        if not model_name or model_name == 'bookmark':
            self.analyze_bookmark_performance()

        if not model_name or model_name == 'theme':
            self.analyze_theme_performance()

    def analyze_verse_performance(self):
        self.stdout.write("🔍 Analyzing Verse Admin Performance:")

        # Basic queryset
        reset_queries()
        verses = list(Verse.objects.all()[:20])
        basic_queries = len(connection.queries)

        # Optimized queryset
        reset_queries()
        verses_optimized = list(
            Verse.objects
            .select_related('surah')
            .prefetch_related('themes')
            .annotate(themes_count=models.Count('themes'))[:20]
        )
        optimized_queries = len(connection.queries)

        self.stdout.write(f"  Basic queryset (20 items): {basic_queries} queries")
        self.stdout.write(f"  Optimized queryset (20 items): {optimized_queries} queries")
        self.stdout.write(f"  Improvement: {basic_queries - optimized_queries} fewer queries\n")

    def analyze_surah_performance(self):
        self.stdout.write("🔍 Analyzing Surah Admin Performance:")

        # Basic queryset with count
        reset_queries()
        surahs = list(Surah.objects.all()[:10])
        for surah in surahs:
            _ = surah.verses.count()
        basic_queries = len(connection.queries)

        # Optimized queryset
        reset_queries()
        surahs_optimized = list(
            Surah.objects
            .annotate(actual_verse_count=models.Count('verses'))[:10]
        )
        optimized_queries = len(connection.queries)

        self.stdout.write(f"  Basic queryset with counts (10 items): {basic_queries} queries")
        self.stdout.write(f"  Optimized queryset (10 items): {optimized_queries} queries")
        self.stdout.write(f"  Improvement: {basic_queries - optimized_queries} fewer queries\n")

    def analyze_bookmark_performance(self):
        self.stdout.write("🔍 Analyzing Bookmark Admin Performance:")

        # Basic queryset
        reset_queries()
        bookmarks = list(Bookmark.objects.all()[:20])
        basic_queries = len(connection.queries)

        # Optimized queryset
        reset_queries()
        bookmarks_optimized = list(
            Bookmark.objects
            .select_related('user', 'verse', 'verse__surah')[:20]
        )
        optimized_queries = len(connection.queries)

        self.stdout.write(f"  Basic queryset (20 items): {basic_queries} queries")
        self.stdout.write(f"  Optimized queryset (20 items): {optimized_queries} queries")
        self.stdout.write(f"  Improvement: {basic_queries - optimized_queries} fewer queries\n")

    def analyze_theme_performance(self):
        self.stdout.write("🔍 Analyzing Theme Admin Performance:")

        # Basic queryset with count
        reset_queries()
        themes = list(Theme.objects.all()[:20])
        for theme in themes:
            _ = theme.verses.count()
        basic_queries = len(connection.queries)

        # Optimized queryset
        reset_queries()
        themes_optimized = list(
            Theme.objects
            .annotate(verses_count_annotated=models.Count('verses'))[:20]
        )
        optimized_queries = len(connection.queries)

        self.stdout.write(f"  Basic queryset with counts (20 items): {basic_queries} queries")
        self.stdout.write(f"  Optimized queryset (20 items): {optimized_queries} queries")
        self.stdout.write(f"  Improvement: {basic_queries - optimized_queries} fewer queries\n")

        self.stdout.write("✅ Analysis complete! Apply the optimizations in admin.py for better performance.")
