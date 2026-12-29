from ...types.platform import Platform
from ..base.ytdlp import YtMp4VideoParseResult, YtParser


class RedditParse(YtParser):
    __platform__ = Platform.REDDIT
    __supported_type__ = ["视频"]
    __match__ = (
        r"^(https?://)?(?:(?:www|old|new|m)\.)?"
        r"(?:reddit\.com/(?:r/[^/\s]+/(?:comments|s)/|video/)|(?:v\.)?redd\.it/[a-zA-Z0-9]+)"
    )
    __redirect_keywords__ = ["redd.it", "/s/"]
    __cookie_domain__ = "reddit.com"

    @property
    def _video_parse_result_type(self) -> type[YtMp4VideoParseResult]:
        return YtMp4VideoParseResult


__all__ = ["RedditParse"]
