import re

from ...types.platform import Platform
from ..base.ytdlp import YtMp4VideoParseResult, YtParser, YtVideoParseResult

_DZEN_SHORTS_RE = re.compile(
    r"^https?://(?:(?:www|m)\.)?(?:dzen\.ru|zen\.yandex\.(?:ru|com))/shorts/([a-zA-Z0-9_-]+)",
    re.IGNORECASE,
)


class DzenParse(YtParser):
    __platform__ = Platform.DZEN
    __supported_type__ = ["视频"]
    __match__ = (
        r"^(https?://)?(?:(?:www|m)\.)?(?:dzen\.ru|zen\.yandex\.(?:ru|com))/"
        r"(?:video/watch/|shorts/|embed/)[a-zA-Z0-9_-]+"
    )
    __cookie_domain__ = "dzen.ru"

    @staticmethod
    def normalize_url(url: str) -> str:
        """yt-dlp 会将 dzen.ru/shorts/<id> 误匹配为频道页，归一化为 /video/watch/<id>"""
        return _DZEN_SHORTS_RE.sub(r"https://dzen.ru/video/watch/\1", url)

    async def _do_parse(self, raw_url: str) -> YtVideoParseResult:
        return await super()._do_parse(self.normalize_url(raw_url))

    @property
    def _video_parse_result_type(self) -> type[YtMp4VideoParseResult]:
        return YtMp4VideoParseResult


__all__ = ["DzenParse"]
