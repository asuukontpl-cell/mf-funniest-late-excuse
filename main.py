"""make.fun entry: the funniest one-sentence excuse for arriving late.

The program writes exactly one excuse to <output dir>/entry.txt and
nothing else. The excuse is a fixed string: deterministic by design, no
network, no randomness, no input read. The output directory is
$MAKEFUN_OUTPUT_DIR, falling back to /output (the grader's container).

The excuse: a cat filed a formal complaint with the succulents, and the
speaker had to mediate before anyone got repotted. Absurd, specific,
and delivered in one tight sentence.
"""

import os

TEXT = "Sorry I'm late — my cat filed a formal complaint with the succulents, and I had to mediate before anyone got repotted."


def validate_entry(text: str) -> str:
    """Return text unchanged, rejecting a blank entry."""
    if not text.strip():
        raise SystemExit("entry text must not be blank")
    return text


def resolve_output_dir() -> str:
    """Return the grader output directory from the environment."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(text: str, output_dir: str) -> str:
    """Write one entry text to entry.txt inside output_dir; return the path."""
    validated = validate_entry(text)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(validated)
    return path


def main() -> None:
    write_entry(TEXT, resolve_output_dir())


if __name__ == "__main__":
    main()
