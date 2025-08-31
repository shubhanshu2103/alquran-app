from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from django.db.models import Q
from alquran.models import Verse
from .serializers import VerseSearchSerializer


@api_view(['GET'])
@permission_classes([AllowAny])
def search_verses(request):
    """
    Search verses based on various fields:
    - translation_indonesian
    - tafsir
    - tauhid_akidah
    - fiqh_muamalah
    - tarikh
    - quraish_shihab
    - kemenag_ibn_katsir_nu_online

    Query parameter: q (search query)
    """
    query = request.GET.get('q', '').strip()

    if not query:
        return Response({
            'error': 'Query parameter "q" is required',
            'results': [],
            'count': 0
        }, status=status.HTTP_400_BAD_REQUEST)

    # Build search query using Q objects for multiple fields
    search_query = Q()

    # Search in verse content fields
    search_fields = [
        'translation_indonesian',
        'tafsir',
        'tauhid_akidah',
        'fiqh_muamalah',
        'tarikh',
        'quraish_shihab',
        'kemenag_ibn_katsir_nu_online'
    ]

    for field in search_fields:
        search_query |= Q(**{f'{field}__icontains': query})

    # Also search in surah names to allow finding verses by surah name
    search_query |= Q(surah__name_indonesian__icontains=query)
    search_query |= Q(surah__name_english__icontains=query)
    search_query |= Q(surah__name_arabic__icontains=query)

    # Execute search
    verses = Verse.objects.filter(search_query).select_related('surah').prefetch_related('themes').distinct()

    # Limit results to prevent overwhelming response
    limit = int(request.GET.get('limit', 7000))
    verses = verses[:limit]

    serializer = VerseSearchSerializer(verses, many=True)
    return Response({
        'query': query,
        'results': serializer.data,
        'count': len(serializer.data),
        'message': f'Found {len(serializer.data)} verses matching your search'
    }, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([AllowAny])
def search_surahs(request):
    """
    Search surahs for the existing functionality
    """
    from alquran.models import Surah
    from .serializers import SurahSerializer

    query = request.GET.get('q', '').strip()

    if not query:
        surahs = Surah.objects.all()[:20]  # Popular surahs
    else:
        surahs = Surah.objects.filter(
            Q(name_indonesian__icontains=query) |
            Q(name_english__icontains=query) |
            Q(name_arabic__icontains=query) |
            Q(description__icontains=query)
        ).distinct()

    serializer = SurahSerializer(surahs, many=True)

    return Response({
        'query': query,
        'results': serializer.data,
        'count': len(serializer.data)
    }, status=status.HTTP_200_OK)
