from django.core.management.base import BaseCommand
from django.db import connection


class Command(BaseCommand):
    """Management command to fix database encoding for Arabic text support."""

    help = 'Fix database tables to support UTF-8 encoding for Arabic text'

    def handle(self, *args, **options):
        """Main command handler."""

        self.stdout.write(
            self.style.SUCCESS('🔧 Starting database encoding fix...')
        )

        try:
            with connection.cursor() as cursor:
                # Get the current database name
                cursor.execute("SELECT DATABASE()")
                db_name = cursor.fetchone()[0]

                self.stdout.write(f'📊 Working on database: {db_name}')

                # First, let's check current charset of the database
                cursor.execute(f"""
                    SELECT default_character_set_name, default_collation_name
                    FROM information_schema.SCHEMATA
                    WHERE schema_name = '{db_name}'
                """)

                db_info = cursor.fetchone()
                if db_info:
                    self.stdout.write(f'Current database charset: {db_info[0]}, collation: {db_info[1]}')

                # Check current table encoding
                cursor.execute(f"""
                    SELECT table_name, table_collation
                    FROM information_schema.tables
                    WHERE table_schema = '{db_name}'
                    AND table_name LIKE 'alquran_%'
                """)

                tables = cursor.fetchall()
                self.stdout.write(f'Found {len(tables)} Alquran tables')

                for table_name, table_collation in tables:
                    self.stdout.write(f'  - {table_name}: {table_collation}')

                # Fix database charset
                self.stdout.write('🔨 Converting database to utf8mb4...')
                cursor.execute(f"ALTER DATABASE {db_name} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")

                # Fix table charsets
                for table_name, _ in tables:
                    self.stdout.write(f'🔨 Converting table {table_name} to utf8mb4...')
                    cursor.execute(f"ALTER TABLE {table_name} CONVERT TO CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")

                # Specifically fix text columns that will store Arabic
                text_columns = [
                    ('alquran_surah', 'name_arabic'),
                    ('alquran_surah', 'name_english'),
                    ('alquran_surah', 'name_indonesian'),
                    ('alquran_surah', 'description'),
                    ('alquran_verse', 'text_arabic'),
                    ('alquran_verse', 'text_transliteration'),
                    ('alquran_verse', 'translation_indonesian'),
                    ('alquran_verse', 'tafsir'),
                    ('alquran_verse', 'tauhid_akidah'),
                    ('alquran_verse', 'fiqh_muamalah'),
                    ('alquran_verse', 'tarikh'),
                    ('alquran_bookmark', 'notes'),
                    ('alquran_bookmark', 'tags'),
                ]

                for table_name, column_name in text_columns:
                    try:
                        # Check if table and column exist first
                        cursor.execute(f"""
                            SELECT DATA_TYPE, CHARACTER_MAXIMUM_LENGTH, IS_NULLABLE
                            FROM INFORMATION_SCHEMA.COLUMNS
                            WHERE TABLE_SCHEMA = '{db_name}'
                            AND TABLE_NAME = '{table_name}'
                            AND COLUMN_NAME = '{column_name}'
                        """)

                        column_info = cursor.fetchone()
                        if column_info:
                            data_type, max_length, is_nullable = column_info

                            if data_type in ['varchar', 'text', 'longtext']:
                                null_clause = 'NULL' if is_nullable == 'YES' else 'NOT NULL'

                                if data_type == 'varchar' and max_length:
                                    column_def = f"VARCHAR({max_length})"
                                elif data_type == 'text':
                                    column_def = "TEXT"
                                elif data_type == 'longtext':
                                    column_def = "LONGTEXT"
                                else:
                                    column_def = "TEXT"

                                self.stdout.write(f'🔨 Converting column {table_name}.{column_name}...')
                                cursor.execute(f"""
                                    ALTER TABLE {table_name}
                                    MODIFY {column_name} {column_def}
                                    CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci
                                    {null_clause}
                                """)
                        else:
                            self.stdout.write(f'⚠️  Column {table_name}.{column_name} not found, skipping...')

                    except Exception as e:
                        self.stdout.write(f'❌ Error converting {table_name}.{column_name}: {str(e)}')
                        # Continue with other columns
                        continue

                # Verify the changes
                self.stdout.write('✅ Verifying database encoding...')
                cursor.execute(f"""
                    SELECT default_character_set_name, default_collation_name
                    FROM information_schema.SCHEMATA
                    WHERE schema_name = '{db_name}'
                """)

                db_info = cursor.fetchone()
                if db_info:
                    self.stdout.write(f'New database charset: {db_info[0]}, collation: {db_info[1]}')

                self.stdout.write(
                    self.style.SUCCESS('✅ Database encoding fix completed successfully!')
                )
                self.stdout.write(
                    self.style.SUCCESS('📝 You can now run: python manage.py populate_quran_data --surahs-only')
                )

        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'❌ Error fixing database encoding: {str(e)}')
            )
            self.stdout.write(
                self.style.ERROR('💡 You may need to run this with database admin privileges')
            )
