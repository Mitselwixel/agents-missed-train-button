"""Entry: agents generate screens, but lived experience picks the key button."""

import os

ENTRY = (
    "Humans will ship better everyday apps by late 2027: agents can "
    "generate a hundred screens, but only someone who has missed a train "
    "knows which button must be impossible to miss."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
