
import json
from pathlib import Path

from django.core.management.base import BaseCommand
from django.core.management import call_command
from django.db import transaction


class Command(BaseCommand):
    help = "Import language and product data from JSON files"

    def handle(self, *args, **options):
        base_dir = Path(__file__).resolve().parents[4]

        language_file = base_dir / "languages.json"
        product_file = base_dir / "products.json"

        if not language_file.exists() or not product_file.exists():
            self.stdout.write(
                self.style.ERROR("JSON files not found")
            )
            return

        with transaction.atomic():
            call_command("loaddata", str(language_file))
            call_command("loaddata", str(product_file))

        self.stdout.write(
            self.style.SUCCESS("Data import completed successfully!")
        )
