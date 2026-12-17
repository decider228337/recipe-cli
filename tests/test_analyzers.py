"""Дымовые тесты анализатора"""

import unittest
from recipecli.analyzers import Recipe
from recipecli.factories import create_slicer


class TestAnalyzers(unittest.TestCase):

    def test_len(self) -> None:
        ingredients = Recipe(['carrot', 'potato'])
        self.assertEqual(len(ingredients), 2)

    def test_str(self) -> None:
        ingredients = Recipe(['carrot', 'potato'])

        self.assertEqual("Recipe: ['carrot', 'potato']", str(ingredients))

    def test_history(self) -> None:
        slicer = create_slicer(5.5)
        ingredients = Recipe(['carrot', 'potato'])

        ingredients(slicer)
        self.assertEqual(ingredients.history(), ['slicer'])
