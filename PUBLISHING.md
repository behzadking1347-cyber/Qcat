# Publishing Qcat to PyPI

This guide describes the recommended release process for Qcat. The repository now includes a GitHub Actions workflow at `.github/workflows/publish.yml`. The workflow builds and tests the package whenever a tag beginning with `v` is pushed, then publishes the distribution to PyPI through Trusted Publishing.

## Configure PyPI Trusted Publishing

Trusted Publishing uses GitHub Actions OpenID Connect credentials instead of a long-lived PyPI API token. The publisher must be configured once in PyPI before the workflow can publish.

1. Create or confirm the Qcat project on [PyPI](https://pypi.org/).
2. Open the project settings and select **Publishing** or **Trusted Publishers**.
3. Add a GitHub Actions publisher with these values:
   - Owner: `behzadking1347-cyber`
   - Repository: `Qcat`
   - Workflow filename: `publish.yml`
   - Environment name: `pypi`
4. Create the GitHub environment named `pypi` under repository settings. Add required reviewers if you want a manual approval before production releases.
5. Do not create a `PYPI_API_TOKEN` secret for this workflow. The workflow obtains a short-lived credential through OIDC.

The values must match the repository owner, repository name, workflow filename, and environment name exactly. PyPI will reject an OIDC identity that does not match the configured publisher.

For the official explanation of this mechanism, see [PyPI Trusted Publishers](https://docs.pypi.org/trusted-publishers/) and the [Python Packaging User Guide](https://packaging.python.org/guides/publishing-package-distribution-releases-using-github-actions-ci-cd-workflows/).

## Prepare a release

Update the version in `pyproject.toml`. PyPI does not accept the same version twice. Update the project documentation when the public API changes, then run the local checks:

```bash
python -m pip install -e ".[dev]"
python -m pytest -q
python -m build
python -m twine check dist/*
```

The build must produce both a source distribution and a wheel in `dist/`.

## Publish a release

Commit and push the version change first. Then create and push a matching tag:

```bash
git add .
git commit -m "Prepare release 0.3.0"
git push origin main

git tag v0.3.0
git push origin v0.3.0
```

GitHub Actions will run the `build` job, execute the tests, build the distributions, validate their metadata, and upload them as an artifact. The `publish` job will then download the artifact and publish it to PyPI. Monitor the run under the repository's **Actions** tab.

After the workflow succeeds, users can install Qcat with:

```bash
python -m pip install qcat
```

To install the exact release:

```bash
python -m pip install qcat==0.3.0
```

## Test the release on TestPyPI

TestPyPI is a separate package index. If you use it, create a separate Trusted Publisher for the `testpypi` environment and add a second workflow job with:

```yaml
permissions:
  id-token: write

steps:
  - uses: pypa/gh-action-pypi-publish@release/v1
    with:
      repository-url: https://test.pypi.org/legacy/
```

For local testing, the official guidance recommends installing runtime dependencies separately from PyPI and using `--no-deps` when installing the test package from TestPyPI:

```bash
python -m pip install numpy pandas pygame
python -m pip install --index-url https://test.pypi.org/simple/ --no-deps qcat
```

See [Using TestPyPI](https://packaging.python.org/guides/using-testpypi/) for the security considerations of mixing package indexes.

## Manual fallback

A manual upload is possible with a PyPI API token:

```bash
python -m pip install --upgrade build twine
rm -rf build dist src/*.egg-info
python -m build
python -m twine check dist/*
python -m twine upload dist/*
```

Prefer Trusted Publishing for GitHub Actions. If an API token is used manually, keep it outside the repository and revoke it immediately if it is exposed.
