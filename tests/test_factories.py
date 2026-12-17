"""Дымовые тесты фабрик"""

import unittest
from recipecli.factories import (
    create_slicer,
    create_marinator,
    create_heater,
    create_pipeline
)

class TestFactories(unittest.TestCase):

    def test_create_slicer(self) -> None:
        slicer = create_slicer(3.5)

        self.assertEqual(slicer(['carrot', 'potato']),
                         ['carrot_sliced_3.5mm', 'potato_sliced_3.5mm'])
    def test_create_marinator(self) -> None:
        marinator = create_marinator('ketchup')

        self.assertEqual(marinator(['carrot', 'potato']),
                         ['carrot_in_ketchup', 'potato_in_ketchup'])

    def test_create_heater(self) -> None:
        heater = create_heater(5)

        self.assertEqual(heater(['carrot', 'potato']),
                         ['carrot_heated_5C', 'potato_heated_5C'])
    def test_create_pipeline(self) -> None:
        pipeline = create_pipeline([create_marinator('ketchup'),
                                    create_heater(5),
                                    create_slicer(3.5)])
        self.assertEqual(pipeline(['carrot', 'potato']),
                            ['carrot_in_ketchup_heated_5C_sliced_3.5mm',
                                   'potato_in_ketchup_heated_5C_sliced_3.5mm'])