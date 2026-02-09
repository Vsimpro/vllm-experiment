# VulnLLM-R Experiment
Quick demo of static analysis tool that scans Git repositories for potential code vulnerabilities using VulnLLM-R.

## Overview
Python-based command-line tool. Will clone a target Git repository, iterate through it's files, and analyze them using VulnLLM-R. The script will try to flag files that may contain vulnerabilities, writing results down if a vulnerability is found.

## How to run

Install requirements:
`pip install -r requirements.txt`

Run the tool by providing a Git repository URL and the target programming language:

```sh
python3 main.py https://github.com/example/repo python
```

Or scan specific filetypes:
```sh
python3 main.py https://github.com/example/repo python -f .py

or

python3 main.py https://github.com/example/repo python --filetype .py
```
### Output

Repositories are cloned into `./cache/`, and detected issues are written to `./results/`

Each flagged file generates a corresponding result_<filename>.txt. Files with no detected vulnerabilities are silently skipped.


## TODO:
- Instead of using the API, use the actual model locally.
- Better file structure for the results
- Make sure that the prompts are relayed to the API correctly. As it stands, it seems prompts are injected into the API as {CODE_SNIPPETS}. 
- Test more repos :)