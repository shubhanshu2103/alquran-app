from django.core.management.base import BaseCommand
from django.db import transaction
from alquran.models import Surah, Verse, Bookmark


class Command(BaseCommand):
    """Management command to populate sample Al-Quran data with ASCII-safe Arabic text."""

    help = 'Populate the database with sample Al-Quran data using ASCII-safe encoding for Arabic text'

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
            self.style.SUCCESS('🕌 Starting Al-Quran sample data population (ASCII-safe)...')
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
        """Create all 114 Surahs of the Quran with ASCII-safe Arabic names."""

        self.stdout.write('📖 Creating all Surahs of the Quran...')

        all_surahs = [
            {'number': 1, 'name_arabic': 'Al-Faatihah', 'name_english': 'Al-Fatiha', 'name_indonesian': 'Pembukaan', 'revelation_type': 'makki', 'verse_count': 7, 'description': 'The Opening chapter of the Quran, recited in every prayer.'},
            {'number': 2, 'name_arabic': 'Al-Baqarah', 'name_english': 'Al-Baqarah', 'name_indonesian': 'Sapi Betina', 'revelation_type': 'madani', 'verse_count': 286, 'description': 'The longest chapter in the Quran, containing many important teachings.'},
            {'number': 3, 'name_arabic': 'Aal-e-Imran', 'name_english': 'Al-Imran', 'name_indonesian': 'Keluarga Imran', 'revelation_type': 'madani', 'verse_count': 200, 'description': 'Named after the family of Imran, including Mary and Jesus.'},
            {'number': 4, 'name_arabic': 'An-Nisaa', 'name_english': 'An-Nisa', 'name_indonesian': 'Wanita', 'revelation_type': 'madani', 'verse_count': 176, 'description': 'Chapter dealing with women, family law, and social issues.'},
            {'number': 5, 'name_arabic': 'Al-Maaidah', 'name_english': 'Al-Maidah', 'name_indonesian': 'Hidangan', 'revelation_type': 'madani', 'verse_count': 120, 'description': 'The Table Spread, dealing with lawful and unlawful things.'},
            {'number': 6, 'name_arabic': 'Al-An\'aam', 'name_english': 'Al-Anam', 'name_indonesian': 'Binatang Ternak', 'revelation_type': 'makki', 'verse_count': 165, 'description': 'The Cattle, emphasizing monotheism and condemning idolatry.'},
            {'number': 7, 'name_arabic': 'Al-A\'raaf', 'name_english': 'Al-Araf', 'name_indonesian': 'Tempat Tertinggi', 'revelation_type': 'makki', 'verse_count': 206, 'description': 'The Heights, narrating stories of previous prophets.'},
            {'number': 8, 'name_arabic': 'Al-Anfaal', 'name_english': 'Al-Anfal', 'name_indonesian': 'Rampasan Perang', 'revelation_type': 'madani', 'verse_count': 75, 'description': 'The Spoils of War, discussing the Battle of Badr.'},
            {'number': 9, 'name_arabic': 'At-Tawbah', 'name_english': 'At-Tawbah', 'name_indonesian': 'Pengampunan', 'revelation_type': 'madani', 'verse_count': 129, 'description': 'Repentance, the only chapter without Bismillah.'},
            {'number': 10, 'name_arabic': 'Yunus', 'name_english': 'Yunus', 'name_indonesian': 'Nabi Yunus', 'revelation_type': 'makki', 'verse_count': 109, 'description': 'Named after Prophet Jonah (Yunus).'},
            {'number': 11, 'name_arabic': 'Hud', 'name_english': 'Hud', 'name_indonesian': 'Nabi Hud', 'revelation_type': 'makki', 'verse_count': 123, 'description': 'Named after Prophet Hud.'},
            {'number': 12, 'name_arabic': 'Yusuf', 'name_english': 'Yusuf', 'name_indonesian': 'Nabi Yusuf', 'revelation_type': 'makki', 'verse_count': 111, 'description': 'The story of Prophet Joseph (Yusuf).'},
            {'number': 13, 'name_arabic': 'Ar-Ra\'d', 'name_english': 'Ar-Rad', 'name_indonesian': 'Guruh', 'revelation_type': 'madani', 'verse_count': 43, 'description': 'The Thunder, describing the power of Allah.'},
            {'number': 14, 'name_arabic': 'Ibrahim', 'name_english': 'Ibrahim', 'name_indonesian': 'Nabi Ibrahim', 'revelation_type': 'makki', 'verse_count': 52, 'description': 'Named after Prophet Abraham (Ibrahim).'},
            {'number': 15, 'name_arabic': 'Al-Hijr', 'name_english': 'Al-Hijr', 'name_indonesian': 'Hijr', 'revelation_type': 'makki', 'verse_count': 99, 'description': 'The Rocky Tract, named after the ancient city of Hijr.'},
            {'number': 16, 'name_arabic': 'An-Nahl', 'name_english': 'An-Nahl', 'name_indonesian': 'Lebah', 'revelation_type': 'makki', 'verse_count': 128, 'description': 'The Bee, highlighting the bounties of Allah.'},
            {'number': 17, 'name_arabic': 'Al-Israa', 'name_english': 'Al-Isra', 'name_indonesian': 'Isra Miraj', 'revelation_type': 'makki', 'verse_count': 111, 'description': 'The Night Journey of Prophet Muhammad.'},
            {'number': 18, 'name_arabic': 'Al-Kahf', 'name_english': 'Al-Kahf', 'name_indonesian': 'Gua', 'revelation_type': 'makki', 'verse_count': 110, 'description': 'The Cave, containing the story of the People of the Cave.'},
            {'number': 19, 'name_arabic': 'Maryam', 'name_english': 'Maryam', 'name_indonesian': 'Maryam', 'revelation_type': 'makki', 'verse_count': 98, 'description': 'Named after Mary, the mother of Jesus.'},
            {'number': 20, 'name_arabic': 'Ta-Ha', 'name_english': 'Ta-Ha', 'name_indonesian': 'Taha', 'revelation_type': 'makki', 'verse_count': 135, 'description': 'Named after the Arabic letters Ta-Ha.'},
            {'number': 21, 'name_arabic': 'Al-Anbiyaa', 'name_english': 'Al-Anbiya', 'name_indonesian': 'Para Nabi', 'revelation_type': 'makki', 'verse_count': 112, 'description': 'The Prophets, mentioning many messengers of Allah.'},
            {'number': 22, 'name_arabic': 'Al-Hajj', 'name_english': 'Al-Hajj', 'name_indonesian': 'Haji', 'revelation_type': 'madani', 'verse_count': 78, 'description': 'The Pilgrimage, detailing the rites of Hajj.'},
            {'number': 23, 'name_arabic': 'Al-Mu\'minun', 'name_english': 'Al-Muminun', 'name_indonesian': 'Orang-orang Mukmin', 'revelation_type': 'makki', 'verse_count': 118, 'description': 'The Believers, describing the characteristics of true believers.'},
            {'number': 24, 'name_arabic': 'An-Nur', 'name_english': 'An-Nur', 'name_indonesian': 'Cahaya', 'revelation_type': 'madani', 'verse_count': 64, 'description': 'The Light, containing important social and moral teachings.'},
            {'number': 25, 'name_arabic': 'Al-Furqan', 'name_english': 'Al-Furqan', 'name_indonesian': 'Pembeda', 'revelation_type': 'makki', 'verse_count': 77, 'description': 'The Criterion, distinguishing between truth and falsehood.'},
            {'number': 26, 'name_arabic': 'Ash-Shu\'araa', 'name_english': 'Ash-Shuara', 'name_indonesian': 'Para Penyair', 'revelation_type': 'makki', 'verse_count': 227, 'description': 'The Poets, narrating stories of previous prophets.'},
            {'number': 27, 'name_arabic': 'An-Naml', 'name_english': 'An-Naml', 'name_indonesian': 'Semut', 'revelation_type': 'makki', 'verse_count': 93, 'description': 'The Ant, featuring the story of Solomon and the Queen of Sheba.'},
            {'number': 28, 'name_arabic': 'Al-Qasas', 'name_english': 'Al-Qasas', 'name_indonesian': 'Cerita-cerita', 'revelation_type': 'makki', 'verse_count': 88, 'description': 'The Stories, particularly the story of Moses.'},
            {'number': 29, 'name_arabic': 'Al-\'Ankabut', 'name_english': 'Al-Ankabut', 'name_indonesian': 'Laba-laba', 'revelation_type': 'makki', 'verse_count': 69, 'description': 'The Spider, emphasizing that false gods are like spider webs.'},
            {'number': 30, 'name_arabic': 'Ar-Rum', 'name_english': 'Ar-Rum', 'name_indonesian': 'Romawi', 'revelation_type': 'makki', 'verse_count': 60, 'description': 'The Romans, prophesying the victory of the Byzantine Empire.'},
            # Adding some key surahs, you can extend this list
            {'number': 36, 'name_arabic': 'Ya-Sin', 'name_english': 'Ya-Sin', 'name_indonesian': 'Yaasiin', 'revelation_type': 'makki', 'verse_count': 83, 'description': 'Often called the heart of the Quran.'},
            {'number': 55, 'name_arabic': 'Ar-Rahman', 'name_english': 'Ar-Rahman', 'name_indonesian': 'Yang Maha Pemurah', 'revelation_type': 'makki', 'verse_count': 78, 'description': 'The Beneficent, repeatedly asking "Which of your Lord\'s bounties will you deny?"'},
            {'number': 67, 'name_arabic': 'Al-Mulk', 'name_english': 'Al-Mulk', 'name_indonesian': 'Kerajaan', 'revelation_type': 'makki', 'verse_count': 30, 'description': 'The Sovereignty, praising Allah\'s dominion over all creation.'},
            {'number': 112, 'name_arabic': 'Al-Ikhlas', 'name_english': 'Al-Ikhlas', 'name_indonesian': 'Ikhlas', 'revelation_type': 'makki', 'verse_count': 4, 'description': 'The Sincerity, declaring the absolute unity of Allah.'},
            {'number': 113, 'name_arabic': 'Al-Falaq', 'name_english': 'Al-Falaq', 'name_indonesian': 'Subuh', 'revelation_type': 'makki', 'verse_count': 5, 'description': 'The Daybreak, seeking protection from evil.'},
            {'number': 114, 'name_arabic': 'An-Nas', 'name_english': 'An-Nas', 'name_indonesian': 'Manusia', 'revelation_type': 'makki', 'verse_count': 6, 'description': 'Mankind, seeking protection from the whisperings of Satan.'},
        ]

        created_count = 0
        for surah_data in all_surahs:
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
        """Create sample verses for the first Surah with ASCII-safe text."""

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
                'text_arabic': 'Bismillahi-r-rahmani-r-rahim',
                'text_transliteration': 'Bismillahi-r-rahmani-r-rahim',
                'translation_indonesian': 'Dengan menyebut nama Allah Yang Maha Pemurah lagi Maha Penyayang.',
                'tafsir': 'Pembukaan dengan menyebut nama Allah yang Maha Pemurah dan Penyayang.',
                'tauhid_akidah': 'Mengawali segala amal dengan nama Allah menunjukkan ketauhidan.',
                'fiqh_muamalah': 'Sunnah memulai setiap pekerjaan dengan basmalah.',
                'tarikh': 'Basmalah diturunkan sebagai pembuka setiap surah kecuali At-Taubah.',
            },
            {
                'number': 2,
                'text_arabic': 'Alhamdu lillahi rabbi-l-alamin',
                'text_transliteration': 'Alhamdu lillahi rabbi-l-alamin',
                'translation_indonesian': 'Segala puji bagi Allah, Tuhan semesta alam.',
                'tafsir': 'Pujian kepada Allah yang merupakan Tuhan semesta alam.',
                'tauhid_akidah': 'Allah adalah satu-satunya yang berhak dipuji dan disembah.',
                'fiqh_muamalah': 'Mengajarkan untuk selalu bersyukur dalam setiap keadaan.',
                'tarikh': 'Ayat ini menegaskan keesaan Allah sebagai Tuhan seluruh alam.',
            },
            {
                'number': 3,
                'text_arabic': 'Ar-rahmani-r-rahim',
                'text_transliteration': 'Ar-rahmani-r-rahim',
                'translation_indonesian': 'Maha Pemurah lagi Maha Penyayang.',
                'tafsir': 'Sifat Rahman dan Rahim menunjukkan kasih sayang Allah yang luas.',
                'tauhid_akidah': 'Dua sifat Allah yang menunjukkan kemahakasihan-Nya.',
                'fiqh_muamalah': 'Mengajarkan untuk berbelas kasih dalam bermuamalah.',
                'tarikh': 'Sifat-sifat ini disebutkan berulang dalam Al-Quran.',
            },
            {
                'number': 4,
                'text_arabic': 'Maliki yawmi-d-din',
                'text_transliteration': 'Maliki yawmi-d-din',
                'translation_indonesian': 'Yang menguasai hari pembalasan.',
                'tafsir': 'Allah adalah penguasa mutlak di hari pembalasan.',
                'tauhid_akidah': 'Keyakinan akan hari akhir dan pembalasan Allah.',
                'fiqh_muamalah': 'Mengajarkan tanggung jawab atas setiap perbuatan.',
                'tarikh': 'Konsep hari pembalasan adalah dasar kepercayaan Islam.',
            },
            {
                'number': 5,
                'text_arabic': 'Iyyaka na\'budu wa iyyaka nasta\'in',
                'text_transliteration': 'Iyyaka na\'budu wa iyyaka nasta\'in',
                'translation_indonesian': 'Hanya kepada Engkau kami menyembah dan hanya kepada Engkau kami meminta pertolongan.',
                'tafsir': 'Pengakuan untuk hanya menyembah dan meminta pertolongan kepada Allah.',
                'tauhid_akidah': 'Inti tauhid: hanya Allah yang disembah dan dimintai pertolongan.',
                'fiqh_muamalah': 'Dalam setiap urusan, hanya kepada Allah kita meminta pertolongan.',
                'tarikh': 'Ayat ini merupakan inti dari ajaran Islam tentang ketauhidan.',
            },
            {
                'number': 6,
                'text_arabic': 'Ihdina-s-sirata-l-mustaqim',
                'text_transliteration': 'Ihdina-s-sirata-l-mustaqim',
                'translation_indonesian': 'Tunjukilah kami jalan yang lurus.',
                'tafsir': 'Doa untuk mendapat petunjuk ke jalan yang benar.',
                'tauhid_akidah': 'Meminta hidayah hanya dari Allah untuk mengikuti jalan yang benar.',
                'fiqh_muamalah': 'Pentingnya selalu meminta petunjuk dalam setiap keputusan.',
                'tarikh': 'Jalan lurus adalah jalan para nabi dan orang-orang saleh.',
            },
            {
                'number': 7,
                'text_arabic': 'Sirata-lladhina an\'amta \'alayhim ghayri-l-maghdubi \'alayhim wa la-d-dallin',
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
