# Document Evidence Assistant

Retrieve cited excerpts from local Markdown and text files with BM25 scoring.

## Quick start

Use Python 3.12 from the repository root. The offline demo uses the standard library.

```sh
python app.py
python -m unittest -v
```

Additional example (see prerequisites below):

```sh
python app.py "validation" --folder notes
```

## How it works

Each citation contains filename, paragraph and word offset. Windows of 120 words overlap by 20. Optionally pass --model with an installed Ollama model for a generated draft on localhost.

See [app.py](app.py) for `answer` and [test_app.py](test_app.py) for the 3 tests.

## Reference run

The rollback query retrieves pipeline.md paragraph 2.

## Scope

Sample notes are illustrative. Lexical search misses paraphrases. Drafts may hallucinate. The local model adapter is tested with a mock. Only use trusted documents and local services.
