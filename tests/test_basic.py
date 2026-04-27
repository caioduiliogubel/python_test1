from my_package import __version__
from my_package.main import build_parser, main


def test_version() -> None:
    assert __version__ == "0.1.0"


def test_main_prints_custom_greeting(capsys) -> None:
    main(["--name", "Codex"])

    captured = capsys.readouterr()
    assert captured.out == "Hello from Codex.\n"


def test_parser_accepts_log_level() -> None:
    args = build_parser().parse_args(["--log-level", "DEBUG"])

    assert args.log_level == "DEBUG"
