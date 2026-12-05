"""``manage.py install_from_env``: read a .env file, then run ``init_platform``.

Only ``ADMIN_PASSWORD`` is taken from the file (default ``admin``); it is a
local/debug convenience, not a production installer.
"""
import os
from pathlib import Path

from django.core.management import call_command
from django.core.management.base import BaseCommand
from dotenv import load_dotenv


class Command(BaseCommand):
    help = "Debug install: loads .env and runs init_platform with env variables"

    def add_arguments(self, parser):
        parser.add_argument("--env_path", type=str, default=".env",
                            help="Path to the .env file")

    def handle(self, *args, **options):
        load_dotenv(dotenv_path=Path(options["env_path"]).resolve())
        call_command("init_platform",
                     admin_password=os.environ.get("ADMIN_PASSWORD", "admin"))
        self.stdout.write(self.style.SUCCESS("install_debug completed successfully."))
