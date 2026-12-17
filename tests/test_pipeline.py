"""Дымовые тесты конвейера"""

import unittest
from recipecli.pipeline import CookingPipeline
from recipecli.factories import (create_slicer,
                                     create_marinator,
                                     create_heater)


class TestPipeline(unittest.TestCase):

    def test_process(self) -> None:
        slicer = create_slicer(5.5)
        marinator = create_marinator('ketchup')
        heater = create_heater(5)
        operations = CookingPipeline([slicer, marinator, heater])

        ingredients = operations.process(['carrot', 'potato'])

        self.assertEqual(ingredients,
                         ['carrot_sliced_5.5mm_in_ketchup_heated_5C',
                          'potato_sliced_5.5mm_in_ketchup_heated_5C'])

    def test_len(self) -> None:
        slicer = create_slicer(5.5)
        marinator = create_marinator('ketchup')
        heater = create_heater(5)
        operations = CookingPipeline([slicer, marinator, heater])
        self.assertEqual(len(operations), 3)

    def test_iter(self) -> None:
        slicer = create_slicer(5.5)
        marinator = create_marinator('ketchup')
        heater = create_heater(5)
        pipeline = CookingPipeline([slicer, marinator, heater])
        operations = [slicer, marinator, heater]
        self.assertEqual(operations, list(iter(pipeline)))
