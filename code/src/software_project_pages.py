"""Stable public routes for the curated software catalog."""

from __future__ import annotations

import re

from docxology_tools.software_table import software_catalog_fragment

_FRAGMENT = re.compile(r"repo-[a-z0-9_.-]+--[a-z0-9_.-]+")


def software_project_path_from_fragment(fragment: str) -> str:
    """Return the relative project page for a validated software card ID."""
    if not _FRAGMENT.fullmatch(fragment):
        return ""
    return f"software/{fragment.removeprefix('repo-')}.html"


def software_project_path(url: str) -> str:
    """Return the relative project page for a curated GitHub repository URL."""
    return software_project_path_from_fragment(software_catalog_fragment(url))
