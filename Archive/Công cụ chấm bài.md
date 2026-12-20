# Using online-judge-tools for your CS math problems

## Recommendation

Use [online-judge-tools/oj](https://github.com/online-judge-tools/oj). Its `oj test` command runs programs against input/answer pairs and reports verdicts and elapsed time. It also provides input and answer generation commands. Its main workflow uses standard input and output, so your fixed-file programs need a small adapter. See the [getting-started guide](https://github.com/online-judge-tools/oj/blob/master/docs/getting-started.md).

| Repository | Fit for your work |
| --- | --- |
| [online-judge-tools/oj](https://github.com/online-judge-tools/oj) | Best fit for repeatable command-line tests and CI. |
| [CPH](https://github.com/agrawal-d/cph) | Useful VS Code extension for interactive local testing. Consider it if the editor interface matters most. |
| [testlib](https://github.com/MikeMirzayanov/testlib) | Useful C++ library for generators, validators and custom checkers. |
| [Kattis problemtools](https://github.com/Kattis/problemtools) | Better suited to preparing complete contest problem packages. |

## Try it on Windows

Open the Tasks folder in VS Code. In its PowerShell terminal run

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install online-judge-tools
.\.venv\Scripts\oj.exe --help
```

If installation fails, check the package's [installation instructions](https://github.com/online-judge-tools/oj/blob/master/docs/INSTALL.md). Linux or WSL is an alternative. Check `oj test --help` on your installed version for available options. Memory reporting varies by operating system and is not a guarantee of official contest limits.

## Start with your existing sample

Create the following layout inside Tasks.

```text
MUCGIA.PY                  student program, unchanged
adapter.py                 connects fixed files to standard streams
test/
  sample-1.in              copy of MUCGIA.INP
  sample-1.out             copy of MUCGIA.OUT
```

Save this example as `adapter.py`. The temporary folder prevents one case from overwriting another or your original sample.

```python
from pathlib import Path
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parent
data = sys.stdin.buffer.read()
with tempfile.TemporaryDirectory() as directory:
    work = Path(directory)
    (work / "MUCGIA.INP").write_bytes(data)
    subprocess.run([sys.executable, str(root / "MUCGIA.PY")],
                   cwd=work, check=True, stdout=subprocess.DEVNULL)
    sys.stdout.buffer.write((work / "MUCGIA.OUT").read_bytes())
```

Run

```powershell
.\.venv\Scripts\oj.exe test -c "python adapter.py"
```

The adapter uses the `python` on PATH. If needed, pass the full path to your virtual environment's Python in the command. For C++, compile the student's source first and replace the subprocess command with the absolute path of the compiled executable. For NHATKY, change the adapter's filenames to `NHATKY.INP` and `NHATKI.OUT` and its source to `NHATKY.PY`.

## Add generated cases

Write a problem-specific generator that prints one valid input to standard output and a trusted reference program that reads standard input and prints the answer. The reference can be a simple brute-force implementation for small cases. The tools can save the results with

```powershell
.\.venv\Scripts\oj.exe generate-input "python generator.py"
.\.venv\Scripts\oj.exe generate-output -c "python reference.py"
.\.venv\Scripts\oj.exe test -c "python adapter.py"
```

See the [generation examples](https://github.com/online-judge-tools/oj/blob/master/docs/getting-started.md#generate-test-cases) and `oj generate-input --help` for case-count and seed options. Use reproducible seeds and valid boundary cases. Verify the reference against official samples and the problem statement. The tool cannot infer the correct mathematical answer from a problem name.

For floating-point answers, the documentation describes `oj test -e 1e-6`. For multiple valid answers, use a custom judge with `--judge-command`. Follow the documented argument order for input, actual output and expected output.

## VS Code and GitHub Actions

For VS Code, add a task that runs the same command. This example belongs in the `tasks` array of `.vscode/tasks.json`.

```json
{
  "label": "OJ test MUCGIA",
  "type": "process",
  "command": "${workspaceFolder}/.venv/Scripts/oj.exe",
  "args": ["test", "-c", "python adapter.py"],
  "options": { "cwd": "${workspaceFolder}" },
  "problemMatcher": []
}
```

Use **Terminal → Run Task** to run it. The existing workspace already has tasks and a GitHub workflow from the earlier judge. Keep them until you have tried this approach. Merge the new task into the existing file when ready.

For GitHub Actions, create or update a workflow at the repository root under `.github/workflows/`. Example for this repository's `Giang/Tasks` directory

```yaml
name: OJ practice tests
on: [push, pull_request, workflow_dispatch]
jobs:
  test:
    runs-on: ubuntu-latest
    defaults:
      run:
        working-directory: Giang/Tasks
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      - run: python -m pip install online-judge-tools
      - run: oj test -c "python adapter.py"
```

Commit the adapter and test pairs for this example. Alternatively, generate cases in CI before testing. Pin the installed package version after confirming it works in your environment. For multiple problems, place each adapter and its `test/` folder in a separate directory and run the command from each directory. Avoid leaving both the earlier and replacement workflows enabled once you choose one.

## Scope

This is a documented integration example. It has not been installed or run in this workspace. The existing judge files and workflow remain unchanged. Official IOI judging can include scoring, interactive tasks and stricter resource controls. Use the contest's own rules when interpreting local results.
