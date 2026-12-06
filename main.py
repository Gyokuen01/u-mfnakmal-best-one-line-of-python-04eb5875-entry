"""Entry program for make.fun: Best One Line of Python.

Writes the competition entry — one line of Python that turns CSV on
stdin into a GitHub-flavoured Markdown table — to /output/entry.txt.
The program is deterministic: every run writes the same text.
"""

import os

ENTRY = r"""print('\n'.join(['| '+' | '.join(r[0])+' |','|'+'---|'*len(r[0])]+['| '+' | '.join(x)+' |' for x in r[1:]]) if (r:=list(__import__('csv').reader(__import__('sys').stdin))) else 'Paste CSV on stdin, get a Markdown table.')"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
