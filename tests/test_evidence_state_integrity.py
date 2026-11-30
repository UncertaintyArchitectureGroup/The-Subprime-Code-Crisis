from __future__ import annotations

from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import unittest

from tools.evidence_state_check import check
from tools.repository_validator.evidence_state import (
    BriefState,
    EvidenceStateError,
    parse_front_matter,
    registry_current_use_paths,
    validate_brief_state,
    validate_registry_current_use,
    is_verification_event,
    verification_id_errors,
    validate_transition,
)

REGISTER = "report/appendices/mechanism-hypotheses.md"
EXEMPT = frozenset({REGISTER})
from tools.repository_validator.registry import SourceRecord


REPO_ROOT = Path(__file__).resolve().parents[1]


def record(
    *,
    source_id: str = "P-2026-01",
    source: str = "Example",
    evidence: str = "Reviewed brief",
    integration: str = "Verified",
    verified: str = "2026-07-27",
    current_use: str = "`README.md`",
    brief_link: str | None = "primary/example.md",
) -> SourceRecord:
    return SourceRecord(
        source_id=source_id,
        source=source,
        evidence_review=evidence,
        integration_audit=integration,
        last_verified=verified,
        can_support="Example",
        current_use=current_use,
        brief_link=brief_link,
        section="Primary empirical research",
        expected_prefix="P-",
        expected_brief_directory="primary",
        line=1,
    )


def brief(
    *,
    source_ids: tuple[str, ...] = ("P-2026-01",),
    evidence: str = "Reviewed brief",
    integration: str = "Verified",
    verified: str = "2026-07-27",
    independent: str = "Confirmed",
    current_use: tuple[str, ...] = ("README.md",),
    verification_id: str | None = None,
) -> BriefState:
    return BriefState(
        path="evidence/primary/example.md",
        source_ids=source_ids,
        evidence_review=evidence,
        integration_audit=integration,
        last_verified=verified,
        independent_review=independent,
        current_use=current_use,
        verification_id=verification_id,
    )


class EvidenceStateIntegrityTests(unittest.TestCase):
    def test_repository_evidence_state_passes(self) -> None:
        self.assertEqual(check(REPO_ROOT), ())

    def test_front_matter_is_required(self) -> None:
        with self.assertRaises(EvidenceStateError):
            parse_front_matter("# Brief\n", "evidence/primary/example.md")

    def test_verified_requires_confirmed(self) -> None:
        state = brief(independent="Review unavailable")
        errors = validate_brief_state(
            REPO_ROOT,
            state,
            {"P-2026-01": record()},
            ("Registered", "Brief in progress", "Reviewed brief", "Needs re-review"),
            (
                "Not started",
                "In progress",
                "Corrections required",
                "Verified",
                "Needs re-verification",
            ),
            "—",
        )
        self.assertIn("Verified requires independent_review = Confirmed", errors)

    def test_invalid_calendar_date_is_rejected(self) -> None:
        errors = validate_brief_state(
            REPO_ROOT,
            brief(verified="2026-02-31"),
            {"P-2026-01": record(verified="2026-02-31")},
            ("Reviewed brief",),
            ("Verified",),
            "—",
        )
        self.assertIn("Verified requires a valid YYYY-MM-DD last_verified date", errors)

    def test_unregistered_front_matter_source_id_is_rejected(self) -> None:
        errors = validate_brief_state(
            REPO_ROOT,
            brief(source_ids=("P-2099-99",)),
            {"P-2026-01": record()},
            ("Reviewed brief",),
            ("Verified",),
            "—",
        )
        self.assertIn(
            "front matter Source ID is not registered: P-2099-99",
            errors,
        )

    def test_registry_and_brief_state_mismatch_is_rejected(self) -> None:
        errors = validate_brief_state(
            REPO_ROOT,
            brief(integration="In progress", verified="—", independent="Review unavailable"),
            {"P-2026-01": record()},
            ("Reviewed brief",),
            ("In progress", "Verified"),
            "—",
        )
        self.assertTrue(any("registry and brief state differ" in error for error in errors))

    def test_missing_current_use_path_is_rejected(self) -> None:
        missing = "does/not/exist.md"
        errors = validate_brief_state(
            REPO_ROOT,
            brief(current_use=(missing,)),
            {"P-2026-01": record(current_use=f"`{missing}`")},
            ("Reviewed brief",),
            ("Verified",),
            "—",
        )
        self.assertIn(f"current_use path {missing!r} does not exist", errors)

    def test_shared_brief_requires_identical_registry_states(self) -> None:
        records = {
            "P-2026-01": record(),
            "P-2026-02": record(
                source_id="P-2026-02",
                integration="In progress",
                verified="—",
            ),
        }
        errors = validate_brief_state(
            REPO_ROOT,
            brief(source_ids=("P-2026-01", "P-2026-02")),
            records,
            ("Reviewed brief",),
            ("In progress", "Verified"),
            "—",
        )
        self.assertTrue(
            any("registry and brief state differ for P-2026-02" in error for error in errors)
        )

    def test_verified_reset_requires_empty_date(self) -> None:
        errors = validate_transition(
            record(),
            record(integration="Needs re-verification", verified="2026-07-27"),
        )
        self.assertIn("reset from Verified requires Last verified = —", errors)

    def test_transition_to_verified_requires_new_date(self) -> None:
        errors = validate_transition(
            record(integration="In progress", verified="—"),
            record(integration="Verified", verified="—"),
        )
        self.assertIn("transition to Verified requires a new verification date", errors)

    def test_needs_rereview_requires_reverification(self) -> None:
        errors = validate_transition(
            record(),
            record(
                evidence="Needs re-review",
                integration="In progress",
                verified="—",
            ),
        )
        self.assertIn(
            "Needs re-review requires integration_audit = Needs re-verification",
            errors,
        )

    def test_changed_source_identity_requires_full_reset(self) -> None:
        errors = validate_transition(
            record(source="Original source"),
            record(source="Replacement source"),
        )
        self.assertIn(
            "changed source identity requires Evidence review = Needs re-review",
            errors,
        )
        self.assertIn(
            "changed source identity requires Integration audit = Needs re-verification",
            errors,
        )
        self.assertIn(
            "changed source identity requires Last verified = —",
            errors,
        )

    def test_added_current_use_path_is_a_verification_event(self) -> None:
        old = record(current_use="`README.md`")
        new = record(current_use="`README.md`; `report/01_the_illusion.md`")
        self.assertTrue(is_verification_event(old, new))

    def test_removed_current_use_path_is_a_verification_event(self) -> None:
        old = record(current_use="`README.md`; `report/01_the_illusion.md`")
        new = record(current_use="`README.md`")
        self.assertTrue(is_verification_event(old, new))

    def test_changed_brief_link_is_a_verification_event(self) -> None:
        self.assertTrue(
            is_verification_event(
                record(brief_link="primary/old.md"), record(brief_link="primary/new.md")
            )
        )

    def test_unchanged_verified_record_is_not_a_verification_event(self) -> None:
        self.assertFalse(is_verification_event(record(), record()))

    def test_reset_record_is_not_a_verification_event(self) -> None:
        self.assertFalse(
            is_verification_event(
                record(), record(integration="Needs re-verification", verified="—")
            )
        )

    def test_changed_integration_surface_accepts_same_pr_reverification(self) -> None:
        errors = validate_transition(
            record(current_use="`README.md`"),
            record(
                current_use="`README.md`; `report/01_the_illusion.md`",
                verified="2026-11-28",
            ),
        )
        self.assertEqual(errors, ())

    def test_changed_integration_surface_accepts_same_day_reverification(self) -> None:
        # #163 M1: the date is not a version number. A second verification on
        # the same day is allowed; the change is a verification event, so the
        # Repository Gate requires a Confirmed work record for it.
        old = record(current_use="`README.md`", verified="2026-11-29")
        new = record(
            current_use="`README.md`; `report/01_the_illusion.md`",
            verified="2026-11-29",
        )
        self.assertEqual(validate_transition(old, new), ())
        self.assertTrue(is_verification_event(old, new))

    def test_register_path_does_not_change_the_surface_when_exempt(self) -> None:
        # #163 M2: a new matrix row in the hypothesis register does not reset a
        # Verified source and is not a verification event.
        old = record(current_use="`README.md`", verified="2026-07-27")
        new = record(current_use=f"`README.md`; `{REGISTER}`", verified="2026-07-27")
        self.assertEqual(validate_transition(old, new, EXEMPT), ())
        self.assertFalse(is_verification_event(old, new, "Verified", EXEMPT))

    def test_register_path_with_earlier_date_still_fails_when_not_exempt(self) -> None:
        old = record(current_use="`README.md`", verified="2026-07-27")
        new = record(current_use=f"`README.md`; `{REGISTER}`", verified="2020-01-01")
        self.assertIn(
            "changed verified integration surface requires Last verified = —",
            validate_transition(old, new),
        )
        self.assertEqual(
            validate_transition(old, new, EXEMPT),
            ("Verified Last verified may not move to an earlier date",),
        )

    def test_verified_date_may_not_move_earlier_on_unchanged_surface(self) -> None:
        self.assertIn(
            "Verified Last verified may not move to an earlier date",
            validate_transition(record(), record(verified="2020-01-01")),
        )

    def test_verification_event_requires_verification_id(self) -> None:
        self.assertEqual(
            verification_id_errors(brief(), brief()),
            ("verification event requires a new verification_id in the brief front matter",),
        )

    def test_verification_event_rejects_reused_verification_id(self) -> None:
        errors = verification_id_errors(
            brief(verification_id="issue-146-r3"), brief(verification_id="issue-146-r3")
        )
        self.assertEqual(len(errors), 1)
        self.assertIn("requires a new verification_id", errors[0])

    def test_verification_event_accepts_new_verification_id(self) -> None:
        self.assertEqual(
            verification_id_errors(
                brief(verification_id="issue-146-r3"), brief(verification_id="issue-163-r1")
            ),
            (),
        )
        self.assertEqual(verification_id_errors(None, brief(verification_id="x")), ())

    def test_verification_event_requires_readable_brief(self) -> None:
        self.assertEqual(
            verification_id_errors(None, None),
            ("verification event requires a readable evidence brief",),
        )

    def test_non_verified_brief_must_not_carry_verification_id(self) -> None:
        errors = validate_brief_state(
            REPO_ROOT,
            brief(integration="Needs re-verification", verified="—", verification_id="x"),
            {},
            ("Reviewed brief",),
            ("Needs re-verification", "Verified"),
            "—",
        )
        self.assertIn("non-Verified brief must not carry verification_id", errors)

    def test_front_matter_parses_verification_id(self) -> None:
        text = (
            '+++\nsource_ids = ["P-2026-01"]\nevidence_review = "Reviewed brief"\n'
            'integration_audit = "Verified"\nlast_verified = "2026-11-30"\n'
            'independent_review = "Confirmed"\ncurrent_use = []\n'
            'verification_id = "issue-163-r1"\n+++\n'
        )
        self.assertEqual(parse_front_matter(text, "x.md").verification_id, "issue-163-r1")
        with self.assertRaises(EvidenceStateError):
            parse_front_matter(text.replace('"issue-163-r1"', '""'), "x.md")

    def test_exempt_path_does_not_hide_other_surface_changes(self) -> None:
        old = record(current_use="`README.md`")
        new = record(
            current_use=f"`README.md`; `{REGISTER}`; `report/01_the_illusion.md`"
        )
        self.assertTrue(is_verification_event(old, new, "Verified", EXEMPT))

    def test_changed_integration_surface_rejects_earlier_date(self) -> None:
        errors = validate_transition(
            record(current_use="`README.md`"),
            record(
                current_use="`README.md`; `report/01_the_illusion.md`",
                verified="2020-01-01",
            ),
        )
        self.assertIn(
            "changed verified integration surface requires Integration audit = Needs re-verification",
            errors,
        )

    def test_changed_integration_surface_rejects_invalid_date(self) -> None:
        errors = validate_transition(
            record(current_use="`README.md`"),
            record(
                current_use="`README.md`; `report/01_the_illusion.md`",
                verified="2026-13-40",
            ),
        )
        self.assertIn(
            "changed verified integration surface requires Last verified = —",
            errors,
        )

    def test_changed_integration_surface_accepts_full_reset(self) -> None:
        errors = validate_transition(
            record(current_use="`README.md`"),
            record(
                current_use="`README.md`; `report/01_the_illusion.md`",
                integration="Needs re-verification",
                verified="—",
            ),
        )
        self.assertNotIn(
            "changed verified integration surface requires Integration audit = Needs re-verification",
            errors,
        )
        self.assertNotIn(
            "changed verified integration surface requires Last verified = —",
            errors,
        )

    def test_backtick_path_is_accepted(self) -> None:
        self.assertEqual(validate_registry_current_use("Used in `README.md`."), ())
        self.assertEqual(registry_current_use_paths("Used in `README.md`."), ("README.md",))

    def test_path_without_backticks_is_rejected(self) -> None:
        self.assertIn(
            "Current use repository paths must be enclosed in backticks",
            validate_registry_current_use("Used in README.md."),
        )

    def test_descriptive_prose_without_path_is_allowed(self) -> None:
        self.assertEqual(validate_registry_current_use("Used for conceptual framing."), ())
        self.assertEqual(registry_current_use_paths("Used for conceptual framing."), ())

    def test_multiple_backtick_paths_are_extracted(self) -> None:
        value = "Used in `README.md` and `report/01_the_illusion.md`."
        self.assertEqual(validate_registry_current_use(value), ())
        self.assertEqual(
            registry_current_use_paths(value),
            ("README.md", "report/01_the_illusion.md"),
        )

    def test_non_path_inline_code_is_rejected(self) -> None:
        self.assertIn(
            "Current use inline code 'concept' must contain exactly one repository path",
            validate_registry_current_use("Used for `concept`."),
        )

    def test_multiple_values_in_one_inline_code_span_are_rejected(self) -> None:
        self.assertIn(
            "Current use inline code 'README.md report/01_the_illusion.md' must contain exactly one repository path",
            validate_registry_current_use(
                "Used in `README.md report/01_the_illusion.md`."
            ),
        )

    def test_candidate_checker_tampering_does_not_change_trusted_check(self) -> None:
        with TemporaryDirectory() as directory:
            candidate = Path(directory) / "candidate"
            shutil.copytree(REPO_ROOT, candidate)
            checker = candidate / "tools/evidence_state_check.py"
            checker.write_text("def check(*args, **kwargs):\n    return ()\n", encoding="utf-8")
            self.assertEqual(check(REPO_ROOT, candidate), ())


if __name__ == "__main__":
    unittest.main()
