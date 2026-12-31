# Implementation notes

## Changes in this release

- Changed \`scripts/build_roster.py\` to parse check-ins in memory and write aggregate metrics only.
- Removed learner names, class codes, lesson lists, personal notes and issue URLs from the generated public JSON.
- Changed the public class dashboard to render aggregate participation metrics only.
- Made roster refresh fail on API errors or a pagination safety-limit breach instead of publishing partial totals.
- Added atomic JSON replacement so an interrupted write cannot leave a truncated output file.
- Added unit tests for issue parsing, ignored pull requests, learner deduplication, empty summaries and output privacy.
- Updated the check-in privacy wording and dashboard explanation in the generated page source.
- Added audit and release documentation.

## Data contract

The version 2 public summary contains:
- \`schema_version\`
- \`generated_at\`
- \`repo\`
- \`total_checkins\`
- \`total_students\`
- \`average_progress\`
- \`completed_students\`

No learner identifiers or per-learner records are written to the public JSON.

## Validation

Run locally with Python 3.12:

\`\`\`bash
python3 -m unittest discover -s tests -v
python3 build.py
python3 scripts/check_site.py
\`\`\`

The build workflow also runs the unit tests before the site checker.

## Limitations

This change protects the deployed dashboard payload, not the GitHub Issues that are the source of check-ins. Public repository Issues remain public. Do not collect sensitive student information there.


## Climate learning expansion

- Reworked the Data Explorer to distinguish the WMO January–September 2026 pre-industrial anomaly from the NOAA 1901–2000 annual temperature series.
- Added dated WMO 2026 indicators for atmospheric CO2, ocean heat, sea level and polar sea ice, with links to primary sources.
- Added Nigeria Climate Watch with NiMet 2025 observations, a sourced selected-city heat chart, World Bank climate context and practical adaptation ideas.
- Added six student investigations, three team design projects, submission structure and assessment rubrics in the STEM Lab.
- STEM Lab task completion uses browser localStorage only; it does not submit student data.
- Added country charts for 2025 per-capita territorial fossil/industrial CO2 and renewable electricity shares, with clear scope caveats.
- Added responsive design tokens, PWA shortcuts, and an automatically generated app-shell cache that includes every generated page and JavaScript file.
- Added content-contract tests and `docs/CLIMATE_DATA.md` to preserve source, period, units and baseline information.

