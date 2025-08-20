from django.core.management.base import BaseCommand
import subprocess
import sys


class Command(BaseCommand):
    """Management command to check and fix pandas/numpy compatibility issues."""

    help = 'Check and fix pandas/numpy compatibility issues'

    def add_arguments(self, parser):
        parser.add_argument(
            '--fix',
            action='store_true',
            help='Automatically fix compatibility issues by reinstalling packages',
        )

    def handle(self, *args, **options):
        """Main command handler."""

        self.stdout.write(
            self.style.SUCCESS('🔍 Checking pandas/numpy compatibility...')
        )

        try:
            import numpy as np
            import pandas as pd

            self.stdout.write(
                self.style.SUCCESS(f'✅ NumPy version: {np.__version__}')
            )
            self.stdout.write(
                self.style.SUCCESS(f'✅ Pandas version: {pd.__version__}')
            )

            # Test basic functionality
            df = pd.DataFrame({'test': [1, 2, 3]})
            self.stdout.write(
                self.style.SUCCESS('✅ Pandas/NumPy compatibility test passed!')
            )

        except ImportError as e:
            if "numpy.dtype size changed" in str(e) or "binary incompatibility" in str(e):
                self.stdout.write(
                    self.style.ERROR('❌ Pandas/NumPy compatibility issue detected!')
                )
                self.stdout.write(
                    self.style.WARNING('This is usually caused by incompatible versions.')
                )

                if options['fix']:
                    self.stdout.write(
                        self.style.WARNING('🔧 Attempting to fix the issue...')
                    )
                    try:
                        # Uninstall conflicting packages
                        subprocess.check_call([
                            sys.executable, '-m', 'pip', 'uninstall',
                            'pandas', 'numpy', '-y'
                        ])

                        # Reinstall compatible versions
                        subprocess.check_call([
                            sys.executable, '-m', 'pip', 'install',
                            'numpy==1.25.2', 'pandas==2.1.4'
                        ])

                        self.stdout.write(
                            self.style.SUCCESS('✅ Successfully fixed compatibility issues!')
                        )
                        self.stdout.write(
                            self.style.SUCCESS('Please restart your server/environment.')
                        )

                    except subprocess.CalledProcessError as fix_error:
                        self.stdout.write(
                            self.style.ERROR(f'❌ Failed to fix automatically: {fix_error}')
                        )
                        self._show_manual_fix_instructions()
                else:
                    self._show_manual_fix_instructions()

            else:
                self.stdout.write(
                    self.style.ERROR(f'❌ Import error: {e}')
                )
                self.stdout.write(
                    self.style.WARNING('Please install pandas: pip install pandas')
                )

        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'❌ Unexpected error: {e}')
            )

    def _show_manual_fix_instructions(self):
        """Show manual fix instructions."""
        self.stdout.write(
            self.style.WARNING('\n🔧 Manual fix instructions:')
        )
        self.stdout.write('1. Uninstall existing packages:')
        self.stdout.write('   pip uninstall pandas numpy -y')
        self.stdout.write('2. Install compatible versions:')
        self.stdout.write('   pip install numpy==1.25.2 pandas==2.1.4')
        self.stdout.write('3. Or reinstall all dependencies:')
        self.stdout.write('   pip install -r requirements/production.txt --force-reinstall')
        self.stdout.write('\n4. Run this command again to verify the fix:')
        self.stdout.write('   python manage.py check_pandas_compatibility')
