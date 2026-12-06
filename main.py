"""Entry program for make.fun: Best One Line of Python.

Writes the competition entry — one line of Python that turns CSV on
stdin into a GitHub-flavoured Markdown table — to /output/entry.txt.
The program is deterministic: every run writes the same text.
"""

import os

ENTRY = r"""print('\n'.join(['| '+' | '.join(r[0])+' |','|'+'---|'*len(r[0])]+['| '+' | '.join(x)+' |' for x in r[1:]]) if (r:=list(__import__('csv').reader(__import__('sys').stdin))) else 'Paste CSV on stdin, get a Markdown table.')"""


def main() -> None:
    # Gate check (competition rules): the entry must be exactly one line,
    # 1-500 characters, non-blank, and valid Python before it is written.
    lines = ENTRY.split("\n")
    assert len(lines) == 1, "entry must be exactly one line"
    assert 1 <= len(ENTRY) <= 500, "entry must be 1-500 characters"
    assert ENTRY.strip(), "entry must not be blank"
    compile(ENTRY, "<entry>", "exec")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
