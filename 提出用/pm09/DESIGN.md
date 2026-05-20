# pm09 DESIGN — Cosmic Data: Pydantic Models & Validation

サブエージェント実装用の仕様書。本書だけで実装着手可。詳細は `pm09.pdf` を参照。

---

## 全体テーマ

**Pydantic 2.x** を用いたデータバリデーション。

1. ex0: `BaseModel` + `Field` の基本制約
2. ex1: `@model_validator(mode="after")` でカスタムビジネスルール
3. ex2: ネストモデル（モデル内に別モデルのリスト）

---

## ディレクトリ構成

```
提出用/pm09/
├── pm09.pdf
├── DESIGN.md
├── ex0/
│   └── space_station.py
├── ex1/
│   └── alien_contact.py
└── ex2/
    └── space_crew.py
```

PDF 明記: 「`Each exercise must be completed in its own directory`」「You need to return only the files requested」 — 余計なファイルは提出しない。

---

## 共通要件

- Python 3.10+ / flake8 / mypy（型注釈必須）
- **Pydantic 2.x（pip install）必須**
- `@validator`（v1）は **非推奨**。`@model_validator(mode="after")` を使うこと
- 仮想環境 + pip 必須

### 仮想環境セットアップ（参考）

```powershell
cd 提出用/pm09
python -m venv .venv
.venv/Scripts/activate
pip install pydantic
```

`.venv/` は `.gitignore` 済みなのでコミット対象外。

### import の慣例

```python
from pydantic import BaseModel, Field, model_validator
from datetime import datetime
from enum import Enum
from typing import Optional
```

---

## Exercise 0: Space Station Data — `ex0/space_station.py`

### `SpaceStation` モデル

| フィールド          | 型        | 制約                          |
|---------------------|-----------|-------------------------------|
| `station_id`        | `str`     | 3-10 文字                     |
| `name`              | `str`     | 1-50 文字                     |
| `crew_size`         | `int`     | 1-20                          |
| `power_level`       | `float`   | 0.0-100.0                     |
| `oxygen_level`      | `float`   | 0.0-100.0                     |
| `last_maintenance`  | `datetime`| そのまま                      |
| `is_operational`    | `bool`    | デフォルト True               |
| `notes`             | `Optional[str]` | max 200 文字、デフォルト None |

```python
class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: Optional[str] = Field(default=None, max_length=200)
```

### `main()` の挙動

1. 正常 SpaceStation を作って表示
2. `crew_size=25` など制約違反で `ValidationError` を発生させ、メッセージ表示

### 期待出力（例）

```
Space Station Data Validation
========================================
Valid station created:
ID: ISS001
Name: International Space Station
Crew: 6 people
Power: 85.5%
Oxygen: 92.3%
Status: Operational
========================================
Expected validation error:
Input should be less than or equal to 20
```

エラーメッセージはそのままダンプして良い（`e.errors()[0]["msg"]` を抽出して表示するとシンプル）。

---

## Exercise 1: Alien Contact Logs — `ex1/alien_contact.py`

### `ContactType` Enum

```python
class ContactType(str, Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"
```

### `AlienContact` モデル

| フィールド            | 型              | 制約                            |
|-----------------------|-----------------|---------------------------------|
| `contact_id`          | `str`           | 5-15 文字                       |
| `timestamp`           | `datetime`      |                                 |
| `location`            | `str`           | 3-100 文字                      |
| `contact_type`        | `ContactType`   |                                 |
| `signal_strength`     | `float`         | 0.0-10.0                        |
| `duration_minutes`    | `int`           | 1-1440                          |
| `witness_count`       | `int`           | 1-100                           |
| `message_received`    | `Optional[str]` | max 500、default None           |
| `is_verified`         | `bool`          | default False                   |

### `@model_validator(mode="after")` カスタムルール

```python
@model_validator(mode="after")
def check_business_rules(self) -> "AlienContact":
    if not self.contact_id.startswith("AC"):
        raise ValueError("Contact ID must start with 'AC'")
    if self.contact_type == ContactType.PHYSICAL and not self.is_verified:
        raise ValueError("Physical contact reports must be verified")
    if self.contact_type == ContactType.TELEPATHIC and self.witness_count < 3:
        raise ValueError("Telepathic contact requires at least 3 witnesses")
    if self.signal_strength > 7.0 and not self.message_received:
        raise ValueError(
            "Strong signals (>7.0) should include received messages"
        )
    return self
```

**重要**: validator は最後に `return self` を返すこと（PDF "Advanced Tip" 明記）。

### 期待出力（例）

```
Alien Contact Log Validation
======================================
Valid contact report:
ID: AC_2024_001
Type: radio
Location: Area 51, Nevada
Signal: 8.5/10
Duration: 45 minutes
Witnesses: 5
Message: 'Greetings from Zeta Reticuli'
======================================
Expected validation error:
Telepathic contact requires at least 3 witnesses
```

---

## Exercise 2: Space Crew Management — `ex2/space_crew.py`

### `Rank` Enum

```python
class Rank(str, Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"
```

### `CrewMember` モデル

| フィールド          | 型     | 制約         |
|---------------------|--------|--------------|
| `member_id`         | `str`  | 3-10 文字    |
| `name`              | `str`  | 2-50 文字    |
| `rank`              | `Rank` |              |
| `age`               | `int`  | 18-80        |
| `specialization`    | `str`  | 3-30 文字    |
| `years_experience`  | `int`  | 0-50         |
| `is_active`         | `bool` | default True |

### `SpaceMission` モデル

| フィールド          | 型                   | 制約 / 注釈 |
|---------------------|----------------------|-----|
| `mission_id`        | `str`                | 5-15 文字、`M` で始まる |
| `mission_name`      | `str`                | 3-100 文字 |
| `destination`       | `str`                | 3-50 文字 |
| `launch_date`       | `datetime`           |     |
| `duration_days`     | `int`                | 1-3650 |
| `crew`              | `list[CrewMember]`   | 1-12 |
| `mission_status`    | `str`                | default `"planned"` |
| `budget_millions`   | `float`              | 1.0-10000.0 |

### `@model_validator(mode="after")` ルール

```python
@model_validator(mode="after")
def check_safety_rules(self) -> "SpaceMission":
    if not self.mission_id.startswith("M"):
        raise ValueError("Mission ID must start with 'M'")
    senior = [c for c in self.crew if c.rank in (Rank.CAPTAIN, Rank.COMMANDER)]
    if not senior:
        raise ValueError("Mission must have at least one Commander or Captain")
    if self.duration_days > 365:
        experienced = [c for c in self.crew if c.years_experience >= 5]
        if len(experienced) < len(self.crew) * 0.5:
            raise ValueError(
                "Long missions (>365 days) need 50% experienced crew (5+ years)"
            )
    if not all(c.is_active for c in self.crew):
        raise ValueError("All crew members must be active")
    return self
```

### 期待出力（例）

```
Space Mission Crew Validation
=========================================
Valid mission created:
Mission: Mars Colony Establishment
ID: M2024_MARS
Destination: Mars
Duration: 900 days
Budget: $2500.0M
Crew size: 3
Crew members:
- Sarah Connor (commander) - Mission Command
- John Smith (lieutenant) - Navigation
- Alice Johnson (officer) - Engineering
=========================================
Expected validation error:
Mission must have at least one Commander or Captain
```

---

## 静的解析

- flake8 79 文字制限
- mypy: Pydantic 2.x の型を活かす。`from pydantic import BaseModel` で十分（v1 系 plugin 不要）
- ValidationError catch は `from pydantic import ValidationError`

---

## ローカル作業用ツール

PDF "Available Tools" に `data_generator.py` / `data_exporter.py` / `generated_data/` が記載されている。これらは リポジトリ root に置かれている `data_generator.tar` / `generator.tar.gz` から取り出せる（`.gitignore` 済み = ローカル作業のみ）。

```powershell
tar -xf ../../data_generator.tar -C ./_tools/
```

ここで取り出した `_tools/` ディレクトリは **コミット対象外**（提出ファイルではない）。

---

## コミット粒度

- ex0 完了 → `pm09 ex0: space_station.py`
- ex1 完了 → `pm09 ex1: alien_contact.py`
- ex2 完了 → `pm09 ex2: space_crew.py`
- pm09 全体完了後に `git push`
- `TESTING_GUIDE.md` への追記必須

### Pydantic インストール手順を TESTING_GUIDE.md に記載

実行前に `pip install pydantic` が必要なことを記載すること。
