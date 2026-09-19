"""Tests for the command-line interface."""

from copyist.cli import build_parser, main


def test_parser_uses_project_name() -> None:
    assert build_parser().prog == "copyist"


def test_main_accepts_an_empty_argument_list() -> None:
    main([])
