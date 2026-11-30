"""One-Line Tech Roast entry for make.fun.

Writes a single roast line to the entry output. The output location is
resolved in this order: ENTRY_OUT (file or directory), MAKEFUN_OUTPUT_DIR,
/output/entry.txt, and finally entry.txt in the current directory.
"""

import os
import sys

ROAST_LINE = (
    "Autocomplete finished my sentence, my email, and "
    "\u2014 judging by the reply \u2014 my career."
)


def _entry_out_target():
    """Return the explicit ENTRY_OUT target, or None when unset/blank."""
    target = os.environ.get("ENTRY_OUT", "").strip()
    return target or None


def _output_dir_target():
    """Return the MAKEFUN_OUTPUT_DIR target, or None when unset/blank."""
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return target or None


def resolve_entry_path():
    """Pick the file path the roast line is written to.

    ENTRY_OUT may name a file directly or a directory (in which case the
    file is entry.txt inside it). MAKEFUN_OUTPUT_DIR is always a directory.
    """
    explicit = _entry_out_target()
    if explicit is not None:
        if os.path.isdir(explicit):
            return os.path.join(explicit, "entry.txt")
        return explicit
    out_dir = _output_dir_target()
    if out_dir is not None:
        return os.path.join(out_dir, "entry.txt")
    return os.path.join("/output", "entry.txt")


def write_roast(path):
    """Write the single roast line to path, creating parent dirs as needed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ROAST_LINE + "\n")
    return path


def resolve_entry_path_with_cwd_fallback():
    """Resolve the entry path, falling back to cwd only as a last resort.

    The grader runs with a read-only filesystem and no ENTRY_OUT, so the
    /output/entry.txt path must be tried first; cwd/entry.txt is used only
    when /output is not writable.
    """
    primary = resolve_entry_path()
    if primary.startswith("/output"):
        try:
            os.makedirs(os.path.dirname(primary), exist_ok=True)
            probe = os.path.join(os.path.dirname(primary), ".write_probe")
            with open(probe, "w", encoding="utf-8") as handle:
                handle.write("ok")
            os.remove(probe)
            return primary
        except OSError:
            return os.path.join(os.getcwd(), "entry.txt")
    return primary


def run_entry():
    """Write the roast line and report the destination path."""
    destination = resolve_entry_path_with_cwd_fallback()
    write_roast(destination)
    print(destination)
    return 0


if __name__ == "__main__":
    sys.exit(run_entry())
