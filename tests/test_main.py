from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.main import badge, main


class DisclosureBadgeMakerTests(unittest.TestCase):
    def test_badge(self):
        b = badge('Flat', ['kitchen.jpg'], True, ['staged furniture'])
        self.assertTrue(b['disclosure_id'])
        self.assertIn('AI', b['label'])
        self.assertFalse(b['requires_review'])

    def test_medium_risk_ai_badge_requires_review(self):
        b = badge('Flat', ['kitchen.jpg'], True, ['staged furniture'], risk='medium')
        self.assertTrue(b['requires_review'])
        self.assertEqual(b['risk'], 'medium')

    def test_batch_jsonl_outputs_csv(self):
        batch = Path('batch-smoke.jsonl')
        batch.write_text('{"title":"Flat","media":["kitchen.jpg"],"ai_used":true,"edits":["virtual staging"],"risk":"high"}\n', encoding='utf-8')
        try:
            from io import StringIO
            old_stdout = sys.stdout
            sys.stdout = StringIO()
            try:
                main(['--batch-jsonl', str(batch), '--format', 'csv'])
                out = sys.stdout.getvalue()
            finally:
                sys.stdout = old_stdout
        finally:
            batch.unlink(missing_ok=True)
        self.assertIn('disclosure_id,title,label,risk,requires_review,media_count,edit_count', out)
        self.assertIn('Flat', out)
        self.assertIn(',high,true,1,1', out)


if __name__ == '__main__':
    unittest.main(verbosity=2)
