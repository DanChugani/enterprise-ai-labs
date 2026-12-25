# OCR token budget

Independent Python experiments using fictional planetarium notices. All examples and test data are synthetic. No client data, production integrations or model credentials are required.

A fictional planetarium opens for previews before a new show begins. Render the same announcement as ordinary text, one word per line and simulated character spacing.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python budget.py --copies 10000 --rate 3
python -m unittest -v
```

Python 3.11+. The first run downloads the tokenizer vocabulary. Text stays local.

| Layout | o200k_base tokens | Relative size |
|---|---:|---:|
| Original | 18 | 1.00× |
| Line breaks | 22 | 1.22× |
| Character spacing | 62 | 3.44× |

Try `--encoding cl100k_base` to compare vocabularies. The rate is an illustrative price per million input tokens. One notice cannot predict costs across a collection of scans. Measure representative samples and verify that cleanup preserves facts.
