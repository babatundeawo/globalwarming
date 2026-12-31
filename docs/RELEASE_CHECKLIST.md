# Release checklist

## Before merge

- [ ] Confirm the pull request targets \`main\`.
- [ ] Run \`python3 -m unittest discover -s tests -v\`.
- [ ] Run \`python3 build.py\`.
- [ ] Run \`python3 scripts/check_site.py\`.
- [ ] Review the generated \`roster-data.json\` schema and confirm it contains aggregate fields only.
- [ ] Confirm the class dashboard does not render learner names, class codes, personal notes or issue links.
- [ ] Review the check-in privacy notice and source repository visibility.
- [ ] Verify every climate figure has a date, unit, source and baseline.
- [ ] Confirm the 2026 WMO partial-year anomaly is not mixed with the NOAA 1901–2000 series.
- [ ] Check Nigeria Climate Watch values against the NiMet 2025 report.
- [ ] Check country-comparison definitions and year labels.
- [ ] Verify STEM Lab completion is local-only and no student information is transmitted.
- [ ] Verify the new pages and JavaScript are included in the generated PWA app shell.
- [ ] Review GitHub Actions results and CodeQL findings.

## After merge

- [ ] Confirm the GitHub Pages deployment succeeds.
- [ ] Open the live class dashboard and verify aggregate metrics or the empty state.
- [ ] Inspect the published \`roster-data.json\` and verify no learner-level fields are present.
- [ ] Confirm the simulator, quiz, Data Explorer, Nigeria Climate Watch, STEM Lab, Global Comparisons and course pages load.
- [ ] Test new pages on narrow mobile and desktop widths, including keyboard navigation.
- [ ] Verify STEM Lab progress persists locally after refresh and remains on the same device.
- [ ] If deployment fails, revert the merge commit and rerun the deployment workflow.

## Privacy reminder

The source GitHub Issues may be public even when the dashboard JSON is aggregate-only. Do not submit confidential student information through a public issue workflow.
