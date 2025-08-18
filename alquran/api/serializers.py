from rest_framework import serializers
from alquran.models import Verse, Surah, Theme


class ThemeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Theme
        fields = ['theme_name']


class SurahSerializer(serializers.ModelSerializer):
    class Meta:
        model = Surah
        fields = [
            'number',
            'name_arabic',
            'name_english',
            'name_indonesian',
            'revelation_type',
            'verse_count'
        ]


class VerseSearchSerializer(serializers.ModelSerializer):
    surah = SurahSerializer(read_only=True)
    themes = ThemeSerializer(many=True, read_only=True)
    surah_name = serializers.CharField(source='surah.name_indonesian', read_only=True)
    surah_number = serializers.IntegerField(source='surah.number', read_only=True)
    surah_revelation_type = serializers.CharField(source='surah.revelation_type', read_only=True)
    surah_verse_count = serializers.IntegerField(source='surah.verse_count', read_only=True)
    surah_name_latin = serializers.CharField(source='surah.name_english', read_only=True)
    verse_meaning = serializers.CharField(source='translation_indonesian', read_only=True)
    verse_themes = serializers.SerializerMethodField()

    class Meta:
        model = Verse
        fields = [
            'id',
            'number',
            'text_arabic',
            'text_transliteration',
            'translation_indonesian',
            'tafsir',
            'tauhid_akidah',
            'fiqh_muamalah',
            'tarikh',
            'quraish_shihab',
            'kemenag_ibn_katsir_nu_online',
            'surah',
            'themes',
            # Additional fields for response
            'surah_name',
            'surah_number',
            'surah_revelation_type',
            'surah_verse_count',
            'surah_name_latin',
            'verse_meaning',
            'verse_themes'
        ]

    def get_verse_themes(self, obj):
        return [theme.theme_name for theme in obj.themes.all()]
