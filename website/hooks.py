"""MkDocs hook: ship plain-text copies of templates and examples for download."""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def on_post_build(config, **kwargs):
    dest = Path(config["site_dir"]) / "downloads" / "md"
    dest.mkdir(parents=True, exist_ok=True)
    for pattern in ("03_Markdown_Templates/Markdown_Template_*.md", "07_Examples/files/*.md"):
        for source in ROOT.glob(pattern):
            shutil.copyfile(source, dest / source.name)
