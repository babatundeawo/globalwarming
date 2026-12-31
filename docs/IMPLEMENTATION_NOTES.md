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
