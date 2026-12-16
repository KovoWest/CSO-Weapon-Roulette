"""사용자 데이터 경로와 JSON/SQLite 저장소.

수정 영향: 저장 파일명이나 테이블 구조를 바꾸면 기존 사용자 데이터의
호환성이 영향을 받으므로 마이그레이션을 함께 작성해야 한다.
"""

import json
import os
import sqlite3
from datetime import datetime
from pathlib import Path

from models.weapon import Weapon


def app_data_dir() -> Path:
    candidates = [
        Path(os.environ.get("APPDATA", "")) / "CSO Weapon Roulette",
        Path(os.environ.get("LOCALAPPDATA", "")) / "CSO Weapon Roulette",
        Path.cwd() / "data" / "user",
    ]
    for path in candidates:
        try:
            if str(path) not in {".", "CSO Weapon Roulette"}:
                path.mkdir(parents=True, exist_ok=True)
                return path
        except OSError:
            continue
    raise OSError("사용자 데이터 저장 경로를 만들 수 없습니다.")


class DataStore:
    """무기 JSON과 추첨 기록 SQLite를 관리한다."""

    def __init__(self) -> None:
        self.root = app_data_dir()
        self.weapon_file = self.root / "weapons.json"
        self.db_file = self.root / "roulette_history.sqlite3"
        self.participant_file = self.root / "participants.json"
        self._init_database()
        if not self.weapon_file.exists():
            self.save_weapons(self.sample_weapons())

    def _init_database(self) -> None:
        with sqlite3.connect(self.db_file) as conn:
            conn.execute("CREATE TABLE IF NOT EXISTS draws (id INTEGER PRIMARY KEY AUTOINCREMENT, weapon_id TEXT, weapon_name TEXT, category TEXT, drawn_at TEXT)")

    @staticmethod
    def sample_weapons() -> list[Weapon]:
        return [
            Weapon("sample-rifle", "샘플 소총 A", "주무기", "테스트", note="실제 게임 정보가 아닌 개발용 샘플"),
            Weapon("sample-pistol", "샘플 권총 B", "보조무기", "테스트", note="실제 게임 정보가 아닌 개발용 샘플"),
            Weapon("sample-melee", "샘플 근접무기 C", "근접무기", "테스트", note="실제 게임 정보가 아닌 개발용 샘플"),
        ]

    def load_weapons(self) -> list[Weapon]:
        try:
            data = json.loads(self.weapon_file.read_text(encoding="utf-8"))
            return [Weapon.from_dict(item) for item in data]
        except (OSError, ValueError, KeyError, TypeError):
            return self.sample_weapons()

    def save_weapons(self, weapons: list[Weapon]) -> None:
        self.weapon_file.write_text(json.dumps([w.to_dict() for w in weapons], ensure_ascii=False, indent=2), encoding="utf-8")

    def save_draw(self, weapon: Weapon) -> None:
        with sqlite3.connect(self.db_file) as conn:
            conn.execute("INSERT INTO draws (weapon_id, weapon_name, category, drawn_at) VALUES (?, ?, ?, ?)", (weapon.id, weapon.name, weapon.category, datetime.now().isoformat(timespec="seconds")))

    def recent_draws(self, limit: int = 8) -> list[tuple]:
        with sqlite3.connect(self.db_file) as conn:
            return conn.execute("SELECT weapon_name, category, drawn_at FROM draws ORDER BY id DESC LIMIT ?", (limit,)).fetchall()

    def load_participants(self) -> list[str]:
        """참여자 닉네임 목록을 읽는다. 파일이 없거나 손상되면 빈 목록을 반환한다."""
        try:
            data = json.loads(self.participant_file.read_text(encoding="utf-8"))
            return [str(name) for name in data if str(name).strip()]
        except (OSError, ValueError, TypeError):
            return []

    def save_participants(self, participants: list[str]) -> None:
        """참여자 목록을 JSON으로 저장한다."""
        self.participant_file.write_text(json.dumps(participants, ensure_ascii=False, indent=2), encoding="utf-8")

