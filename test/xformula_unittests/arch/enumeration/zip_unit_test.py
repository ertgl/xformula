from xformula.arch.enumeration import Zip
from xformula_unittests.abc import UnitTest

__all__ = [
    "ZipUnitTest",
]


class ZipUnitTest(UnitTest):
    def test__split_elements_first(self) -> None:
        separators, elements = Zip.split(iter("a+b-c"))
        self.assertEqual(list(elements), ["a", "b", "c"])
        self.assertEqual(list(separators), ["+", "-"])

    def test__split_interleaved(self) -> None:
        separators, elements = Zip.split(iter("+a-b*c"), Zip.SeparatorPlacement.LEFT)
        separators = iter(separators)
        self.assertEqual(next(separators), "+")
        self.assertEqual(next(separators), "-")
        self.assertEqual(list(elements), ["a", "b", "c"])
        self.assertEqual(list(separators), ["*"])
