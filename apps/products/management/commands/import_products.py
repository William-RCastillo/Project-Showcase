import csv
import os
from django.core.management.base import BaseCommand
from products.models import Product

class Command(BaseCommand):
    help = 'Imports products from a CSV file in the project root'

    def add_arguments(self, parser):
        parser.add_argument(
            '--file',
            type=str,
            default='products_data.csv',
            help='The filename or path of the CSV file to import'
        )

    def handle(self, *args, **options):
        csv_file = options['file']

        # Resolve path
        if not os.path.isabs(csv_file):
            csv_file = os.path.abspath(csv_file)

        if not os.path.exists(csv_file):
            self.stderr.write(self.style.ERROR(f"File not found: {csv_file}"))
            return

        self.stdout.write(self.style.WARNING(f"Reading products from {csv_file}..."))

        imported_count = 0
        skipped_count = 0
        error_count = 0

        try:
            with open(csv_file, mode='r', encoding='utf-8-sig') as f:
                reader = csv.DictReader(f)
                
                # Check for required headers
                required_headers = ['codigo', 'nombre', 'descripcion', 'precio', 'stock_quantity']
                headers = reader.fieldnames or []
                missing_headers = [h for h in required_headers if h not in headers]
                if missing_headers:
                    self.stderr.write(self.style.ERROR(
                        f"CSV file is missing required columns: {', '.join(missing_headers)}"
                    ))
                    return

                for row_idx, row in enumerate(reader, start=2):
                    code = row['codigo'].strip() if row.get('codigo') else ''
                    name = row['nombre'].strip() if row.get('nombre') else ''
                    description = row['descripcion'].strip() if row.get('descripcion') else ''
                    price_str = row['precio'].strip() if row.get('precio') else ''
                    stock_str = row['stock_quantity'].strip() if row.get('stock_quantity') else ''

                    if not code:
                        self.stderr.write(self.style.WARNING(f"Row {row_idx}: 'codigo' is empty. Skipping row."))
                        error_count += 1
                        continue

                    if not name:
                        self.stderr.write(self.style.WARNING(f"Row {row_idx}: 'nombre' is empty for code '{code}'. Skipping row."))
                        error_count += 1
                        continue

                    # Validate numeric price
                    try:
                        price = float(price_str)
                    except ValueError:
                        self.stderr.write(self.style.ERROR(f"Row {row_idx}: Invalid price value '{price_str}' for code '{code}'. Skipping row."))
                        error_count += 1
                        continue

                    # Validate numeric stock_quantity
                    try:
                        stock_quantity = int(stock_str)
                    except ValueError:
                        self.stderr.write(self.style.ERROR(f"Row {row_idx}: Invalid stock_quantity value '{stock_str}' for code '{code}'. Skipping row."))
                        error_count += 1
                        continue

                    # Check for duplicate code
                    if Product.objects.filter(code=code).exists():
                        self.stdout.write(self.style.WARNING(f"Row {row_idx}: Duplicate code '{code}' already exists in database. Skipping row."))
                        skipped_count += 1
                        continue

                    # Create product
                    try:
                        Product.objects.create(
                            code=code,
                            name=name,
                            description=description,
                            price=price,
                            stock_quantity=stock_quantity
                        )
                        self.stdout.write(self.style.SUCCESS(f"Successfully imported product: {code} - {name}"))
                        imported_count += 1
                    except Exception as e:
                        self.stderr.write(self.style.ERROR(f"Row {row_idx}: Error saving product '{code}'. Error: {e}"))
                        error_count += 1

        except Exception as e:
            self.stderr.write(self.style.ERROR(f"Failed to process CSV file. Error: {e}"))
            return

        # Output final summary
        self.stdout.write("\n" + "="*40)
        self.stdout.write(self.style.SUCCESS("Import process completed!"))
        self.stdout.write(f"  Successfully imported: {imported_count}")
        self.stdout.write(f"  Skipped (duplicates): {skipped_count}")
        self.stdout.write(f"  Failed (errors):      {error_count}")
        self.stdout.write("="*40 + "\n")
