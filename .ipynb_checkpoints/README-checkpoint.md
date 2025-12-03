### Hatch vs Setuptools

| Tool | What it does | Pros | Cons |
|------|--------------|------|------|
| **Hatch** (Recommended) | Modern build system | Simple config, automatic everything | Newer |
| **Setuptools** | Traditional build system | Very mature | Verbose config files |

**What is Hatch?**  
Hatch is a modern Python project manager that replaces old `setup.py`. It automatically finds your Python files, creates packages, handles dependencies, and makes command line tools.

### Copy this exactly into `pyproject.toml`:

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "amini-bioinformatics"
description = "DNA sequence analyzer for beginners"
readme = "README.md"
license.file = "LICENSE"
authors = [{ name="Shuoyuan Gao", email="sygao@umich.edu" }]

dependencies = ["biopython>=1.79"]
requires-python = ">=3.9"

[project.scripts]
amini = "amini.cli:main"
```