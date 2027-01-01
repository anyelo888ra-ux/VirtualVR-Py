# Automatic updates

VirtualVR-Py checks the repository's latest **published stable GitHub release** before starting the local simulator. It does not perform a network check for informational commands such as `info`, `doctor`, `profiles`, or `openxr status`.

When a newer stable release is found, the launcher installs that exact version from PyPI with the active Python interpreter and restarts the CLI. If installation fails, the simulator does not continue with the old version. If GitHub cannot be reached, the check is skipped and the installed version can still run.

## Commands

```bash
virtualvr update check
virtualvr update install
virtualvr update disable
virtualvr update enable
```

- `check` reports the installed version and latest stable GitHub release.
- `install` installs the exact newer release from PyPI, if one exists.
- `disable` turns off automatic checks before simulator launch.
- `enable` restores automatic checks (enabled by default).

The preference is stored in the user's VirtualVR-Py settings file. Set `VIRTUALVR_NO_UPDATE_CHECK=1` for a one-time launch without the pre-launch check, which is useful for offline testing and CI.

Updates are installed through pip; no downloaded release executable is run. The updater does not request administrator privileges, install drivers, change the Windows registry, or switch the active OpenXR runtime.

A release must be published on GitHub and the matching package version must be available on PyPI for automatic installation to succeed.
