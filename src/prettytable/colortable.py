from __future__ import annotations

from .prettytable import PrettyTable

TYPE_CHECKING = False
if TYPE_CHECKING:
    from collections.abc import Sequence
    from typing import ClassVar, Final

try:
    from colorama import init

    init()
except ImportError:
    pass


RESET_CODE: Final = "\x1b[0m"


class Theme:
    default_color: Final[str]
    vertical_char: Final[str]
    vertical_color: Final[str]
    horizontal_char: Final[str]
    horizontal_color: Final[str]
    junction_char: Final[str]
    junction_color: Final[str]
    header_color: Final[str]

    def __init__(
        self,
        default_color: str = "",
        vertical_char: str = "|",
        vertical_color: str = "",
        horizontal_char: str = "-",
        horizontal_color: str = "",
        junction_char: str = "+",
        junction_color: str = "",
        header_color: str = "",
    ) -> None:
        self.default_color = Theme.format_code(default_color)
        self.vertical_char = vertical_char
        self.vertical_color = Theme.format_code(vertical_color)
        self.horizontal_char = horizontal_char
        self.horizontal_color = Theme.format_code(horizontal_color)
        self.junction_char = junction_char
        self.junction_color = Theme.format_code(junction_color)
        self.header_color = Theme.format_code(header_color)

    @staticmethod
    def format_code(s: str) -> str:
        """Takes string and intelligently puts it into an ANSI escape sequence"""
        if s.strip() == "":
            return ""
        elif s.startswith("\x1b["):
            return s
        else:
            return f"\x1b[{s}m"


class Themes:
    DEFAULT: ClassVar[Theme] = Theme()
    DYSLEXIA_FRIENDLY: ClassVar[Theme] = Theme(
        default_color="38;5;223",
        vertical_color="38;5;22",
        horizontal_color="38;5;22",
        junction_color="38;5;58",
        header_color="38;5;223;1",
    )
    EARTH: ClassVar[Theme] = Theme(
        default_color="33",
        vertical_color="38;5;94",
        horizontal_color="38;5;22",
        junction_color="38;5;130",
        header_color="33;1",
    )
    GLARE_REDUCTION: ClassVar[Theme] = Theme(
        default_color="38;5;252",
        vertical_color="38;5;240",
        horizontal_color="38;5;240",
        junction_color="38;5;246",
        header_color="38;5;252;1",
    )
    HIGH_CONTRAST: ClassVar[Theme] = Theme(
        default_color="97",
        vertical_color="91",
        horizontal_color="94",
        junction_color="93",
        header_color="97;1",
    )
    LAVENDER: ClassVar[Theme] = Theme(
        default_color="38;5;183",
        vertical_color="35",
        horizontal_color="38;5;147",
        junction_color="38;5;219",
        header_color="38;5;183;1",
    )
    OCEAN: ClassVar[Theme] = Theme(
        default_color="96",
        vertical_color="34",
        horizontal_color="34",
        junction_color="36",
        header_color="96;1",
    )
    OCEAN_DEEP: ClassVar[Theme] = Theme(
        default_color="96",
        vertical_color="34",
        horizontal_color="36",
        junction_color="94",
        header_color="96;1",
    )
    PASTEL: ClassVar[Theme] = Theme(
        default_color="38;5;223",
        vertical_color="38;5;152",
        horizontal_color="38;5;187",
        junction_color="38;5;157",
        header_color="38;5;223;1",
    )


class ColorTable(PrettyTable):
    def __init__(self, field_names: Sequence[str] | None = None, **kwargs) -> None:
        super().__init__(field_names=field_names, **kwargs)
        # TODO: Validate option

        self.theme = kwargs.get("theme") or Themes.DEFAULT

    @property
    def theme(self) -> Theme:
        return self._theme

    @theme.setter
    def theme(self, value: Theme) -> None:
        self._theme = value
        self.update_theme()

    def _build_themed_char(
        self, char: str, char_color: str, trailing_color: str
    ) -> str:
        """Build a themed character with color codes.

        Arguments:
            char: The character to color
            char_color: ANSI color code for the character
            trailing_color: ANSI color code to apply after the character
        """
        return char_color + char + trailing_color + RESET_CODE

    def update_theme(self) -> None:
        theme = self._theme

        self._vertical_char = (
            theme.vertical_color
            + theme.vertical_char
            + RESET_CODE
            + theme.default_color
        )

        self._horizontal_char = (
            theme.horizontal_color
            + theme.horizontal_char
            + RESET_CODE
            + theme.default_color
        )

        self._junction_char = self._build_themed_char(
            theme.junction_char, theme.junction_color, theme.default_color
        )

    def _format_header_field(self, field: str) -> str:
        """Format a header field name with theme header color applied.

        Applies the header_style transformation from the parent class, then
        wraps the result in the theme's header color if one is set.
        """
        fieldname = super()._format_header_field(field)
        if self._theme.header_color:
            return self._theme.header_color + fieldname + RESET_CODE + self._theme.default_color
        return fieldname

    def get_string(self, **kwargs) -> str:
        return super().get_string(**kwargs) + RESET_CODE
