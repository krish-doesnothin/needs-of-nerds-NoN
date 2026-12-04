from django.core.management.base import BaseCommand
from base.seed_data import ensure_seeded


class Command(BaseCommand):
    help = "Seeds Categories, Engineering Resources, Roadmaps, and Practice Problems for Needs of Nerds."

    def add_arguments(self, parser):
        parser.add_argument(
            "--force",
            action="store_true",
            help="Upsert all seed data even if records already exist.",
        )

    def handle(self, *args, **options):
        seeded = ensure_seeded(force=options["force"])
        if seeded:
            self.stdout.write(self.style.SUCCESS("Successfully seeded Needs of Nerds database."))
        else:
            self.stdout.write("Database already seeded. Use --force to refresh.")
