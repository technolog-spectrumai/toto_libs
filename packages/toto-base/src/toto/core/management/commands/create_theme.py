"""``manage.py create_theme``: a Theme from a font name and a JSON colour map.

Colour keys may use dashes (``accent-1``); they are matched to ColorMix colour
fields after turning dashes into underscores, and unknown keys are ignored.
An existing theme or colour mix of the same name is kept as it is.
"""
import json

from django.core.management.base import BaseCommand

from toto.core.models import ColorMix, Font, Theme


class Command(BaseCommand):
    help = "Create a theme with custom colors and font"

    def add_arguments(self, parser):
        parser.add_argument("--name", type=str, required=True, help="Theme name")
        parser.add_argument("--font", type=str, required=True, help="Font name")
        parser.add_argument("--colors", type=str, required=True,
                            help="JSON string of color definitions")
        parser.add_argument("--header", type=str,
                            help="Optional JSON string for header styles")

    def handle(self, *args, **options):
        name = options["name"]

        font = self.get_font(options["font"])
        if font is None:
            raise RuntimeError(f"Font '{options['font']}' not found.")

        colors = self._parse_json(options["colors"], "--colors")
        if colors is None:
            return

        header = None
        if options.get("header"):
            header = self._parse_json(options["header"], "--header")
            if header is None:
                return

        defaults = {"color_mix": self.get_or_create_color_mix(name, colors), "font": font}
        if header:
            defaults["header"] = header

        _theme, created = Theme.objects.get_or_create(name=name, defaults=defaults)
        status = "Created" if created else "Already exists"
        self.stdout.write(self.style.SUCCESS(f"{status} Theme: {name}"))

    def _parse_json(self, raw, flag):
        """Decoded JSON, or ``None`` after reporting that ``flag`` is invalid."""
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            self.stdout.write(self.style.ERROR(f"Invalid JSON for {flag}"))
            return None

    @staticmethod
    def get_font(name):
        return Font.objects.filter(name=name).first()

    @staticmethod
    def get_or_create_color_mix(name, colors):
        """A ColorMix named ``name`` holding the recognised colours of ``colors``."""
        colour_field_type = type(ColorMix._meta.get_field("accent_1"))
        colour_fields = {f.name for f in ColorMix._meta.fields
                         if isinstance(f, colour_field_type)}
        values = {}
        for key, value in colors.items():
            field_name = key.replace("-", "_")
            if field_name in colour_fields:
                values[field_name] = value
        mix, _created = ColorMix.objects.get_or_create(name=name, defaults=values)
        return mix
