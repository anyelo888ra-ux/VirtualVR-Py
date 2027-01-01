# Early Access and Release Policy

VirtualVR-Py uses two release tracks:

- **Business Early Access:** receives experimental features first and helps validate them.
- **Personal Stable:** receives features after they pass testing and stabilization.

## Promotion path
1. Experimental: internal development and opt-in testing.
2. Beta: Business testers evaluate behavior and report issues.
3. Release Candidate: compatibility, regression, and documentation checks.
4. Stable: approved functionality becomes available to Personal and Business.

Business users can use stable releases too. Early access is opt-in and must be clearly labelled. Personal users are not intentionally given known security defects or critical regressions.

## Quality gates
- Automated tests pass on the declared platform matrix.
- Known limitations and breaking changes are documented.
- Security-sensitive changes receive additional review.
- No feature is described as OpenXR/game compatible without reproducible validation.
- Telemetry and diagnostic uploads are opt-in, with secrets and personal data excluded.

Linux is initially planned for Business Server only. macOS remains planned and unconfirmed.
