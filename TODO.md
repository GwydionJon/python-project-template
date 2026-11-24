# TODO

## Project setup (do on first start)

### Template configuration
- Ask the user for the project name: `[PROJECT_NAME]`, `[PROJECT_DESCRIPTION]`, `[GITHUB_USERNAME]`
- Ask for author name and email: `PLACEHOLDER_AUTHOR`, `placeholder@example.com`
- Replace `PLACEHOLDER` in `src/PLACEHOLDER/` with the actual package name
- Replace `PLACEHOLDER` in `tests/test_PLACEHOLDER.py`

### Dependencies and tooling
- Review and update dependencies in `pyproject.toml` and `environment.yml`
- Remove `dev` optional dependencies if not needed (license-checker, bandit, safety, detect-secrets)

### Secret detection baseline (one-time, on first start)
1. Ensure the `dev` extra is installed: `pip install -e .[tests,docs,dev]`
2. Create the baseline: `detect-secrets scan > .secrets.baseline`
3. Review each flagged item: `detect-secrets audit .secrets.baseline` (mark `is_secret: true` or `false`)
4. Commit the baseline together with `.pre-commit-config.yaml`
5. **Windows note:** the baseline must be saved as UTF-8 or `detect-secrets audit` will reject it

### Configuration cleanup
- Remove or update `CLAUDE.md` section 2.6 (hardware safety) if not needed
- Update `doc/conf.py` with proper project name and copyright
- Update `LICENSE.md` with correct year and author

### GitHub Pages setup
- Go to Settings > Pages > Build and deployment > Source
- Select "GitHub Actions" as the source
- Documentation will auto-deploy on main branch pushes

## After first setup
- Install pre-commit hooks: `pre-commit install`
- Run initial checks: `pre-commit run --all-files`
- Run tests: `pytest`
- Build docs: `cd doc && make html`
