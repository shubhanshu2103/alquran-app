#!/usr/bin/env python
"""
Performance analysis script for Django admin
"""
import os
import django
from django.conf import settings

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.local')
django.setup()

from django.db import connection, reset_queries
from alquran.models import Verse, Surah, Bookmark, Theme
from django.contrib.auth import get_user_model

User = get_user_model()

def analyze_queries():
    print("=== DATABASE STATISTICS ===")
    print(f"Surahs: {Surah.objects.count()}")
    print(f"Verses: {Verse.objects.count()}")
    print(f"Themes: {Theme.objects.count()}")
    print(f"Bookmarks: {Bookmark.objects.count()}")
    print(f"Users: {User.objects.count()}")

    print("\n=== QUERY ANALYSIS ===")

    # Test 1: VerseAdmin queryset
    reset_queries()
    verses = list(Verse.objects.all()[:20])
    print(f"Basic Verse queryset (20 items): {len(connection.queries)} queries")

    # Test 2: VerseAdmin with select_related/prefetch_related
    reset_queries()
    verses_optimized = list(
        Verse.objects
        .select_related('surah')
        .prefetch_related('themes')[:20]
    )
    print(f"Optimized Verse queryset (20 items): {len(connection.queries)} queries")

    # Test 3: SurahAdmin with verses count
    reset_queries()
    surahs = list(Surah.objects.all()[:10])
    for surah in surahs:
        _ = surah.verses.count()  # This triggers additional queries
    print(f"Surah with verses count (10 items): {len(connection.queries)} queries")

    # Test 4: SurahAdmin optimized
    reset_queries()
    surahs_optimized = list(
        Surah.objects
        .prefetch_related('verses')[:10]
    )
    for surah in surahs_optimized:
        _ = surah.verses.count()
    print(f"Optimized Surah with verses count (10 items): {len(connection.queries)} queries")

    # Test 5: BookmarkAdmin
    reset_queries()
    bookmarks = list(Bookmark.objects.all()[:20])
    print(f"Basic Bookmark queryset (20 items): {len(connection.queries)} queries")

    # Test 6: BookmarkAdmin optimized
    reset_queries()
    bookmarks_optimized = list(
        Bookmark.objects
        .select_related('user', 'verse', 'verse__surah')[:20]
    )
    print(f"Optimized Bookmark queryset (20 items): {len(connection.queries)} queries")

if __name__ == "__main__":
    analyze_queries()
