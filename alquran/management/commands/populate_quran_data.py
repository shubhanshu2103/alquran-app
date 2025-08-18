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
        """Create all 114 Surahs of the Quran."""

        self.stdout.write('📖 Creating all Surahs of the Quran...')

        all_surahs = [
            {'number': 1, 'name_arabic': 'الفاتحة', 'name_english': 'Al-Fatiha', 'name_indonesian': 'Pembukaan', 'revelation_type': 'makki', 'verse_count': 7, 'description': 'The Opening chapter of the Quran, recited in every prayer.'},
            {'number': 2, 'name_arabic': 'البقرة', 'name_english': 'Al-Baqarah', 'name_indonesian': 'Sapi Betina', 'revelation_type': 'madani', 'verse_count': 286, 'description': 'The longest chapter in the Quran, containing many important teachings.'},
            {'number': 3, 'name_arabic': 'آل عمران', 'name_english': 'Al-Imran', 'name_indonesian': 'Keluarga Imran', 'revelation_type': 'madani', 'verse_count': 200, 'description': 'Named after the family of Imran, including Mary and Jesus.'},
            {'number': 4, 'name_arabic': 'النساء', 'name_english': 'An-Nisa', 'name_indonesian': 'Wanita', 'revelation_type': 'madani', 'verse_count': 176, 'description': 'Chapter dealing with women, family law, and social issues.'},
            {'number': 5, 'name_arabic': 'المائدة', 'name_english': 'Al-Maidah', 'name_indonesian': 'Hidangan', 'revelation_type': 'madani', 'verse_count': 120, 'description': 'The Table Spread, dealing with lawful and unlawful things.'},
            {'number': 6, 'name_arabic': 'الأنعام', 'name_english': 'Al-Anam', 'name_indonesian': 'Binatang Ternak', 'revelation_type': 'makki', 'verse_count': 165, 'description': 'The Cattle, emphasizing monotheism and condemning idolatry.'},
            {'number': 7, 'name_arabic': 'الأعراف', 'name_english': 'Al-Araf', 'name_indonesian': 'Tempat Tertinggi', 'revelation_type': 'makki', 'verse_count': 206, 'description': 'The Heights, narrating stories of previous prophets.'},
            {'number': 8, 'name_arabic': 'الأنفال', 'name_english': 'Al-Anfal', 'name_indonesian': 'Rampasan Perang', 'revelation_type': 'madani', 'verse_count': 75, 'description': 'The Spoils of War, discussing the Battle of Badr.'},
            {'number': 9, 'name_arabic': 'التوبة', 'name_english': 'At-Tawbah', 'name_indonesian': 'Pengampunan', 'revelation_type': 'madani', 'verse_count': 129, 'description': 'Repentance, the only chapter without Bismillah.'},
            {'number': 10, 'name_arabic': 'يونس', 'name_english': 'Yunus', 'name_indonesian': 'Nabi Yunus', 'revelation_type': 'makki', 'verse_count': 109, 'description': 'Named after Prophet Jonah (Yunus).'},
            {'number': 11, 'name_arabic': 'هود', 'name_english': 'Hud', 'name_indonesian': 'Nabi Hud', 'revelation_type': 'makki', 'verse_count': 123, 'description': 'Named after Prophet Hud.'},
            {'number': 12, 'name_arabic': 'يوسف', 'name_english': 'Yusuf', 'name_indonesian': 'Nabi Yusuf', 'revelation_type': 'makki', 'verse_count': 111, 'description': 'The story of Prophet Joseph (Yusuf).'},
            {'number': 13, 'name_arabic': 'الرعد', 'name_english': 'Ar-Rad', 'name_indonesian': 'Guruh', 'revelation_type': 'madani', 'verse_count': 43, 'description': 'The Thunder, describing the power of Allah.'},
            {'number': 14, 'name_arabic': 'إبراهيم', 'name_english': 'Ibrahim', 'name_indonesian': 'Nabi Ibrahim', 'revelation_type': 'makki', 'verse_count': 52, 'description': 'Named after Prophet Abraham (Ibrahim).'},
            {'number': 15, 'name_arabic': 'الحجر', 'name_english': 'Al-Hijr', 'name_indonesian': 'Hijr', 'revelation_type': 'makki', 'verse_count': 99, 'description': 'The Rocky Tract, named after the ancient city of Hijr.'},
            {'number': 16, 'name_arabic': 'النحل', 'name_english': 'An-Nahl', 'name_indonesian': 'Lebah', 'revelation_type': 'makki', 'verse_count': 128, 'description': 'The Bee, highlighting the bounties of Allah.'},
            {'number': 17, 'name_arabic': 'الإسراء', 'name_english': 'Al-Isra', 'name_indonesian': 'Isra Miraj', 'revelation_type': 'makki', 'verse_count': 111, 'description': 'The Night Journey of Prophet Muhammad.'},
            {'number': 18, 'name_arabic': 'الكهف', 'name_english': 'Al-Kahf', 'name_indonesian': 'Gua', 'revelation_type': 'makki', 'verse_count': 110, 'description': 'The Cave, containing the story of the People of the Cave.'},
            {'number': 19, 'name_arabic': 'مريم', 'name_english': 'Maryam', 'name_indonesian': 'Maryam', 'revelation_type': 'makki', 'verse_count': 98, 'description': 'Named after Mary, the mother of Jesus.'},
            {'number': 20, 'name_arabic': 'طه', 'name_english': 'Ta-Ha', 'name_indonesian': 'Taha', 'revelation_type': 'makki', 'verse_count': 135, 'description': 'Named after the Arabic letters Ta-Ha.'},
            {'number': 21, 'name_arabic': 'الأنبياء', 'name_english': 'Al-Anbiya', 'name_indonesian': 'Para Nabi', 'revelation_type': 'makki', 'verse_count': 112, 'description': 'The Prophets, mentioning many messengers of Allah.'},
            {'number': 22, 'name_arabic': 'الحج', 'name_english': 'Al-Hajj', 'name_indonesian': 'Haji', 'revelation_type': 'madani', 'verse_count': 78, 'description': 'The Pilgrimage, detailing the rites of Hajj.'},
            {'number': 23, 'name_arabic': 'المؤمنون', 'name_english': 'Al-Muminun', 'name_indonesian': 'Orang-orang Mukmin', 'revelation_type': 'makki', 'verse_count': 118, 'description': 'The Believers, describing the characteristics of true believers.'},
            {'number': 24, 'name_arabic': 'النور', 'name_english': 'An-Nur', 'name_indonesian': 'Cahaya', 'revelation_type': 'madani', 'verse_count': 64, 'description': 'The Light, containing important social and moral teachings.'},
            {'number': 25, 'name_arabic': 'الفرقان', 'name_english': 'Al-Furqan', 'name_indonesian': 'Pembeda', 'revelation_type': 'makki', 'verse_count': 77, 'description': 'The Criterion, distinguishing between truth and falsehood.'},
            {'number': 26, 'name_arabic': 'الشعراء', 'name_english': 'Ash-Shuara', 'name_indonesian': 'Para Penyair', 'revelation_type': 'makki', 'verse_count': 227, 'description': 'The Poets, narrating stories of previous prophets.'},
            {'number': 27, 'name_arabic': 'النمل', 'name_english': 'An-Naml', 'name_indonesian': 'Semut', 'revelation_type': 'makki', 'verse_count': 93, 'description': 'The Ant, featuring the story of Solomon and the Queen of Sheba.'},
            {'number': 28, 'name_arabic': 'القصص', 'name_english': 'Al-Qasas', 'name_indonesian': 'Cerita-cerita', 'revelation_type': 'makki', 'verse_count': 88, 'description': 'The Stories, particularly the story of Moses.'},
            {'number': 29, 'name_arabic': 'العنكبوت', 'name_english': 'Al-Ankabut', 'name_indonesian': 'Laba-laba', 'revelation_type': 'makki', 'verse_count': 69, 'description': 'The Spider, emphasizing that false gods are like spider webs.'},
            {'number': 30, 'name_arabic': 'الروم', 'name_english': 'Ar-Rum', 'name_indonesian': 'Romawi', 'revelation_type': 'makki', 'verse_count': 60, 'description': 'The Romans, prophesying the victory of the Byzantine Empire.'},
            {'number': 31, 'name_arabic': 'لقمان', 'name_english': 'Luqman', 'name_indonesian': 'Luqman', 'revelation_type': 'makki', 'verse_count': 34, 'description': 'Named after the wise man Luqman and his advice to his son.'},
            {'number': 32, 'name_arabic': 'السجدة', 'name_english': 'As-Sajda', 'name_indonesian': 'Sajdah', 'revelation_type': 'makki', 'verse_count': 30, 'description': 'The Prostration, emphasizing submission to Allah.'},
            {'number': 33, 'name_arabic': 'الأحزاب', 'name_english': 'Al-Ahzab', 'name_indonesian': 'Golongan-golongan', 'revelation_type': 'madani', 'verse_count': 73, 'description': 'The Confederates, relating to the Battle of the Trench.'},
            {'number': 34, 'name_arabic': 'سبأ', 'name_english': 'Saba', 'name_indonesian': 'Saba', 'revelation_type': 'makki', 'verse_count': 54, 'description': 'Named after the kingdom of Sheba (Saba).'},
            {'number': 35, 'name_arabic': 'فاطر', 'name_english': 'Fatir', 'name_indonesian': 'Pencipta', 'revelation_type': 'makki', 'verse_count': 45, 'description': 'The Originator, praising Allah as the Creator.'},
            {'number': 36, 'name_arabic': 'يس', 'name_english': 'Ya-Sin', 'name_indonesian': 'Yaasiin', 'revelation_type': 'makki', 'verse_count': 83, 'description': 'Often called the heart of the Quran.'},
            {'number': 37, 'name_arabic': 'الصافات', 'name_english': 'As-Saffat', 'name_indonesian': 'Barisan-barisan', 'revelation_type': 'makki', 'verse_count': 182, 'description': 'Those Who Set The Ranks, describing angels in ranks.'},
            {'number': 38, 'name_arabic': 'ص', 'name_english': 'Sad', 'name_indonesian': 'Shaad', 'revelation_type': 'makki', 'verse_count': 88, 'description': 'Named after the Arabic letter Sad.'},
            {'number': 39, 'name_arabic': 'الزمر', 'name_english': 'Az-Zumar', 'name_indonesian': 'Rombongan-rombongan', 'revelation_type': 'makki', 'verse_count': 75, 'description': 'The Troops, describing the gathering on Judgment Day.'},
            {'number': 40, 'name_arabic': 'غافر', 'name_english': 'Ghafir', 'name_indonesian': 'Yang Maha Pengampun', 'revelation_type': 'makki', 'verse_count': 85, 'description': 'The Forgiver, also known as Al-Mumin (The Believer).'},
            {'number': 41, 'name_arabic': 'فصلت', 'name_english': 'Fussilat', 'name_indonesian': 'Yang Dijelaskan', 'revelation_type': 'makki', 'verse_count': 54, 'description': 'Explained in Detail, also known as Ha-Mim As-Sajda.'},
            {'number': 42, 'name_arabic': 'الشورى', 'name_english': 'Ash-Shura', 'name_indonesian': 'Musyawarah', 'revelation_type': 'makki', 'verse_count': 53, 'description': 'The Consultation, emphasizing mutual consultation.'},
            {'number': 43, 'name_arabic': 'الزخرف', 'name_english': 'Az-Zukhruf', 'name_indonesian': 'Perhiasan', 'revelation_type': 'makki', 'verse_count': 89, 'description': 'The Ornaments of Gold, warning against worldly attractions.'},
            {'number': 44, 'name_arabic': 'الدخان', 'name_english': 'Ad-Dukhan', 'name_indonesian': 'Kabut', 'revelation_type': 'makki', 'verse_count': 59, 'description': 'The Smoke, describing one of the signs of the end times.'},
            {'number': 45, 'name_arabic': 'الجاثية', 'name_english': 'Al-Jathiya', 'name_indonesian': 'Yang Berlutut', 'revelation_type': 'makki', 'verse_count': 37, 'description': 'The Kneeling, describing the Day of Judgment.'},
            {'number': 46, 'name_arabic': 'الأحقاف', 'name_english': 'Al-Ahqaf', 'name_indonesian': 'Bukit-bukit Pasir', 'revelation_type': 'makki', 'verse_count': 35, 'description': 'The Wind-Curved Sandhills, relating to the people of Ad.'},
            {'number': 47, 'name_arabic': 'محمد', 'name_english': 'Muhammad', 'name_indonesian': 'Nabi Muhammad', 'revelation_type': 'madani', 'verse_count': 38, 'description': 'Named after Prophet Muhammad.'},
            {'number': 48, 'name_arabic': 'الفتح', 'name_english': 'Al-Fath', 'name_indonesian': 'Kemenangan', 'revelation_type': 'madani', 'verse_count': 29, 'description': 'The Victory, referring to the Treaty of Hudaybiyyah.'},
            {'number': 49, 'name_arabic': 'الحجرات', 'name_english': 'Al-Hujurat', 'name_indonesian': 'Kamar-kamar', 'revelation_type': 'madani', 'verse_count': 18, 'description': 'The Private Apartments, containing important social etiquette.'},
            {'number': 50, 'name_arabic': 'ق', 'name_english': 'Qaf', 'name_indonesian': 'Qaaf', 'revelation_type': 'makki', 'verse_count': 45, 'description': 'Named after the Arabic letter Qaf.'},
            {'number': 51, 'name_arabic': 'الذاريات', 'name_english': 'Adh-Dhariyat', 'name_indonesian': 'Angin yang Menerbangkan', 'revelation_type': 'makki', 'verse_count': 60, 'description': 'The Winnowing Winds, describing the power of Allah.'},
            {'number': 52, 'name_arabic': 'الطور', 'name_english': 'At-Tur', 'name_indonesian': 'Bukit Sinai', 'revelation_type': 'makki', 'verse_count': 49, 'description': 'The Mount, referring to Mount Sinai.'},
            {'number': 53, 'name_arabic': 'النجم', 'name_english': 'An-Najm', 'name_indonesian': 'Bintang', 'revelation_type': 'makki', 'verse_count': 62, 'description': 'The Star, mentioning the Night Journey of the Prophet.'},
            {'number': 54, 'name_arabic': 'القمر', 'name_english': 'Al-Qamar', 'name_indonesian': 'Bulan', 'revelation_type': 'makki', 'verse_count': 55, 'description': 'The Moon, mentioning the splitting of the moon.'},
            {'number': 55, 'name_arabic': 'الرحمن', 'name_english': 'Ar-Rahman', 'name_indonesian': 'Yang Maha Pemurah', 'revelation_type': 'makki', 'verse_count': 78, 'description': 'The Beneficent, repeatedly asking "Which of your Lord\'s bounties will you deny?"'},
            {'number': 56, 'name_arabic': 'الواقعة', 'name_english': 'Al-Waqia', 'name_indonesian': 'Hari Kiamat', 'revelation_type': 'makki', 'verse_count': 96, 'description': 'The Inevitable, describing the Day of Judgment.'},
            {'number': 57, 'name_arabic': 'الحديد', 'name_english': 'Al-Hadid', 'name_indonesian': 'Besi', 'revelation_type': 'madani', 'verse_count': 29, 'description': 'The Iron, emphasizing the strength given by Allah.'},
            {'number': 58, 'name_arabic': 'المجادلة', 'name_english': 'Al-Mujadila', 'name_indonesian': 'Wanita yang Berdebat', 'revelation_type': 'madani', 'verse_count': 22, 'description': 'The Pleading Woman, about a woman who argued her case.'},
            {'number': 59, 'name_arabic': 'الحشر', 'name_english': 'Al-Hashr', 'name_indonesian': 'Pengusiran', 'revelation_type': 'madani', 'verse_count': 24, 'description': 'The Exile, relating to the expulsion of the Jewish tribe Banu Nadir.'},
            {'number': 60, 'name_arabic': 'الممتحنة', 'name_english': 'Al-Mumtahana', 'name_indonesian': 'Wanita yang Diuji', 'revelation_type': 'madani', 'verse_count': 13, 'description': 'The Examined One, about testing the faith of women migrants.'},
            {'number': 61, 'name_arabic': 'الصف', 'name_english': 'As-Saff', 'name_indonesian': 'Barisan', 'revelation_type': 'madani', 'verse_count': 14, 'description': 'The Ranks, emphasizing unity in the cause of Allah.'},
            {'number': 62, 'name_arabic': 'الجمعة', 'name_english': 'Al-Jumua', 'name_indonesian': 'Hari Jumat', 'revelation_type': 'madani', 'verse_count': 11, 'description': 'Friday, about the congregational Friday prayer.'},
            {'number': 63, 'name_arabic': 'المنافقون', 'name_english': 'Al-Munafiqun', 'name_indonesian': 'Orang-orang Munafik', 'revelation_type': 'madani', 'verse_count': 11, 'description': 'The Hypocrites, exposing the characteristics of hypocrites.'},
            {'number': 64, 'name_arabic': 'التغابن', 'name_english': 'At-Taghabun', 'name_indonesian': 'Hari Saling Menyesali', 'revelation_type': 'madani', 'verse_count': 18, 'description': 'The Mutual Disillusion, about the Day of Judgment.'},
            {'number': 65, 'name_arabic': 'الطلاق', 'name_english': 'At-Talaq', 'name_indonesian': 'Talak', 'revelation_type': 'madani', 'verse_count': 12, 'description': 'Divorce, containing laws about divorce and waiting periods.'},
            {'number': 66, 'name_arabic': 'التحريم', 'name_english': 'At-Tahrim', 'name_indonesian': 'Pengharaman', 'revelation_type': 'madani', 'verse_count': 12, 'description': 'The Prohibition, about an incident in the Prophet\'s household.'},
            {'number': 67, 'name_arabic': 'الملك', 'name_english': 'Al-Mulk', 'name_indonesian': 'Kerajaan', 'revelation_type': 'makki', 'verse_count': 30, 'description': 'The Sovereignty, praising Allah\'s dominion over all creation.'},
            {'number': 68, 'name_arabic': 'القلم', 'name_english': 'Al-Qalam', 'name_indonesian': 'Pena', 'revelation_type': 'makki', 'verse_count': 52, 'description': 'The Pen, defending the Prophet against his critics.'},
            {'number': 69, 'name_arabic': 'الحاقة', 'name_english': 'Al-Haqqa', 'name_indonesian': 'Hari Kiamat', 'revelation_type': 'makki', 'verse_count': 52, 'description': 'The Reality, describing the certainty of the Day of Judgment.'},
            {'number': 70, 'name_arabic': 'المعارج', 'name_english': 'Al-Maarij', 'name_indonesian': 'Tempat-tempat Naik', 'revelation_type': 'makki', 'verse_count': 44, 'description': 'The Ascending Stairways, describing the ascension to Allah.'},
            {'number': 71, 'name_arabic': 'نوح', 'name_english': 'Nuh', 'name_indonesian': 'Nabi Nuh', 'revelation_type': 'makki', 'verse_count': 28, 'description': 'Named after Prophet Noah (Nuh).'},
            {'number': 72, 'name_arabic': 'الجن', 'name_english': 'Al-Jinn', 'name_indonesian': 'Jin', 'revelation_type': 'makki', 'verse_count': 28, 'description': 'The Jinn, about the unseen beings who listened to the Quran.'},
            {'number': 73, 'name_arabic': 'المزمل', 'name_english': 'Al-Muzzammil', 'name_indonesian': 'Orang yang Berselimut', 'revelation_type': 'makki', 'verse_count': 20, 'description': 'The Enshrouded One, addressing the Prophet wrapped in his cloak.'},
            {'number': 74, 'name_arabic': 'المدثر', 'name_english': 'Al-Muddaththir', 'name_indonesian': 'Orang yang Berkemul', 'revelation_type': 'makki', 'verse_count': 56, 'description': 'The Cloaked One, commanding the Prophet to warn mankind.'},
            {'number': 75, 'name_arabic': 'القيامة', 'name_english': 'Al-Qiyama', 'name_indonesian': 'Hari Kiamat', 'revelation_type': 'makki', 'verse_count': 40, 'description': 'The Resurrection, about the Day of Judgment.'},
            {'number': 76, 'name_arabic': 'الإنسان', 'name_english': 'Al-Insan', 'name_indonesian': 'Manusia', 'revelation_type': 'madani', 'verse_count': 31, 'description': 'Man, describing the creation and destiny of mankind.'},
            {'number': 77, 'name_arabic': 'المرسلات', 'name_english': 'Al-Mursalat', 'name_indonesian': 'Malaikat-malaikat yang Diutus', 'revelation_type': 'makki', 'verse_count': 50, 'description': 'The Emissaries, describing Allah\'s messengers.'},
            {'number': 78, 'name_arabic': 'النبأ', 'name_english': 'An-Naba', 'name_indonesian': 'Berita Besar', 'revelation_type': 'makki', 'verse_count': 40, 'description': 'The Tidings, about the great news of the resurrection.'},
            {'number': 79, 'name_arabic': 'النازعات', 'name_english': 'An-Naziat', 'name_indonesian': 'Malaikat-malaikat yang Mencabut', 'revelation_type': 'makki', 'verse_count': 46, 'description': 'Those Who Drag Forth, describing the angels of death.'},
            {'number': 80, 'name_arabic': 'عبس', 'name_english': 'Abasa', 'name_indonesian': 'Dia Bermuka Masam', 'revelation_type': 'makki', 'verse_count': 42, 'description': 'He Frowned, about the Prophet\'s encounter with a blind man.'},
            {'number': 81, 'name_arabic': 'التكوير', 'name_english': 'At-Takwir', 'name_indonesian': 'Menggulung', 'revelation_type': 'makki', 'verse_count': 29, 'description': 'The Overthrowing, describing the end of the world.'},
            {'number': 82, 'name_arabic': 'الانفطار', 'name_english': 'Al-Infitar', 'name_indonesian': 'Terbelah', 'revelation_type': 'makki', 'verse_count': 19, 'description': 'The Cleaving, about the splitting of the sky.'},
            {'number': 83, 'name_arabic': 'المطففين', 'name_english': 'Al-Mutaffifin', 'name_indonesian': 'Orang-orang yang Curang', 'revelation_type': 'makki', 'verse_count': 36, 'description': 'The Defrauding, condemning those who cheat in trade.'},
            {'number': 84, 'name_arabic': 'الانشقاق', 'name_english': 'Al-Inshiqaq', 'name_indonesian': 'Terbelah', 'revelation_type': 'makki', 'verse_count': 25, 'description': 'The Sundering, about the Day when the sky will be split.'},
            {'number': 85, 'name_arabic': 'البروج', 'name_english': 'Al-Buruj', 'name_indonesian': 'Gugusan Bintang', 'revelation_type': 'makki', 'verse_count': 22, 'description': 'The Mansions of the Stars, about the persecution of believers.'},
            {'number': 86, 'name_arabic': 'الطارق', 'name_english': 'At-Tariq', 'name_indonesian': 'Yang Datang di Malam Hari', 'revelation_type': 'makki', 'verse_count': 17, 'description': 'The Morning Star, about the piercing star.'},
            {'number': 87, 'name_arabic': 'الأعلى', 'name_english': 'Al-Ala', 'name_indonesian': 'Yang Paling Tinggi', 'revelation_type': 'makki', 'verse_count': 19, 'description': 'The Most High, glorifying Allah, the Most High.'},
            {'number': 88, 'name_arabic': 'الغاشية', 'name_english': 'Al-Ghashiya', 'name_indonesian': 'Hari Pembalasan', 'revelation_type': 'makki', 'verse_count': 26, 'description': 'The Overwhelming, about the overwhelming Day of Judgment.'},
            {'number': 89, 'name_arabic': 'الفجر', 'name_english': 'Al-Fajr', 'name_indonesian': 'Fajar', 'revelation_type': 'makki', 'verse_count': 30, 'description': 'The Dawn, swearing by the dawn and other phenomena.'},
            {'number': 90, 'name_arabic': 'البلد', 'name_english': 'Al-Balad', 'name_indonesian': 'Negeri', 'revelation_type': 'makki', 'verse_count': 20, 'description': 'The City, referring to the city of Makkah.'},
            {'number': 91, 'name_arabic': 'الشمس', 'name_english': 'Ash-Shams', 'name_indonesian': 'Matahari', 'revelation_type': 'makki', 'verse_count': 15, 'description': 'The Sun, swearing by the sun and other natural phenomena.'},
            {'number': 92, 'name_arabic': 'الليل', 'name_english': 'Al-Layl', 'name_indonesian': 'Malam', 'revelation_type': 'makki', 'verse_count': 21, 'description': 'The Night, contrasting the night and day.'},
            {'number': 93, 'name_arabic': 'الضحى', 'name_english': 'Ad-Duha', 'name_indonesian': 'Duha', 'revelation_type': 'makki', 'verse_count': 11, 'description': 'The Morning Hours, consoling the Prophet during a pause in revelation.'},
            {'number': 94, 'name_arabic': 'الشرح', 'name_english': 'Ash-Sharh', 'name_indonesian': 'Lapang', 'revelation_type': 'makki', 'verse_count': 8, 'description': 'The Relief, about the expansion of the Prophet\'s chest.'},
            {'number': 95, 'name_arabic': 'التين', 'name_english': 'At-Tin', 'name_indonesian': 'Buah Tin', 'revelation_type': 'makki', 'verse_count': 8, 'description': 'The Fig, swearing by the fig and olive.'},
            {'number': 96, 'name_arabic': 'العلق', 'name_english': 'Al-Alaq', 'name_indonesian': 'Segumpal Darah', 'revelation_type': 'makki', 'verse_count': 19, 'description': 'The Clot, the first chapter revealed to the Prophet.'},
            {'number': 97, 'name_arabic': 'القدر', 'name_english': 'Al-Qadr', 'name_indonesian': 'Kemuliaan', 'revelation_type': 'makki', 'verse_count': 5, 'description': 'The Power, about the Night of Power (Laylat al-Qadr).'},
            {'number': 98, 'name_arabic': 'البينة', 'name_english': 'Al-Bayyina', 'name_indonesian': 'Bukti yang Nyata', 'revelation_type': 'madani', 'verse_count': 8, 'description': 'The Clear Proof, about the clear evidence sent by Allah.'},
            {'number': 99, 'name_arabic': 'الزلزلة', 'name_english': 'Az-Zalzala', 'name_indonesian': 'Guncangan', 'revelation_type': 'madani', 'verse_count': 8, 'description': 'The Earthquake, describing the final earthquake.'},
            {'number': 100, 'name_arabic': 'العاديات', 'name_english': 'Al-Adiyat', 'name_indonesian': 'Kuda Perang yang Berlari', 'revelation_type': 'makki', 'verse_count': 11, 'description': 'The Courser, swearing by the charging horses.'},
            {'number': 101, 'name_arabic': 'القارعة', 'name_english': 'Al-Qaria', 'name_indonesian': 'Hari Kiamat', 'revelation_type': 'makki', 'verse_count': 11, 'description': 'The Calamity, describing the Day of Judgment as a striking calamity.'},
            {'number': 102, 'name_arabic': 'التكاثر', 'name_english': 'At-Takathur', 'name_indonesian': 'Bermegah-megahan', 'revelation_type': 'makki', 'verse_count': 8, 'description': 'The Rivalry in World Increase, criticizing excessive materialism.'},
            {'number': 103, 'name_arabic': 'العصر', 'name_english': 'Al-Asr', 'name_indonesian': 'Masa', 'revelation_type': 'makki', 'verse_count': 3, 'description': 'The Declining Day, emphasizing the importance of faith and good deeds.'},
            {'number': 104, 'name_arabic': 'الهمزة', 'name_english': 'Al-Humaza', 'name_indonesian': 'Pengumpat', 'revelation_type': 'makki', 'verse_count': 9, 'description': 'The Traducer, condemning those who mock and backbite.'},
            {'number': 105, 'name_arabic': 'الفيل', 'name_english': 'Al-Fil', 'name_indonesian': 'Gajah', 'revelation_type': 'makki', 'verse_count': 5, 'description': 'The Elephant, about the Year of the Elephant when the Kaaba was attacked.'},
            {'number': 106, 'name_arabic': 'قريش', 'name_english': 'Quraysh', 'name_indonesian': 'Quraisy', 'revelation_type': 'makki', 'verse_count': 4, 'description': 'Quraysh, about the tribe of Quraysh and their trading privileges.'},
            {'number': 107, 'name_arabic': 'الماعون', 'name_english': 'Al-Maun', 'name_indonesian': 'Barang-barang yang Berguna', 'revelation_type': 'makki', 'verse_count': 7, 'description': 'The Small Kindnesses, condemning those who neglect acts of kindness.'},
            {'number': 108, 'name_arabic': 'الكوثر', 'name_english': 'Al-Kawthar', 'name_indonesian': 'Nikmat yang Banyak', 'revelation_type': 'makki', 'verse_count': 3, 'description': 'The Abundance, about the abundant good given to the Prophet.'},
            {'number': 109, 'name_arabic': 'الكافرون', 'name_english': 'Al-Kafirun', 'name_indonesian': 'Orang-orang Kafir', 'revelation_type': 'makki', 'verse_count': 6, 'description': 'The Disbelievers, clearly distinguishing between belief and disbelief.'},
            {'number': 110, 'name_arabic': 'النصر', 'name_english': 'An-Nasr', 'name_indonesian': 'Pertolongan', 'revelation_type': 'madani', 'verse_count': 3, 'description': 'The Divine Support, about the conquest of Makkah.'},
            {'number': 111, 'name_arabic': 'المسد', 'name_english': 'Al-Masad', 'name_indonesian': 'Sabut', 'revelation_type': 'makki', 'verse_count': 5, 'description': 'The Palm Fibre, condemning Abu Lahab and his wife.'},
            {'number': 112, 'name_arabic': 'الإخلاص', 'name_english': 'Al-Ikhlas', 'name_indonesian': 'Ikhlas', 'revelation_type': 'makki', 'verse_count': 4, 'description': 'The Sincerity, declaring the absolute unity of Allah.'},
            {'number': 113, 'name_arabic': 'الفلق', 'name_english': 'Al-Falaq', 'name_indonesian': 'Subuh', 'revelation_type': 'makki', 'verse_count': 5, 'description': 'The Daybreak, seeking protection from evil.'},
            {'number': 114, 'name_arabic': 'الناس', 'name_english': 'An-Nas', 'name_indonesian': 'Manusia', 'revelation_type': 'makki', 'verse_count': 6, 'description': 'Mankind, seeking protection from the whisperings of Satan.'},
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
