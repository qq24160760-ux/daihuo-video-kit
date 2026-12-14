import unittest

from daihuo_video_kit.core import Product, build_sheet, render_markdown, sheet_to_dict


class TestBuildSheet(unittest.TestCase):
    def make_product(self, seconds=30):
        return Product(
            name="厨房油污净",
            points=["一喷一擦", "免拆洗", "不伤手"],
            scene="家庭厨房灶台前",
            audience="经常做饭的家庭主妇",
            seconds=seconds,
        )

    def test_hook_contains_product_and_first_point(self):
        sheet = build_sheet(self.make_product())
        self.assertIn("厨房油污净", sheet.hook)
        self.assertIn("一喷一擦", sheet.hook)

    def test_segments_match_duration(self):
        self.assertEqual(len(build_sheet(self.make_product(15)).segments), 2)
        self.assertEqual(len(build_sheet(self.make_product(30)).segments), 3)
        self.assertEqual(len(build_sheet(self.make_product(60)).segments), 6)

    def test_first_segment_is_hook_last_is_cta(self):
        sheet = build_sheet(self.make_product(60))
        self.assertEqual(sheet.segments[0].role, "钩子")
        self.assertEqual(sheet.segments[-1].role, "行动号召")

    def test_invalid_inputs_raise(self):
        with self.assertRaises(ValueError):
            Product(name="", points=["x"])
        with self.assertRaises(ValueError):
            Product(name="x", points=[])
        with self.assertRaises(ValueError):
            Product(name="x", points=["y"], seconds=20)

    def test_render_and_dict(self):
        sheet = build_sheet(self.make_product())
        md = render_markdown(sheet)
        self.assertIn("厨房油污净 带货视频制作单", md)
        self.assertIn("发布前检查清单", md)
        data = sheet_to_dict(sheet)
        self.assertEqual(data["product"], "厨房油污净")
        self.assertEqual(len(data["segments"]), len(sheet.segments))


if __name__ == "__main__":
    unittest.main()
