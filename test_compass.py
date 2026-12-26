import unittest
from itertools import product
from streamlit.testing.v1 import AppTest
from app import OPTIONS, TRACKS, gaps, rank, roadmaps


class CompassTests(unittest.TestCase):
    def test_all_profiles(self):
        totals = dict.fromkeys(TRACKS, 0)
        for indices in product(range(4), repeat=5):
            answers = [row[i] for row, i in zip(OPTIONS, indices)]
            winners, reasons = rank(answers)
            counts = [indices.count(i) for i in range(4)]
            self.assertEqual([len(reasons[k]) for k in TRACKS], counts)
            self.assertEqual(winners, [k for k, n in zip(TRACKS, counts) if n == max(counts)])
            for track in winners:
                totals[track] += 1
        self.assertEqual(len(set(totals.values())), 1)

    def test_environment(self):
        for label, expected in [('Data and Research', 'Data & AI'), ('Creative Projects', 'Design & Creativity'),
                                ('Business and Management', 'Management & Business')]:
            answers = [row[0] for row in OPTIONS]
            answers[3] = label
            self.assertIn('Work environment · ' + label, rank(answers)[1][expected])

    def test_invalid(self):
        for answers in [[], [None] * 5, ['unknown'] * 5]:
            with self.assertRaises(ValueError):
                rank(answers)

    def test_gaps(self):
        self.assertEqual(gaps('Data & AI', ['Python'])[0], 'NumPy')
        for track in TRACKS:
            self.assertEqual(gaps(track, roadmaps[track]), [])

    def test_submission(self):
        ui = AppTest.from_file('app.py').run(timeout=15)
        ui.button[0].click().run()
        self.assertTrue(ui.error)
        for widget, row in zip(ui.selectbox, OPTIONS):
            widget.select(row[1])
        ui.button[0].click().run()
        self.assertFalse(ui.exception)
        self.assertEqual([i.value for i in ui.info], ['Data & AI'])
        ui.multiselect[0].select('Python').run()
        self.assertEqual(len(ui.success), 1)
        self.assertFalse(ui.exception)

    def test_tie(self):
        ui = AppTest.from_file('app.py').run(timeout=15)
        for widget, row, index in zip(ui.selectbox, OPTIONS, [0, 0, 1, 1, 2]):
            widget.select(row[index])
        ui.button[0].click().run()
        self.assertFalse(ui.exception)
        self.assertEqual(ui.info[0].value, 'Software & Technology · Data & AI')
        self.assertIsNone(ui.selectbox[-1].value)
        self.assertFalse(ui.success)
