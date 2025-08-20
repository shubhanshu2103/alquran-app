try:
    import pandas as pd
except ImportError as e:
    if "numpy.dtype size changed" in str(e) or "binary incompatibility" in str(e):
        print("Error: Pandas/NumPy compatibility issue detected.")
        print("This is usually caused by incompatible versions of pandas and numpy.")
        print("\nTo fix this issue, please run the following commands:")
        print("1. pip uninstall pandas numpy -y")
        print("2. pip install numpy==1.25.2 pandas==2.1.4")
        print("\nOr reinstall all dependencies:")
        print("pip install -r requirements/production.txt --force-reinstall")
        raise SystemExit(1)
    else:
        print(f"Error importing pandas: {e}")
        print("Please install pandas: pip install pandas")
        raise SystemExit(1)

from django.core.management.base import BaseCommand
from django.db import transaction
from alquran.models import Surah, Verse, Theme
from django.conf import settings
import os


class Command(BaseCommand):
    """Management command to import verses from Excel file."""

    help = 'Import verses data from Excel file into the database'

    def add_arguments(self, parser):
        parser.add_argument(
            '--file-path',
            type=str,
            default='alquran_app/static/media/Database Quran_hak cipta_py.xlsx',
            help='Path to the Excel file (relative to project root)',
        )
        parser.add_argument(
            '--sheet-name',
            type=str,
            default=0,
            help='Sheet name or index (default: 0 for first sheet)',
        )
        parser.add_argument(
            '--dry-run',
            action='store_true',
            help='Perform a dry run without saving to database',
        )

    def handle(self, *args, **options):
        """Main command handler."""

        self.stdout.write(
            self.style.SUCCESS('📊 Starting Excel import process...')
        )

        file_path = options['file_path']
        sheet_name = options['sheet_name']
        dry_run = options['dry_run']

        # Check if file exists
        full_path = os.path.join(settings.ROOT_DIR, file_path)
        if not os.path.exists(full_path):
            self.stdout.write(
                self.style.ERROR(f'❌ File not found: {full_path}')
            )
            return

        try:
            # Read Excel file
            self.stdout.write(f'📖 Reading Excel file: {full_path}')
            df = pd.read_excel(full_path, sheet_name=sheet_name)

            # Display column information
            self.stdout.write(f'📋 Columns found: {list(df.columns)}')
            self.stdout.write(f'📊 Total rows: {len(df)}')

            if dry_run:
                self.stdout.write(
                    self.style.WARNING('🔍 DRY RUN MODE - No data will be saved')
                )
                self.preview_data(df)
                return

            # Create themes first
            self.create_themes()

            # Process verses
            with transaction.atomic():
                self.import_verses(df)

            self.stdout.write(
                self.style.SUCCESS('✅ Excel import completed successfully!')
            )

        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'❌ Error importing Excel file: {str(e)}')
            )
            raise

    def create_themes(self):
        """Create the required themes."""

        self.stdout.write('🏷️ Creating themes...')

        themes_data = [
            {'id': 1, 'theme_name': 'Tauhid Akidah'},
            {'id': 2, 'theme_name': 'Fiqh Muamalah'},
            {'id': 3, 'theme_name': 'Tarikh'},
        ]

        created_count = 0
        for theme_data in themes_data:
            theme, created = Theme.objects.get_or_create(
                id=theme_data['id'],
                defaults={'theme_name': theme_data['theme_name']}
            )
            if created:
                created_count += 1
                self.stdout.write(f'  ✓ Created theme: {theme.theme_name}')
            else:
                self.stdout.write(f'  - Theme already exists: {theme.theme_name}')

        self.stdout.write(
            self.style.SUCCESS(f'🏷️ Created {created_count} new themes')
        )

    def preview_data(self, df):
        """Preview the data structure."""

        self.stdout.write('📋 Data preview:')
        self.stdout.write(f'Shape: {df.shape}')

        # Show first few rows
        self.stdout.write('\n📄 First 5 rows:')
        self.stdout.write(str(df.head()))

        # Show column info
        self.stdout.write('\n📊 Column information:')
        for col in df.columns:
            non_null_count = df[col].count()
            self.stdout.write(f'  {col}: {non_null_count} non-null values')

    def import_verses(self, df):
        """Import verses from DataFrame."""

        self.stdout.write('📝 Importing verses...')

        # Column mapping
        column_mapping = {
            'No': 'surah_number',
            'No_Ayat': 'verse_number',
            'Ayat': 'text_arabic',
            'Arti': 'translation_indonesian',
            'Tauhid_Akidah': 'tauhid_akidah',
            'Fiqh_Muamalah': 'fiqh_muamalah',
            'Tarikh': 'tarikh',
            'Quraish_Shihab': 'quraish_shihab',
            'kemenag_Ibn_Katsir_nu_online': 'kemenag_ibn_katsir_nu_online',
            'Tau': 'theme_tauhid',
            'Fiq': 'theme_fiqh',
            'Tar': 'theme_tarikh',
        }

        # Verify required columns exist
        missing_columns = []
        for excel_col in column_mapping.keys():
            if excel_col not in df.columns:
                missing_columns.append(excel_col)

        if missing_columns:
            self.stdout.write(
                self.style.ERROR(f'❌ Missing required columns: {missing_columns}')
            )
            return

        created_count = 0
        updated_count = 0
        error_count = 0

        # Get all themes
        themes = {
            1: Theme.objects.get(id=1),  # Tauhid Akidah
            2: Theme.objects.get(id=2),  # Fiqh Muamalah
            3: Theme.objects.get(id=3),  # Tarikh
        }

        for index, row in df.iterrows():
            try:
                # Get surah number and verse number
                surah_number = int(row['No']) if pd.notna(row['No']) else None
                verse_number = int(row['No_Ayat']) if pd.notna(row['No_Ayat']) else None

                if not surah_number or not verse_number:
                    self.stdout.write(
                        self.style.WARNING(f'⚠️  Skipping row {index + 1}: missing surah or verse number')
                    )
                    continue

                # Get the surah
                try:
                    surah = Surah.objects.get(number=surah_number)
                except Surah.DoesNotExist:
                    self.stdout.write(
                        self.style.WARNING(f'⚠️  Skipping row {index + 1}: Surah {surah_number} not found')
                    )
                    error_count += 1
                    continue

                # Prepare verse data
                verse_data = {
                    'surah': surah,
                    'number': verse_number,
                    'text_arabic': str(row['Ayat']) if pd.notna(row['Ayat']) else '',
                    'translation_indonesian': str(row['Arti']) if pd.notna(row['Arti']) else '',
                    'tauhid_akidah': str(row['Tauhid_Akidah']) if pd.notna(row['Tauhid_Akidah']) else '',
                    'fiqh_muamalah': str(row['Fiqh_Muamalah']) if pd.notna(row['Fiqh_Muamalah']) else '',
                    'tarikh': str(row['Tarikh']) if pd.notna(row['Tarikh']) else '',
                    'quraish_shihab': str(row['Quraish_Shihab']) if pd.notna(row['Quraish_Shihab']) else '',
                    'kemenag_ibn_katsir_nu_online': str(row['kemenag_Ibn_Katsir_nu_online']) if pd.notna(row['kemenag_Ibn_Katsir_nu_online']) else '',
                }

                # Create or update verse
                verse, created = Verse.objects.update_or_create(
                    surah=surah,
                    number=verse_number,
                    defaults=verse_data
                )

                # Handle themes
                verse_themes = []

                # Check theme flags with better validation
                # Tauhid Akidah = 1
                if pd.notna(row['Tau']) and str(row['Tau']).strip():
                    try:
                        tau_val = int(float(str(row['Tau']).strip()))
                        if tau_val == 1:
                            verse_themes.append(themes[1])  # Tauhid Akidah
                    except (ValueError, TypeError):
                        pass  # Skip invalid values

                # Fiqh Muamalah = 2
                if pd.notna(row['Fiq']) and str(row['Fiq']).strip():
                    try:
                        fiq_val = int(float(str(row['Fiq']).strip()))
                        if fiq_val == 2:
                            verse_themes.append(themes[2])  # Fiqh Muamalah
                    except (ValueError, TypeError):
                        pass  # Skip invalid values

                # Tarikh = 3
                if pd.notna(row['Tar']) and str(row['Tar']).strip():
                    try:
                        tar_val = int(float(str(row['Tar']).strip()))
                        if tar_val == 3:
                            verse_themes.append(themes[3])  # Tarikh
                    except (ValueError, TypeError):
                        pass  # Skip invalid values

                # Set themes
                if verse_themes:
                    verse.themes.set(verse_themes)

                if created:
                    created_count += 1
                    theme_names = [theme.theme_name for theme in verse_themes]
                    self.stdout.write(f'  ✓ Created verse {surah_number}:{verse_number} with themes: {theme_names}')
                else:
                    updated_count += 1
                    theme_names = [theme.theme_name for theme in verse_themes]
                    self.stdout.write(f'  ↻ Updated verse {surah_number}:{verse_number} with themes: {theme_names}')

            except Exception as e:
                error_count += 1
                self.stdout.write(
                    self.style.ERROR(f'❌ Error processing row {index + 1}: {str(e)}')
                )
                continue

        # Summary
        self.stdout.write(
            self.style.SUCCESS(
                f'📊 Import Summary:\n'
                f'  ✓ Created: {created_count} verses\n'
                f'  ↻ Updated: {updated_count} verses\n'
                f'  ❌ Errors: {error_count} verses'
            )
        )
