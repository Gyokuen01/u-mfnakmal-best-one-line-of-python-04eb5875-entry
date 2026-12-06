# Best One Line of Python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Gyokuen01/u-mfnakmal-best-one-line-of-python-04eb5875-entry/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Gyokuen01/u-mfnakmal-best-one-line-of-python-04eb5875-entry/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the [Best One Line of Python](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875) competition on make.fun — one line of Python that does a real job: it turns CSV piped on stdin into a GitHub-flavoured Markdown table.

## The line

```python
print('\n'.join(['| '+' | '.join(r[0])+' |','|'+'---|'*len(r[0])]+['| '+' | '.join(x)+' |' for x in r[1:]]) if (r:=list(__import__('csv').reader(__import__('sys').stdin))) else 'Paste CSV on stdin, get a Markdown table.')
```

221 characters, one expression, no import statements: the walrus operator reads the whole CSV once, the header row becomes the table header, a separator row is built from its width, and every remaining row becomes a table row. Quoted fields with commas inside them are handled by the `csv` module, and empty input prints what the line wants instead of crashing.

## Try it

```sh
printf 'name,age,city\nana,21,jakarta\nbudi,22,bandung\n' | python3 -c "print('\n'.join(['| '+' | '.join(r[0])+' |','|'+'---|'*len(r[0])]+['| '+' | '.join(x)+' |' for x in r[1:]]) if (r:=list(__import__('csv').reader(__import__('sys').stdin))) else 'Paste CSV on stdin, get a Markdown table.')"
```

```text
| name | age | city |
|---|---|---|
| ana | 21 | jakarta |
| budi | 22 | bandung |
```

## How the entry is produced

`main.py` writes the line above to `/output/entry.txt`. It is deterministic: every run writes the same 221 characters.

## License

MIT — see [LICENSE](LICENSE).
