from ...types.platform import Platform
from ..base.ytdlp import YtMp4VideoParseResult, YtParser


class TwitchParse(YtParser):
    __platform__ = Platform.TWITCH
    __supported_type__ = ["视频"]
    __match__ = (
        r"^(https?://)?(?:(?:www|m)\.)?"
        r"(?:twitch\.tv/(?:videos/\d+|[^/\s]+/clip/[a-zA-Z0-9_-]+)|clips\.twitch\.tv/[a-zA-Z0-9_-]+)"
    )

    @property
    def _video_parse_result_type(self) -> type[YtMp4VideoParseResult]:
        return YtMp4VideoParseResult


__all__ = ["TwitchParse"]
