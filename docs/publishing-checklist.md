# Publishing Checklist

Use this before calling the public repo ready for broader sharing.

## Required

1. Choose a license.
   A public repo without a license is still legally restrictive by default.
2. Create the hosted repo, set the real remote, and push `main`.
3. Verify the install examples in [README.md](../README.md) and [INSTALL.md](../INSTALL.md) point at the live hosted repo.
4. Run `make validate`.
5. Test install and uninstall once from a fresh temp directory.

## Recommended

1. Add a short repo description and topics on the hosting platform.
2. Add a release tag for the first public baseline.
3. Paste the real one-line install command into the repo description or release notes.
4. Decide whether you want issue tracking open immediately or after the first dogfood cycle.

## Nice To Have

1. Add a changelog entry for the first public release.
2. Add contribution guidance if you want outside pull requests.
3. Add a security contact path if you expect private vulnerability reports.
