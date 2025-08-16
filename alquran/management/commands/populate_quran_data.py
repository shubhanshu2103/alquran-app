from django.core.management.base import BaseCommand
from django.db import transaction
from alquran.models import Surah, Verse, Bookmark


class Command(BaseCommand):
    """Management command to populate sample Al-Quran data."""

    help = 'Populate the database with sample Al-Quran data for testing the admin interface (Surahs, Verses, and Bookmarks)'

    def add_arguments(self, parser):
        parser.add_argument(
            '--surahs-only',
            action='store_true',
            help='Only create Surahs without verses',
        )
        parser.add_argument(
            '--bookmarks',
            action='store_true',
            help='Create sample bookmarks (requires existing users and verses)',
        )

    def handle(self, *args, **options):
        """Main command handler."""

        self.stdout.write(
            self.style.SUCCESS('🕌 Starting Al-Quran sample data population...')
        )

        with transaction.atomic():
            if options['surahs_only']:
                self.create_sample_surahs()
            elif options['bookmarks']:
                self.create_sample_bookmarks()
            else:
                self.create_sample_surahs()
                self.create_sample_verses()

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
                'translation_indonesian': 'Dengan menyebut nama Allah Yang Maha Pemurah lagi Maha Penyayang.',
                'tafsir': 'Pembukaan dengan menyebut nama Allah yang Maha Pemurah dan Penyayang.',
                'tauhid_akidah': 'Mengawali segala amal dengan nama Allah menunjukkan ketauhidan.',
                'fiqh_muamalah': 'Sunnah memulai setiap pekerjaan dengan basmalah.',
                'tarikh': 'Basmalah diturunkan sebagai pembuka setiap surah kecuali At-Taubah.',
            },
            {
                'number': 2,
                'text_arabic': 'الْحَمْدُ لِلَّهِ رَبِّ الْعَالَمِينَ',
                'text_transliteration': 'Alhamdu lillahi rabbi-l-alamin',
                'translation_indonesian': 'Segala puji bagi Allah, Tuhan semesta alam.',
                'tafsir': 'Pujian kepada Allah yang merupakan Tuhan semesta alam.',
                'tauhid_akidah': 'Allah adalah satu-satunya yang berhak dipuji dan disembah.',
                'fiqh_muamalah': 'Mengajarkan untuk selalu bersyukur dalam setiap keadaan.',
                'tarikh': 'Ayat ini menegaskan keesaan Allah sebagai Tuhan seluruh alam.',
            },
            {
                'number': 3,
                'text_arabic': 'الرَّحْمَٰنِ الرَّحِيمِ',
                'text_transliteration': 'Ar-rahmani-r-rahim',
                'translation_indonesian': 'Maha Pemurah lagi Maha Penyayang.',
                'tafsir': 'Sifat Rahman dan Rahim menunjukkan kasih sayang Allah yang luas.',
                'tauhid_akidah': 'Dua sifat Allah yang menunjukkan kemahakasihan-Nya.',
                'fiqh_muamalah': 'Mengajarkan untuk berbelas kasih dalam bermuamalah.',
                'tarikh': 'Sifat-sifat ini disebutkan berulang dalam Al-Quran.',
            },
            {
                'number': 4,
                'text_arabic': 'مَالِكِ يَوْمِ الدِّينِ',
                'text_transliteration': 'Maliki yawmi-d-din',
                'translation_indonesian': 'Yang menguasai hari pembalasan.',
                'tafsir': 'Allah adalah penguasa mutlak di hari pembalasan.',
                'tauhid_akidah': 'Keyakinan akan hari akhir dan pembalasan Allah.',
                'fiqh_muamalah': 'Mengajarkan tanggung jawab atas setiap perbuatan.',
                'tarikh': 'Konsep hari pembalasan adalah dasar kepercayaan Islam.',
            },
            {
                'number': 5,
                'text_arabic': 'إِيَّاكَ نَعْبُدُ وَإِيَّاكَ نَسْتَعِينُ',
                'text_transliteration': 'Iyyaka na\'budu wa iyyaka nasta\'in',
                'translation_indonesian': 'Hanya kepada Engkau kami menyembah dan hanya kepada Engkau kami meminta pertolongan.',
                'tafsir': 'Pengakuan untuk hanya menyembah dan meminta pertolongan kepada Allah.',
                'tauhid_akidah': 'Inti tauhid: hanya Allah yang disembah dan dimintai pertolongan.',
                'fiqh_muamalah': 'Dalam setiap urusan, hanya kepada Allah kita meminta pertolongan.',
                'tarikh': 'Ayat ini merupakan inti dari ajaran Islam tentang ketauhidan.',
            },
            {
                'number': 6,
                'text_arabic': 'اهْدِنَا الصِّرَاطَ الْمُسْتَقِيمَ',
                'text_transliteration': 'Ihdina-s-sirata-l-mustaqim',
                'translation_indonesian': 'Tunjukilah kami jalan yang lurus.',
                'tafsir': 'Doa untuk mendapat petunjuk ke jalan yang benar.',
                'tauhid_akidah': 'Meminta hidayah hanya dari Allah untuk mengikuti jalan yang benar.',
                'fiqh_muamalah': 'Pentingnya selalu meminta petunjuk dalam setiap keputusan.',
                'tarikh': 'Jalan lurus adalah jalan para nabi dan orang-orang saleh.',
            },
            {
                'number': 7,
                'text_arabic': 'صِرَاطَ الَّذِينَ أَنْعَمْتَ عَلَيْهِمْ غَيْرِ الْمَغْضُوبِ عَلَيْهِمْ وَلَا الضَّالِّينَ',
                'text_transliteration': 'Sirata-lladhina an\'amta \'alayhim ghayri-l-maghdubi \'alayhim wa la-d-dallin',
                'translation_indonesian': '(yaitu) jalan orang-orang yang telah Engkau anugerahkan nikmat kepada mereka; bukan (jalan) mereka yang dimurkai dan bukan (pula jalan) mereka yang sesat.',
                'tafsir': 'Penjelasan tentang jalan lurus: jalan orang-orang yang diberi nikmat Allah.',
                'tauhid_akidah': 'Membedakan antara jalan yang benar dan jalan yang sesat.',
                'fiqh_muamalah': 'Mengikuti teladan orang-orang saleh dalam bermuamalah.',
                'tarikh': 'Merujuk pada jalan para nabi, syuhada, dan orang-orang saleh.',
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

    def create_sample_bookmarks(self):
        """Create sample bookmarks for existing users and verses."""

        from alquran_app.users.models import User

        self.stdout.write('🔖 Creating sample bookmarks...')

        # Check if there are any users
        users = User.objects.all()[:3]  # Get up to 3 users
        if not users.exists():
            self.stdout.write(
                self.style.WARNING('No users found. Please create users first to add bookmarks.')
            )
            return

        # Check if there are any verses
        verses = Verse.objects.all()[:10]  # Get up to 10 verses
        if not verses.exists():
            self.stdout.write(
                self.style.WARNING('No verses found. Please create verses first to add bookmarks.')
            )
            return

        sample_bookmarks_data = [
            {
                'notes': 'Ayat pembuka yang sangat indah dan bermakna.',
                'tags': 'pembuka, basmalah, favorit',
                'is_favorite': True,
            },
            {
                'notes': 'Ayat tentang memuji Allah.',
                'tags': 'pujian, hamdallah',
                'is_favorite': False,
            },
            {
                'notes': 'Doa untuk mendapat petunjuk.',
                'tags': 'doa, petunjuk, hidayah',
                'is_favorite': True,
            },
            {
                'notes': 'Ayat tentang sifat-sifat Allah.',
                'tags': 'sifat-allah, rahman, rahim',
                'is_favorite': False,
            },
            {
                'notes': 'Ayat tentang hari pembalasan.',
                'tags': 'hari-akhir, pembalasan',
                'is_favorite': False,
            },
        ]

        created_count = 0
        for user in users:
            for i, verse in enumerate(verses[:5]):  # Create 5 bookmarks per user
                if i < len(sample_bookmarks_data):
                    bookmark_data = sample_bookmarks_data[i].copy()
                    bookmark_data['user'] = user
                    bookmark_data['verse'] = verse

                    bookmark, created = Bookmark.objects.get_or_create(
                        user=user,
                        verse=verse,
                        defaults=bookmark_data
                    )
                    if created:
                        created_count += 1
                        self.stdout.write(f'  ✓ Created bookmark for {user.username} - {verse}')
                    else:
                        self.stdout.write(f'  - Bookmark for {user.username} - {verse} already exists')

        self.stdout.write(
            self.style.SUCCESS(f'🔖 Created {created_count} new bookmarks')
        )
