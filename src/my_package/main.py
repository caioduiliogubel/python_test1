import argparse
import logging
from collections.abc import Sequence

LOGGER = logging.getLogger(__name__)


def configure_logging(level: str = "INFO") -> None:
    """Configure application logging."""
    logging.basicConfig(
        level=level.upper(),
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )


def build_parser() -> argparse.ArgumentParser:
    """Create the command-line argument parser."""
    parser = argparse.ArgumentParser(
        prog="my-package",
        description="Run the my_package command-line interface.",
    )
    parser.add_argument(
        "--name",
        default="my_package",
        help="Name to include in the greeting.",
    )
    parser.add_argument(
        "--log-level",
        default="INFO",
        choices=["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"],
        help="Logging level for application messages.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> None:
    """Run the application."""
    parser = build_parser()
    args = parser.parse_args(argv)

    configure_logging(args.log_level)
    LOGGER.info("Starting application")

    print(f"Hello from {args.name}.")


if __name__ == "__main__":
    main()
