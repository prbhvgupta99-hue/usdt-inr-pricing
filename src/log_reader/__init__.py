"""Log file reader module."""

import json
import os
from pathlib import Path
from typing import Any


class LogReader:
    """Read and parse log files."""

    def read_file(self, path: str) -> list[dict[str, Any]]:
        """Read a single log file.

        Args:
            path: Path to the log file.

        Returns:
            List of parsed log entries.

        Raises:
            FileNotFoundError: If the file does not exist.
        """
        if not os.path.exists(path):
            raise FileNotFoundError(f"Log file not found: {path}")

        with open(path, "r", encoding="utf-8") as f:
            lines = f.readlines()

        return self.parse_lines(lines)

    def read_directory(self, path: str) -> list[dict[str, Any]]:
        """Read all log files from a directory.

        Args:
            path: Path to the directory.

        Returns:
            List of parsed log entries from all files.
        """
        dir_path = Path(path)

        if not dir_path.is_dir():
            raise NotADirectoryError(f"Directory not found: {path}")

        all_entries = []

        for file_path in sorted(dir_path.glob("*.log")):
            entries = self.read_file(str(file_path))
            all_entries.extend(entries)

        return all_entries

    def parse_lines(self, lines: list[str]) -> list[dict[str, Any]]:
        """Parse log lines into structured data.

        Args:
            lines: List of log lines.

        Returns:
            List of parsed log entries.
        """
        entries = []

        for line in lines:
            line = line.strip()
            if not line:
                continue

            # Try JSON first
            try:
                entry = json.loads(line)
                entries.append(entry)
            except json.JSONDecodeError:
                # Fall back to plain text
                entries.append({"raw": line})

        return entries
