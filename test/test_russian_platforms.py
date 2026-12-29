import unittest
from urllib.parse import parse_qs, urlparse

from parsehub import ParseHub
from parsehub.types import Platform
from parsehub.utils.helpers import SecretCookie


class TestRussianAndExtraPlatforms(unittest.IsolatedAsyncioTestCase):
    def setUp(self) -> None:
        self.ph = ParseHub()

    def test_platform_matching(self) -> None:
        cases = [
            ("https://vk.com/video-123456_789012", Platform.VK),
            ("https://m.vk.com/clip-123456_789012", Platform.VK),
            ("https://vkvideo.ru/video-123456_789012", Platform.VK),
            ("https://vk.ru/video-123456_789012", Platform.VK),
            ("https://vk.com/wall-123456_789?z=video-123456_789012", Platform.VK),
            ("https://vk.com/video_ext.php?oid=-123456&id=789012&hash=abcdef", Platform.VK),
            ("https://rutube.ru/video/0123456789abcdef0123456789abcdef/", Platform.RUTUBE),
            ("https://rutube.ru/video/private/0123456789abcdef0123456789abcdef/?p=secret123", Platform.RUTUBE),
            ("https://rutube.ru/shorts/0123456789abcdef0123456789abcdef/", Platform.RUTUBE),
            ("https://rutube.ru/play/embed/12345678/", Platform.RUTUBE),
            ("https://ok.ru/video/1234567890123", Platform.OK),
            ("https://m.ok.ru/video/1234567890123", Platform.OK),
            ("https://odnoklassniki.ru/videoembed/1234567890123", Platform.OK),
            ("https://dzen.ru/video/watch/65a1b2c3d4e5f60718293a4b", Platform.DZEN),
            ("https://dzen.ru/shorts/65a1b2c3d4e5f60718293a4b", Platform.DZEN),
            ("https://zen.yandex.ru/video/watch/65a1b2c3d4e5f60718293a4b", Platform.DZEN),
            ("https://coub.com/view/3abcde", Platform.COUB),
            ("https://pikabu.ru/story/test_video_post_12345678", Platform.PIKABU),
            ("https://www.reddit.com/r/videos/comments/1abcde/test_post/", Platform.REDDIT),
            ("https://v.redd.it/abc123def", Platform.REDDIT),
            ("https://www.twitch.tv/videos/1234567890", Platform.TWITCH),
            ("https://clips.twitch.tv/FunClipSlug123", Platform.TWITCH),
        ]
        for url, expected in cases:
            with self.subTest(url=url):
                self.assertEqual(self.ph.get_platform(url), expected)

    async def test_vk_and_rutube_preserve_required_query_params(self) -> None:
        vk_raw = await self.ph.get_raw_url("https://vk.com/wall-12_34?utm_source=x&z=video-12_56", clean_all=True)
        self.assertEqual(parse_qs(urlparse(vk_raw).query), {"z": ["video-12_56"]})

        vk_ext = await self.ph.get_raw_url(
            "https://vk.com/video_ext.php?oid=-12&id=56&hash=abc&utm=drop", clean_all=True
        )
        self.assertEqual(parse_qs(urlparse(vk_ext).query), {"oid": ["-12"], "id": ["56"], "hash": ["abc"]})

        rt_priv = await self.ph.get_raw_url(
            "https://rutube.ru/video/private/0123456789abcdef0123456789abcdef/?p=tok123&utm=drop", clean_all=True
        )
        self.assertEqual(parse_qs(urlparse(rt_priv).query), {"p": ["tok123"]})

    def test_cookie_conversion_on_russian_parsers(self) -> None:
        vk_cls = self.ph.get_parser("https://vk.com/video-123_456")
        assert vk_cls is not None
        parser = vk_cls(cookie=SecretCookie("remixsid=abc123"))
        netscape = parser.get_cookie_text()
        assert netscape is not None
        self.assertIn(".vk.com\tTRUE\t/\tFALSE\t0\tremixsid\tabc123", netscape)

    def test_dzen_shorts_normalization(self) -> None:
        dzen_cls = self.ph.get_parser("https://dzen.ru/shorts/679cb93aa82f8274f1e9631c")
        assert dzen_cls is not None
        self.assertEqual(
            dzen_cls.normalize_url("https://dzen.ru/shorts/679cb93aa82f8274f1e9631c"),
            "https://dzen.ru/video/watch/679cb93aa82f8274f1e9631c",
        )
        self.assertEqual(
            dzen_cls.normalize_url("https://m.dzen.ru/shorts/679cb93aa82f8274f1e9631c?from=feed"),
            "https://dzen.ru/video/watch/679cb93aa82f8274f1e9631c?from=feed",
        )
        self.assertEqual(
            dzen_cls.normalize_url("https://dzen.ru/video/watch/679cb93aa82f8274f1e9631c"),
            "https://dzen.ru/video/watch/679cb93aa82f8274f1e9631c",
        )

    def test_get_platforms_includes_russian_platforms(self) -> None:
        ids = {p["id"] for p in self.ph.get_platforms()}
        for pid in ("vk", "rutube", "ok", "dzen", "coub", "pikabu", "reddit", "twitch"):
            self.assertIn(pid, ids)
