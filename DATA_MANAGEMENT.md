# Data Management Documentation

This document provides detailed information about managing Al-Quran data in the application, including importing verses, creating surahs, and managing themes.

## Overview

The Al-Quran app includes several management commands to help you populate and manage Quranic data efficiently. These commands handle:

- Creating Surahs (chapters)
- Importing verses from Excel files
- Managing themes and categorization
- Creating sample bookmarks for testing

## Management Commands

### 1. populate_quran_data

Creates Surahs and optionally sample verses and bookmarks.

#### Usage

```bash
# Create all 114 Surahs only
python manage.py populate_quran_data --surahs-only

# Create sample bookmarks (requires existing verses)
python manage.py populate_quran_data --bookmarks

# Create both surahs and bookmarks
python manage.py populate_quran_data --surahs-only --bookmarks
```

#### Options

- `--surahs-only`: Creates all 114 Surahs with their Arabic names, English translations, and verse counts
- `--bookmarks`: Creates sample bookmarks for testing purposes (requires existing verses)

#### What it creates

When using `--surahs-only`, the command creates:
- All 114 Surahs with proper numbering (1-114)
- Arabic names and English translations
- Correct verse counts for each Surah
- Revelation type (Meccan/Medinan)

### 2. import_excel_verses

Imports complete verses data from Excel files with theme categorization.

#### Usage

```bash
python manage.py import_excel_verses
```

#### Excel File Requirements

The Excel file should contain the following columns:
- **Surah Number**: The chapter number (1-114)
- **Verse Number**: The verse number within the chapter
- **Arabic Text**: The original Arabic text of the verse
- **Translation**: English translation of the verse
- **Theme Categories**: Various theme classifications such as:
  - Fiqh Muamalah
  - Tarikh (History)
  - Tauhid Akidah (Theology)
  - Kemenag interpretations
  - Ibn Katsir commentary
  - NU Online references

#### File Location

Place your Excel file in the project root directory with the name expected by the import command. The command will automatically detect and process the file.

#### Import Process

1. **Validation**: Checks if Surahs exist (run `populate_quran_data --surahs-only` first)
2. **Verse Creation**: Creates verse records with Arabic text and translations
3. **Theme Assignment**: Assigns theme categories based on Excel data
4. **Duplicate Handling**: Prevents duplicate verse imports
5. **Progress Reporting**: Shows import progress and statistics

## Theme System

The application includes a comprehensive theme categorization system:

### Available Themes

- **Fiqh Muamalah**: Islamic jurisprudence related to transactions
- **Tarikh**: Historical references and narratives
- **Tauhid Akidah**: Theology and belief system
- **Kemenag**: Ministry of Religious Affairs interpretations
- **Ibn Katsir**: Classical Quranic commentary
- **NU Online**: Nahdlatul Ulama online references

### Theme Management

Themes are automatically created during the import process. Each verse can be associated with multiple themes, allowing for comprehensive categorization and searching.

## Data Models

### Surah Model
- `number`: Surah number (1-114)
- `name_arabic`: Arabic name
- `name_english`: English translation
- `total_verses`: Number of verses in the surah
- `revelation_type`: Meccan or Medinan

### Verse Model
- `surah`: Foreign key to Surah
- `number`: Verse number within the surah
- `text_arabic`: Original Arabic text
- `translation_english`: English translation
- `themes`: Many-to-many relationship with themes
- Theme-specific boolean fields for categorization

### Theme Model
- `name`: Theme name
- `description`: Theme description
- `color`: Color code for UI display

## Best Practices

### Initial Setup Workflow

1. **Create Surahs First**:
   ```bash
   python manage.py populate_quran_data --surahs-only
   ```

2. **Import Verses**:
   ```bash
   python manage.py import_excel_verses
   ```

3. **Create Test Data** (optional):
   ```bash
   python manage.py populate_quran_data --bookmarks
   ```

### Data Integrity

- Always create Surahs before importing verses
- Ensure Excel file format matches expected column structure
- Verify theme assignments after import
- Use the admin interface to manually adjust data if needed

### Performance Considerations

- Import commands use bulk operations for efficiency
- Large Excel files may take several minutes to process
- Monitor memory usage during large imports
- Consider running imports during low-traffic periods

## Troubleshooting

### Common Issues

1. **Missing Surahs Error**:
   - Solution: Run `populate_quran_data --surahs-only` first

2. **Excel File Not Found**:
   - Solution: Ensure Excel file is in the correct location with proper naming

3. **Theme Assignment Issues**:
   - Solution: Check Excel column headers match expected theme names

4. **Duplicate Verse Warnings**:
   - Solution: This is normal behavior; duplicates are automatically skipped

### Validation Commands

```bash
# Check if all Surahs exist
python manage.py shell -c "from alquran.models import Surah; print(f'Surahs count: {Surah.objects.count()}')"

# Check verse count
python manage.py shell -c "from alquran.models import Verse; print(f'Verses count: {Verse.objects.count()}')"

# Check theme assignments
python manage.py shell -c "from alquran.models import Theme; print(f'Themes count: {Theme.objects.count()}')"
```

## API Integration

The imported data is automatically available through the REST API endpoints:

- `/api/surahs/` - List all Surahs
- `/api/verses/` - List verses with filtering options
- `/api/themes/` - List available themes

## Backup and Recovery

### Creating Backups

```bash
# Database backup
python manage.py dumpdata alquran > quran_backup.json

# Specific model backup
python manage.py dumpdata alquran.Surah > surahs_backup.json
python manage.py dumpdata alquran.Verse > verses_backup.json
```

### Restoring Data

```bash
# Restore from backup
python manage.py loaddata quran_backup.json
```

## Contributing

When adding new management commands or modifying existing ones:

1. Follow Django management command conventions
2. Include proper error handling and validation
3. Add progress indicators for long-running operations
4. Update this documentation with new features
5. Test with sample data before production use

## Support

For issues related to data management:

1. Check the command output for specific error messages
2. Verify your Excel file format matches requirements
3. Ensure proper database setup and migrations
4. Consult the Django admin interface for data verification
