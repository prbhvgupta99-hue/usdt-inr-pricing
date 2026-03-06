"""Tests for log_reader module."""

import pytest

from src.log_reader import LogReader


class TestLogReader:
    """Test cases for LogReader class."""

    def test_read_file_json(self, tmp_path):
        """Test reading a JSON log file."""
        log_file = tmp_path / "test.log"
        log_file.write_text('{"level": "INFO", "message": "test"}\n')

        reader = LogReader()
        entries = reader.read_file(str(log_file))

        assert len(entries) == 1
        assert entries[0]["level"] == "INFO"
        assert entries[0]["message"] == "test"

    def test_read_file_plain_text(self, tmp_path):
        """Test reading a plain text log file."""
        log_file = tmp_path / "test.log"
        log_file.write_text("INFO: This is a test log\n")

        reader = LogReader()
        entries = reader.read_file(str(log_file))

        assert len(entries) == 1
        assert entries[0]["raw"] == "INFO: This is a test log"

    def test_read_file_not_found(self):
        """Test handling of missing file."""
        reader = LogReader()

        with pytest.raises(FileNotFoundError):
            reader.read_file("/nonexistent/file.log")

    def test_read_directory(self, tmp_path):
        """Test reading all log files from a directory."""
        log_file1 = tmp_path / "test1.log"
        log_file1.write_text('{"level": "INFO", "message": "test1"}\n')

        log_file2 = tmp_path / "test2.log"
        log_file2.write_text('{"level": "ERROR", "message": "test2"}\n')

        reader = LogReader()
        entries = reader.read_directory(str(tmp_path))

        assert len(entries) == 2

    def test_read_directory_not_found(self):
        """Test handling of missing directory."""
        reader = LogReader()

        with pytest.raises(NotADirectoryError):
            reader.read_directory("/nonexistent/directory")

    def test_parse_lines_empty(self):
        """Test parsing empty lines."""
        reader = LogReader()
        entries = reader.parse_lines([])

        assert entries == []

    def test_parse_lines_mixed(self, tmp_path):
        """Test parsing mixed JSON and plain text."""
        log_file = tmp_path / "test.log"
        log_file.write_text(
            '{"level": "INFO", "message": "json"}\n'
            "Plain text line\n"
            '{"level": "ERROR", "message": "another json"}\n'
        )

        reader = LogReader()
        entries = reader.read_file(str(log_file))

        assert len(entries) == 3
        assert entries[0]["level"] == "INFO"
        assert entries[1]["raw"] == "Plain text line"
        assert entries[2]["level"] == "ERROR"
