"""Дымовые тесты декораторов."""

import unittest
from contextlib import redirect_stdout
from io import StringIO
from recipecli.decorators import count_calls, log_calls, retry


class TestDecorators(unittest.TestCase):

    def test_count_calls(self) -> None:
        @count_calls
        def greet():
            return "Hello!"

        greet()
        greet()

        self.assertEqual(2, greet.call_count)

    def test_log_calls(self) -> None:
        output = StringIO()

        @log_calls
        def add(a, b):
            return a + b

        with redirect_stdout(output):
            result = add(2, 3)

        output_text = output.getvalue()

        self.assertEqual(5, result)
        self.assertIn("[LOG] Вызов 'add'", output_text)
        self.assertIn("[LOG] Результат: 5", output_text)

    def test_retry(self) -> None:
        calls = []

        @retry(times=3)
        def unstable():
            calls.append(1)

            if len(calls) < 3:
                raise ValueError("Temporary error")

            return "Success"

        result = unstable()

        self.assertEqual("Success", result)
        self.assertEqual(3, len(calls))