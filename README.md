# oai_codex

This repository contains a lightweight utility called **ocmd** for querying OpenAI's API from the command line.

## Building the image

```
docker build -t ocmd .
```

## Example alias (Windows)

```
doskey ocmd=docker run --rm -e OPENAI_API_KEY=%OPENAI_API_KEY% -v %TEMP%:/tmp ocmd $*
```

Use `ocmd reset` to clear conversation memory.
