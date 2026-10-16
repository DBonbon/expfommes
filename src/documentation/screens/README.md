# Guide screenshots

Pictures in the Administrator Guide are generated, not taken by hand.

| Part | File | Runs where |
|---|---|---|
| What to show | `shots.yaml` (accounts, scenes, shots) | — |
| Demo content | `manage.py seed_guide_scenes <scene>` | python container, local only |
| Pictures | `capture.py` → `../static/documentation/screens/<id>.png` | WSL, outside Docker |
| Use in a guide | `![Alt text](shot:<id>)` | any guide Markdown or guidance, e.g. `getting_started/*.md` |
| Check | `manage.py build_admin_guide --check` (step "Screenshots") | container, CI |

Pictures are committed and deploy with the code as static files (WhiteNoise),
so production needs no upload step. To change a picture: edit its entry,
rerun `capture.py <id>`, commit the PNG. Its name stays, so every guide using
it updates.

`local/` (git-ignored) holds the generated passwords of the guide accounts and
the page ids of the last scene built. The guide accounts and their pages exist
on the local site only; `seed_guide_scenes` refuses to run when DEBUG is off.

One-time setup in WSL (from the repository root):

    python3 -m venv ~/.venvs/guide-capture
    ~/.venvs/guide-capture/bin/pip install -r src/documentation/screens/requirements-capture.txt
    ~/.venvs/guide-capture/bin/python -m playwright install --with-deps chromium
