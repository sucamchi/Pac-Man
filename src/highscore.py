"""Top 10 highscores stored as JSON."""

import json
import sys
from pathlib import Path


class Score:
    """One saved score entry."""

    def __init__(self, name: str, score: int) -> None:
        self.name = name
        self.score = score


class Highscores:
    """Load, add, and save the top scores in JSON."""

    def __init__(self, filename: str) -> None:
        self.filename = filename
        self.entries: list[Score] = []

    def load(self) -> None:
        """Read the highest valid entries from a JSON list."""
        self.entries = []
        try:
            data = json.loads(Path(self.filename).read_text(encoding="utf-8"))
        except FileNotFoundError:
            return
        except (OSError, UnicodeError, json.JSONDecodeError) as error:
            print(f"highscores: cannot read {self.filename}: {error}",
                  file=sys.stderr)
            return
        if not isinstance(data, list):
            print(f"highscores: {self.filename} must contain a list",
                  file=sys.stderr)
            return
        for item in data:
            if (
                not isinstance(item, dict)
                or not isinstance(item.get("name"), str)
                or not 1 <= len(item["name"]) <= 10
                or not all(c.isalnum() or c == " " for c in item["name"])
                or not isinstance(item.get("score"), int)
                or isinstance(item["score"], bool)
                or item["score"] < 0
            ):
                print(f"highscores: invalid entry in {self.filename}",
                      file=sys.stderr)
                continue
            self.entries.append(Score(item["name"], item["score"]))
        self.entries.sort(key=lambda entry: entry.score, reverse=True)
        self.entries = self.entries[:10]

    def add(self, name: str, score: int) -> None:
        """Validate and insert a new score"""
        if (
            not isinstance(name, str)
            or not 1 <= len(name) <= 10
            or not all(char.isalnum() or char == " " for char in name)
            or not isinstance(score, int)
            or isinstance(score, bool)
            or score < 0
        ):
            return
        self.entries.append(Score(name, score))
        self.entries.sort(key=lambda entry: entry.score, reverse=True)
        self.entries = self.entries[:10]

    def save(self) -> None:
        """Write entries to disk"""
        try:
            data = [
                {"name": entry.name, "score": entry.score}
                for entry in self.entries
            ]
            Path(self.filename).write_text(
                json.dumps(data), encoding="utf-8"
            )
        except (OSError, UnicodeError) as error:
            print(f"highscores: cannot write {self.filename}: {error}",
                  file=sys.stderr)
