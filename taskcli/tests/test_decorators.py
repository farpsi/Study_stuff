import unittest
from playlistcli.decorators import log_calls, count_calls, retry

class TestLogCalls(unittest.TestCase):
    def test_returns_result(self):
         @log_calls
         def add(a,b):
              return a+b
         self.assertEqual(add(2,3),5)

class TestCountCalls(unittest.TestCase):
    def test_count_calls(self):
        @count_calls
        def f():
            return 1
        f(); f(); f()
        self.assertEqual(f.call_count, 3)
    
    def test_zero_initially(self):
        @count_calls
        def f():
            return 1
        self.assertEqual(f.call_count, 0)

class TestRetry(unittest.TestCase):
    def test_succeds_first_try(self):
        calls = {'n':0}

        @retry(times=3)
        def ok():
            calls['n']+=1
            return 'ok'

        self.assertEqual(ok(),'ok')
        self.assertEqual(calls['n'], 1)

    def test_retries_success(self):
        calls = {'n':0}

        @retry(times = 3)
        def flaky():
            calls['n']+=1
            if calls['n'] < 3:
                raise ConnectionError('network')
            return 'done'

        self.assertEqual(flaky(),'done')
        self.assertEqual(calls['n'],3)

    def test_raises_after_all_attemps(self):
        calls = {'n': 0}

        @retry(times=2)
        def always_fail():
            calls['n']+=1
            raise ValueError('nope')

        with self.assertRaises(ValueError):
            always_fail()
        self.assertEqual(calls['n'],2)


