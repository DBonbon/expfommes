# src/documentation/management/commands/block_guide_state.py
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError

from documentation import block_guide
from documentation.block_guide.extract import build_state, dump_state, render_list

EXIT_STALE = 1


class Command(BaseCommand):
    """
    Block Guide facts from the code (Administrator Guide, Block Guide).

        manage.py block_guide_state           # write block_guide/backend-state.json and block-list.md
        manage.py block_guide_state --check   # read-only: are both current?

    backend-state.json: every first-generation block, the page types offering it,
    its fields and limits. block-list.md: the same as a readable review list.
    """

    help = "Extract Block Guide facts (blocks, fields, page types)."

    def add_arguments(self, parser):
        parser.add_argument("--check", action="store_true", help="Read-only: compare with the committed files.")
        parser.add_argument("--app", default="main")
        parser.add_argument("--out-dir", help="Override block_guide/ (tests).")

    def handle(self, *args, **options):
        out_dir = Path(options["out_dir"] or Path(block_guide.__file__).resolve().parent)
        state = build_state(options["app"])
        files = {"backend-state.json": dump_state(state), "block-list.md": render_list(state)}
        if options["check"]:
            stale = [name for name, text in files.items()
                     if not (out_dir / name).exists() or (out_dir / name).read_text(encoding="utf-8") != text]
            if stale:
                raise CommandError(f"Block Guide facts are stale: {', '.join(stale)}. "
                                   "Run block_guide_state and commit.", returncode=EXIT_STALE)
            self.stdout.write(f"Block Guide facts are current ({len(state['blocks'])} blocks).")
            return
        out_dir.mkdir(parents=True, exist_ok=True)
        for name, text in files.items():
            (out_dir / name).write_text(text, encoding="utf-8")
        self.stdout.write(f"Wrote {len(state['blocks'])} blocks to {out_dir}/backend-state.json and block-list.md.")
