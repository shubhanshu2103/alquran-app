from django.shortcuts import render
from .models import Surah, Verse, Bookmark, Theme


def dashboard_callback(request, context):
    """
    Custom dashboard callback to provide statistics for the admin dashboard.
    """
    # Get statistics from the database
    stats = {
        'surahs_count': Surah.objects.count(),
        'verses_count': Verse.objects.count(),
        'bookmarks_count': Bookmark.objects.count(),
        'themes_count': Theme.objects.count(),
    }

    # Add recent activity (last 10 verses added)
    recent_verses = Verse.objects.select_related('surah').order_by('-created_at')[:5]
    recent_activity = []

    for verse in recent_verses:
        recent_activity.append({
            'action': f'Added verse {verse.surah.name_english} {verse.surah.number}:{verse.number}',
            'time': verse.created_at,
        })

    # Add recent surahs
    recent_surahs = Surah.objects.order_by('-created_at')[:3]
    for surah in recent_surahs:
        recent_activity.append({
            'action': f'Added Surah {surah.number}. {surah.name_english}',
            'time': surah.created_at,
        })

    # Sort recent activity by time (most recent first)
    recent_activity.sort(key=lambda x: x['time'], reverse=True)
    recent_activity = recent_activity[:10]  # Keep only 10 most recent

    # Update context with our data
    context.update({
        'stats': stats,
        'recent_activity': recent_activity,
    })

    return context


# Create your views here.
