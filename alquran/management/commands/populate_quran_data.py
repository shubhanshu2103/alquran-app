from django.core.management.base import BaseCommand
from django.db import transaction
from alquran.models import Surah, Verse, Reciter


class Command(BaseCommand):
    """Management command to populate sample Al-Quran data."""

    help = 'Populate the database with sample Al-Quran data for testing the admin interface'

    def add_arguments(self, parser):
        parser.add_argument(
            '--surahs-only',
            action='store_true',
            help='Only create Surahs without verses',
        )
        parser.add_argument(
            '--reciters-only',
            action='store_true',
            help='Only create sample reciters',
        )

    def handle(self, *args, **options):
        """Main command handler."""

        self.stdout.write(
            self.style.SUCCESS('🕌 Starting Al-Quran sample data population...')
        )

        with transaction.atomic():
            if options['reciters_only']:
                self.create_sample_reciters()
            elif options['surahs_only']:
                self.create_sample_surahs()
            else:
                self.create_sample_surahs()
                self.create_sample_verses()
                self.create_sample_reciters()

        self.stdout.write(
            self.style.SUCCESS('✅ Sample data population completed successfully!')
        )

    def create_sample_surahs(self):
        """Create sample Surahs."""

        self.stdout.write('📖 Creating sample Surahs...')

        sample_surahs = [
            {
                'number': 1,
                'name_arabic': 'الفاتحة',
                'name_english': 'Al-Fatiha',
                'name_indonesian': 'Pembukaan',
                'revelation_type': 'makki',
                'verse_count': 7,
                'description': 'The Opening chapter of the Quran, recited in every prayer.'
            },
            {
                'number': 2,
                'name_arabic': 'البقرة',
                'name_english': 'Al-Baqarah',
                'name_indonesian': 'Sapi Betina',
                'revelation_type': 'madani',
                'verse_count': 286,
                'description': 'The longest chapter in the Quran, containing many important teachings.'
            },
            {
                'number': 3,
                'name_arabic': 'آل عمران',
                'name_english': 'Al-Imran',
                'name_indonesian': 'Keluarga Imran',
                'revelation_type': 'madani',
                'verse_count': 200,
                'description': 'Named after the family of Imran, including Mary and Jesus.'
            },
            {
                'number': 36,
                'name_arabic': 'يس',
                'name_english': 'Ya-Sin',
                'name_indonesian': 'Yaasiin',
                'revelation_type': 'makki',
                'verse_count': 83,
                'description': 'Often called the heart of the Quran.'
            },
            {
                'number': 112,
                'name_arabic': 'الإخلاص',
                'name_english': 'Al-Ikhlas',
                'name_indonesian': 'Ikhlas',
                'revelation_type': 'makki',
                'verse_count': 4,
                'description': 'The chapter about the pure monotheism of Islam.'
            },
            {
                'number': 113,
                'name_arabic': 'الفلق',
                'name_english': 'Al-Falaq',
                'name_indonesian': 'Subuh',
                'revelation_type': 'makki',
                'verse_count': 5,
                'description': 'A chapter seeking protection from evil.'
            },
            {
                'number': 114,
                'name_arabic': 'الناس',
                'name_english': 'An-Nas',
                'name_indonesian': 'Manusia',
                'revelation_type': 'makki',
                'verse_count': 6,
                'description': 'The final chapter, seeking protection in Allah.'
            }
        ]

        created_count = 0
        for surah_data in sample_surahs:
            surah, created = Surah.objects.get_or_create(
                number=surah_data['number'],
                defaults=surah_data
            )
            if created:
                created_count += 1
                self.stdout.write(f'  ✓ Created Surah {surah.number}: {surah.name_english}')
            else:
                self.stdout.write(f'  - Surah {surah.number} already exists')

        self.stdout.write(
            self.style.SUCCESS(f'📖 Created {created_count} new Surahs')
        )

    def create_sample_verses(self):
        """Create sample verses for the first Surah."""

        self.stdout.write('✨ Creating sample verses for Al-Fatiha...')

        # Get Al-Fatiha
        try:
            al_fatiha = Surah.objects.get(number=1)
        except Surah.DoesNotExist:
            self.stdout.write(
                self.style.ERROR('Al-Fatiha not found. Please create Surahs first.')
            )
            return

        sample_verses = [
            {
                'number': 1,
                'text_arabic': 'بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ',
                'text_transliteration': 'Bismillahi-r-rahmani-r-rahim',
                'translation_english': 'In the name of Allah, the Entirely Merciful, the Especially Merciful.',
                'translation_indonesian': 'Dengan menyebut nama Allah Yang Maha Pemurah lagi Maha Penyayang.',
            },
            {
                'number': 2,
                'text_arabic': 'الْحَمْدُ لِلَّهِ رَبِّ الْعَالَمِينَ',
                'text_transliteration': 'Alhamdu lillahi rabbi-l-alamin',
                'translation_english': '[All] praise is [due] to Allah, Lord of the worlds.',
                'translation_indonesian': 'Segala puji bagi Allah, Tuhan semesta alam.',
            },
            {
                'number': 3,
                'text_arabic': 'الرَّحْمَٰنِ الرَّحِيمِ',
                'text_transliteration': 'Ar-rahmani-r-rahim',
                'translation_english': 'The Entirely Merciful, the Especially Merciful.',
                'translation_indonesian': 'Maha Pemurah lagi Maha Penyayang.',
            },
            {
                'number': 4,
                'text_arabic': 'مَالِكِ يَوْمِ الدِّينِ',
                'text_transliteration': 'Maliki yawmi-d-din',
                'translation_english': 'Sovereign of the Day of Recompense.',
                'translation_indonesian': 'Yang menguasai hari pembalasan.',
            },
            {
                'number': 5,
                'text_arabic': 'إِيَّاكَ نَعْبُدُ وَإِيَّاكَ نَسْتَعِينُ',
                'text_transliteration': 'Iyyaka na\'budu wa iyyaka nasta\'in',
                'translation_english': 'It is You we worship and You we ask for help.',
                'translation_indonesian': 'Hanya kepada Engkau kami menyembah dan hanya kepada Engkau kami meminta pertolongan.',
            },
            {
                'number': 6,
                'text_arabic': 'اهْدِنَا الصِّرَاطَ الْمُسْتَقِيمَ',
                'text_transliteration': 'Ihdina-s-sirata-l-mustaqim',
                'translation_english': 'Guide us to the straight path.',
                'translation_indonesian': 'Tunjukilah kami jalan yang lurus.',
            },
            {
                'number': 7,
                'text_arabic': 'صِرَاطَ الَّذِينَ أَنْعَمْتَ عَلَيْهِمْ غَيْرِ الْمَغْضُوبِ عَلَيْهِمْ وَلَا الضَّالِّينَ',
                'text_transliteration': 'Sirata-lladhina an\'amta \'alayhim ghayri-l-maghdubi \'alayhim wa la-d-dallin',
                'translation_english': 'The path of those upon whom You have bestowed favor, not of those who have evoked [Your] anger or of those who are astray.',
                'translation_indonesian': '(yaitu) jalan orang-orang yang telah Engkau anugerahkan nikmat kepada mereka; bukan (jalan) mereka yang dimurkai dan bukan (pula jalan) mereka yang sesat.',
            }
        ]

        created_count = 0
        for verse_data in sample_verses:
            verse_data['surah'] = al_fatiha
            verse, created = Verse.objects.get_or_create(
                surah=al_fatiha,
                number=verse_data['number'],
                defaults=verse_data
            )
            if created:
                created_count += 1
                self.stdout.write(f'  ✓ Created verse {verse.surah.number}:{verse.number}')
            else:
                self.stdout.write(f'  - Verse {verse.surah.number}:{verse.number} already exists')

        self.stdout.write(
            self.style.SUCCESS(f'✨ Created {created_count} new verses')
        )

    def create_sample_reciters(self):
        """Create sample reciters."""

        self.stdout.write('🎙️ Creating sample reciters...')

        sample_reciters = [
            {
                'name': 'Sheikh Abdul Rahman Al-Sudais',
                'name_arabic': 'عبد الرحمن السديس',
                'country': 'Saudi Arabia',
                'biography': 'Imam of the Grand Mosque in Mecca, known for his beautiful recitation.',
                'is_active': True,
            },
            {
                'name': 'Sheikh Saad Al-Ghamdi',
                'name_arabic': 'سعد الغامدي',
                'country': 'Saudi Arabia',
                'biography': 'One of the most popular Quran reciters in the Islamic world.',
                'is_active': True,
            },
            {
                'name': 'Sheikh Mishary Rashid Al-Afasy',
                'name_arabic': 'مشاري راشد العفاسي',
                'country': 'Kuwait',
                'biography': 'Renowned Kuwaiti Quran reciter and imam.',
                'is_active': True,
            },
            {
                'name': 'Sheikh Maher Al-Muaiqly',
                'name_arabic': 'ماهر المعيقلي',
                'country': 'Saudi Arabia',
                'biography': 'Imam of the Prophet\'s Mosque in Medina.',
                'is_active': True,
            },
            {
                'name': 'Sheikh Yasser Al-Dosari',
                'name_arabic': 'ياسر الدوسري',
                'country': 'Saudi Arabia',
                'biography': 'Young and talented Quran reciter.',
                'is_active': True,
            }
        ]

        created_count = 0
        for reciter_data in sample_reciters:
            reciter, created = Reciter.objects.get_or_create(
                name=reciter_data['name'],
                defaults=reciter_data
            )
            if created:
                created_count += 1
                self.stdout.write(f'  ✓ Created reciter: {reciter.name}')
            else:
                self.stdout.write(f'  - Reciter {reciter.name} already exists')

        self.stdout.write(
            self.style.SUCCESS(f'🎙️ Created {created_count} new reciters')
        )
