from __future__ import annotations

import zlib
from pathlib import Path

project = "test"
extensions = ["sphinxcontrib_django.roles"]

inventory = (
    b"# Sphinx inventory version 2\n"
    b"# Project: Django\n"
    b"# Version: 6.2\n"
    b"# The remainder of this file is compressed using zlib.\n"
)
inventory += zlib.compress(
    b"collectstatic std:cli 1 ref/contrib/staticfiles/#cli-$ -\n"
)
(Path(__file__).parent / "objects.inv").write_bytes(inventory)

intersphinx_mapping = {
    "django": ("https://docs.djangoproject.com/en/6.2/", "objects.inv")
}
