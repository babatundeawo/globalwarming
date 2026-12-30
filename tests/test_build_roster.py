import json
import os
import tempfile
import unittest
from unittest import mock

from scripts import build_roster


class BuildRosterTests(unittest.TestCase):
    def test_parse_checkin_keeps_only_minimal_fields(self):
        issue = {
            "title": "Check-in: Ada O., 3/8 lessons",
            "body": "**Name:** Ada O.\n**Class:** JSS2\n**Progress:** 3 of 8 lessons\n\n**Note to teacher:** private note",
        }
        parsed = build_roster.parse_checkin(issue)
        self.assertEqual(parsed, {"identity": "ada o.", "progress": 3})
        self.assertNotIn("class_code", parsed)
        self.assertNotIn("note", parsed)

    def test_ignores_pull_requests_and_non_checkins(self):
        self.assertIsNone(build_roster.parse_checkin({"pull_request": {}, "title": "Check-in"}))
        self.assertIsNone(build_roster.parse_checkin({"title": "A normal issue", "body": ""}))

    def test_summary_deduplicates_by_identity_and_keeps_best_progress(self):
        summary = build_roster.summarize_checkins([
            {"identity": "ada o.", "progress": 3},
            {"identity": "ada o.", "progress": 8},
            {"identity": "ben t.", "progress": 4},
        ])
        self.assertEqual(summary, {
            "schema_version": 2,
            "total_checkins": 3,
            "total_students": 2,
            "average_progress": 6.0,
            "completed_students": 1,
        })
        self.assertNotIn("students", summary)
        self.assertNotIn("names", summary)

    def test_empty_summary_is_well_formed(self):
        self.assertEqual(build_roster.summarize_checkins([]), {
            "schema_version": 2,
            "total_checkins": 0,
            "total_students": 0,
            "average_progress": 0,
            "completed_students": 0,
        })

    def test_written_json_contains_aggregates_not_identifiers(self):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "roster-data.json")
            with mock.patch.object(build_roster, "OUT_PATH", path), \
                 mock.patch.object(build_roster, "REPO", "example/classroom"):
                build_roster.write_summary(build_roster.summarize_checkins([
                    {"identity": "ada o.", "progress": 2}
                ]))
            with open(path, encoding="utf-8") as handle:
                output = json.load(handle)
            self.assertEqual(output["total_students"], 1)
            serialized = json.dumps(output).lower()
            self.assertNotIn("ada o.", serialized)
            self.assertFalse(any(key in output for key in ("students", "checkins", "names", "class_codes")))

    def test_rejects_invalid_progress(self):
        issue = {
            "title": "Check-in: Ada",
            "body": "**Name:** Ada\n**Progress:** 99 of 8 lessons",
        }
        self.assertIsNone(build_roster.parse_checkin(issue))


if __name__ == "__main__":
    unittest.main()
