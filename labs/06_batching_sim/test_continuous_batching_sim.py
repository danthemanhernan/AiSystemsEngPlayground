"""Deterministic admission-boundary checks; no timing assertions."""
import unittest

from continuous_batching_sim import Request, make_trace, simulate


class AdmissionTests(unittest.TestCase):
    def test_unlimited_preserves_baseline(self):
        result = simulate(make_trace())
        self.assertEqual((result['completed'], result['rejected'], result['ticks']), (40, 0, 123))
        self.assertEqual(result['p95_latency'], 85)

    def test_zero_waiting_slots_still_admits_directly(self):
        trace = [Request(0, 0, 2), Request(1, 0, 1), Request(2, 2, 1)]
        result = simulate(trace, max_batch=1, max_queue=0)
        self.assertEqual(result['finished_ids'], [0, 2])
        self.assertEqual(result['rejected_ids'], [1])
        self.assertEqual(result['peak_queue'], 0)

    def test_bounded_fifo_and_complete_accounting(self):
        trace = [Request(i, 0, 2) for i in range(4)]
        result = simulate(trace, max_batch=1, max_queue=1)
        self.assertEqual(result['finished_ids'], [0, 1])
        self.assertEqual(result['rejected_ids'], [2, 3])
        self.assertEqual(result['max_queue_wait'], 2)
        self.assertEqual(result['oldest_queue_age'], 2)
        self.assertEqual(result['peak_queue'], 1)
        self.assertEqual(trace[0].remaining_tokens, 2)

    def test_invalid_capacity_and_empty_trace(self):
        for kwargs in ({'max_batch': 0}, {'max_queue': -1}):
            with self.assertRaises(ValueError):
                simulate([], **kwargs)
        self.assertEqual(simulate([])['completed'], 0)

    def test_srpt_preempts_and_preserves_remaining_work(self):
        trace = [Request(0, 0, 10), Request(1, 1, 1)]
        fifo = simulate(trace, max_batch=1, max_queue=1, policy='fifo')
        srpt = simulate(trace, max_batch=1, max_queue=1, policy='srpt')
        self.assertEqual(fifo['completion_times'], {0: 10, 1: 11})
        self.assertEqual(srpt['completion_times'], {1: 2, 0: 11})
        self.assertLess(srpt['mean_latency'], fifo['mean_latency'])

    def test_srpt_accounts_for_all_requests_and_respects_capacity(self):
        trace = make_trace()
        for limit in (None, 0, 8):
            result = simulate(trace, max_batch=8, max_queue=limit, policy='srpt')
            finished, rejected = set(result['finished_ids']), set(result['rejected_ids'])
            self.assertFalse(finished & rejected)
            self.assertEqual(finished | rejected, {r.id for r in trace})
            if limit is not None:
                self.assertLessEqual(result['peak_queue'], limit)
        with self.assertRaises(ValueError):
            simulate(trace, policy='unknown')


if __name__ == '__main__':
    unittest.main()
