# Repository audit

**Repository:** \`babatundeawo/globalwarming\`  
**Reviewed:** 31 December 2026  
**Scope:** static-site build, GitHub Actions, class check-in pipeline, public dashboard, interactive JavaScript and project documentation.

## Executive summary

The project has a useful static-site architecture: Python-generated HTML, vanilla JavaScript, CSS, GitHub Pages and a progressive web app service worker. A framework migration is not required for the issues identified in this review.

The highest-priority finding was that the public class dashboard was publishing student names, class codes, progress records and links to individual GitHub Issues in \`roster-data.json\`. GitHub Issues themselves may also be public. The dashboard has therefore been changed to publish aggregate counts only. This does not make the source Issues private; teachers must still use repository access controls and avoid collecting sensitive information in issue bodies.

## Findings and actions

| Priority | Finding | Action |
|---|---|---|
| High | Public dashboard exposed learner-level details from check-in issues. | Replaced the public roster payload with aggregate-only metrics and updated dashboard rendering. |
| High | Check-in form included an optional free-text note and class field without a sufficiently prominent warning about public issue visibility. | Updated the generated page privacy notice to warn against personal or sensitive information. |
| Medium | Roster builder swallowed GitHub API HTTP errors and could publish a misleading partial/empty summary. | Changed the builder to fail closed on API and pagination errors. |
| Medium | Roster builder documentation described a different workflow and suggested the JSON was committed back to the repository. | Corrected the generated dashboard explanation to reference the deploy workflow and its build artifact behavior. |
| Medium | Aggregate generation had no automated unit coverage. | Added tests for parsing, deduplication, empty results and privacy of the output payload. |
| Medium | Existing site checker focuses on broken local references and CSP hashes; it is not a full accessibility or scientific-content validator. | Documented this limitation and retained the current checker as a build gate. |

## Architecture review

- **Build:** \`build.py\` generates the HTML pages and supporting PWA metadata.
- **Frontend:** plain JavaScript modules and CSS; no runtime framework is necessary for the current feature set.
- **Hosting:** GitHub Pages deployment workflow.
- **Class check-ins:** browser-generated GitHub Issue links; a GitHub Actions build reads issues and generates an aggregate JSON file for the deployed site.
- **Offline:** service worker and web manifest provide install/offline behavior.
- **Security:** Content Security Policy hashes are generated and checked by \`scripts/check_site.py\`; CodeQL scans JavaScript and Python.

## Important residual risks

1. **Public source Issues:** Aggregate-only JSON does not remove personal information from GitHub Issues. A public repository exposes issue titles and bodies. For minors or sensitive classroom data, use a private repository with appropriately restricted access or a properly secured school-managed service. Do not put sensitive notes into public issue submissions.
2. **No identity verification:** The static check-in flow does not authenticate the learner. A submitted name or progress value is self-reported.
3. **No full accessibility audit:** Automated structural checks do not replace keyboard, screen-reader, contrast and real-device testing.
4. **Scientific claims need periodic source review:** Historical values, annual rankings, simulator assumptions and dataset baselines should be checked against the cited source and observation period before each annual content refresh.
5. **External data dependencies:** Live weather and climate feeds can be unavailable, delayed or change response formats. The site should retain clear source dates and fallback messaging.

## Recommended next steps

- Decide whether the source GitHub Issues should remain public. If individual submissions need confidentiality, move that workflow to a private, access-controlled system before collecting identifiable student information.
- Add browser-based accessibility and responsive-device checks to the release process.
- Review scientific statistics and source dates annually, keeping baselines explicit (for example, 1901–2000 versus 1951–1980).
- Consider a school-managed form/backend only if private learner-level reporting is required.
