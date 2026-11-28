# Testing Flow / Bug Testing

Review [CONTRIBUTING.md](CONTRIBUTING.md) and [STYLE.md](STYLE.md) before submitting changes to this fork.

## Development checks

- Use a separate development installation with the matching game assets; back up persistent data before testing. Do not test destructive scenarios with your main save.
- The inherited tools target Python 2.7. `python2 tools/toolsmenu.py` provides sprite checking, generation and expression test generation; `python2 tools/ghactions.py` runs the standalone sprite check.
- Existing development scripts under `Monika After Story/game/dev/` and fixtures under `testcases/` are available for targeted testing; dev scripts are excluded from the mod package by the inherited build classification.
- For Ren'Py changes, run the appropriate engine lint and exercise changed dialogue or behavior in a development installation when the SDK and assets are available. Report actual checks and limitations in the PR.

## Build and CI status

`.github/workflows/mas_check.yml` is the inherited reference for the original Python 2.7.18 / Ren'Py 6.99.12.4 sprite check, lint and packaging chain. It is not a validated fork CI process. Do not enable or run it as part of infrastructure cleanup. Reproducible builds and CI restoration are separate work.

See the [original MAS testing guide](https://github.com/Monika-After-Story/MonikaModDev/wiki/Testing-Flow-and-Bug-Testing) as an upstream technical reference.
