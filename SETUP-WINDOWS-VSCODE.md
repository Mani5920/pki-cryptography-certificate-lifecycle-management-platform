# Windows and VS Code Setup

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python scripts\run_demo.py
python -m unittest discover -s tests -v
```

Upload: `git init`, `git add .`, commit, add GitHub remote and push. Before pushing, confirm no private keys, `.env` or database files are staged.