# Incident Response Plan

## Severity Levels
- **SEV-1**: Production Down / Data Loss.
- **SEV-2**: Critical Feature Broken.
- **SEV-3**: Minor Bug / Workaround available.

## Workflow
1.  **Alert**: Monitoring triggers PagerDuty.
2.  **Ack**: On-call engineer acknowledges within 15 mins (SEV-1).
3.  **War Room**: Zoom link created. Stakeholders joined.
4.  **Mitigation**: Rollback or hotfix.
5.  **Post-Mortem**: RCA document created within 24 hours.
