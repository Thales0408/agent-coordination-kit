"""Run with: python3 -m unittest discover -s tests"""
import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import check  # noqa: E402

OWNERS = "business,activity,owner\nacme,contact,outreach-bot\n"
CLAIMS = ("ts_utc,agent,type,business,target,action,note\n"
          "2026-01-05T09:00:00Z,outreach-bot,contact,acme,https://www.lead.example/,intro,synthetic\n")


class CheckTest(unittest.TestCase):
    def run_check(self, *args, claims=CLAIMS):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "owners.csv").write_text(OWNERS)
            Path(d, "claims.csv").write_text(claims)
            with contextlib.redirect_stdout(io.StringIO()):
                return check.main([*args, "--dir", d])

    def test_owner_may_act(self):
        self.assertEqual(self.run_check("outreach-bot", "contact", "acme", "new.example"), 0)

    def test_own_claim_does_not_block(self):
        self.assertEqual(self.run_check("outreach-bot", "contact", "acme", "lead.example"), 0)

    def test_not_owner(self):
        self.assertEqual(self.run_check("research-bot", "contact", "acme", "lead.example"), 2)

    def test_conflict_with_other_agent(self):
        extra = CLAIMS + "2026-01-06T09:00:00Z,other-bot,contact,acme,lead.example,dup,\n"
        self.assertEqual(self.run_check("outreach-bot", "contact", "acme", "lead.example", claims=extra), 1)

    def test_same_target_written_differently(self):
        extra = CLAIMS + "2026-01-06T09:00:00Z,other-bot,contact,acme,HTTPS://Lead.example/?utm=x,dup,\n"
        self.assertEqual(self.run_check("outreach-bot", "contact", "acme", "https://www.lead.example", claims=extra), 1)

    def test_activity_without_owner_is_open(self):
        self.assertEqual(self.run_check("any-bot", "publish", "acme", "pack"), 0)


if __name__ == "__main__":
    unittest.main()
