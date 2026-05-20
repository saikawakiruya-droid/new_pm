# pm07 DESIGN — DataDeck: Abstract Card Architecture

サブエージェント実装用の仕様書。本書だけで実装着手可。詳細は `pm07.pdf` を参照。

---

## 全体テーマ

抽象クラスと継承を組み合わせた **デザインパターン 3 種** の習得。

1. **Abstract Factory** (ex0) — Creature とその進化形をファミリー単位で生成
2. **Capability mixin / 多重継承** (ex1) — 能力（heal / transform）を Creature と独立した抽象として混合
3. **Strategy Pattern** (ex2) — Creature と切り離した戦闘戦略

---

## ディレクトリ構成

```
提出用/pm07/
├── pm07.pdf
├── DESIGN.md            ← 本書
├── battle.py            ← ex0 テストスクリプト（**リポジトリ root に置く** = pm07/ 直下）
├── capacitor.py         ← ex1 テストスクリプト
├── tournament.py        ← ex2 テストスクリプト
├── ex0/
│   ├── __init__.py      ← **必須**。factory のみ公開、Creature 具象は非公開
│   └── （creature + factory 実装ファイル群）
├── ex1/
│   ├── __init__.py      ← 必須。HealingCreatureFactory / TransformCreatureFactory のみ公開
│   └── （ex0 を再利用しつつ拡張）
└── ex2/
    ├── __init__.py      ← 必須。Strategy 群を公開
    └── （Strategy 実装）
```

**注意**: PDF "A `__init__.py` file is **MANDATORY** for each exercise folder. All testing code will be located at the root of the git repository."  
→ `battle.py` / `capacitor.py` / `tournament.py` は `pm07/` 直下に置く（`ex0/` の中ではない）。

---

## 共通要件

- Python 3.10+ / flake8 / mypy（型注釈必須）
- 許可 import: `typing`, `abc`, builtin / 標準型のみ
- 外部ライブラリ禁止
- `eval()` / `exec()` 禁止
- 関数は例外を握って優雅に処理すること

---

## Exercise 0: Creature Factory (`ex0/`)

### 抽象階層

```python
# ex0/creature.py（例）
from abc import ABC, abstractmethod

class Creature(ABC):
    def __init__(self, name: str, type_: str) -> None: ...
    @abstractmethod
    def attack(self) -> str: ...
    def describe(self) -> str:
        return f"{self.name} is a {self.type_} type Creature"

class CreatureFactory(ABC):
    @abstractmethod
    def create_base(self) -> Creature: ...
    @abstractmethod
    def create_evolved(self) -> Creature: ...
```

### 具象クラス（attack 返り値は PDF 例と完全一致させる）

| Creature   | 型表示                  | attack 返り値                          |
|------------|-------------------------|----------------------------------------|
| Flameling  | `Fire`                  | `Flameling uses Ember!`                |
| Pyrodon    | `Fire/Flying`           | `Pyrodon uses Flamethrower!`           |
| Aquabub    | `Water`                 | `Aquabub uses Water Gun!`              |
| Torragon   | `Water`                 | `Torragon uses Hydro Pump!`            |

### Factory

- `FlameFactory.create_base() -> Flameling`, `create_evolved() -> Pyrodon`
- `AquaFactory.create_base() -> Aquabub`, `create_evolved() -> Torragon`

### `ex0/__init__.py` 公開規約

**factory のみ** 公開。Creature 具象は import 経由で取れないこと。

```python
from .factories import FlameFactory, AquaFactory  # noqa: F401
__all__ = ["FlameFactory", "AquaFactory"]
```

### `battle.py` (root) — テストシナリオ

1. `FlameFactory()` と `AquaFactory()` を生成
2. **1 つの関数** で factory を受け取り、base/evolved を作って describe → attack
3. **別の関数** で 2 つの factory を受け取り base 同士を戦わせる

#### 期待出力（完全一致）

```
Testing factory
Flameling is a Fire type Creature
Flameling uses Ember!
Pyrodon is a Fire/Flying type Creature
Pyrodon uses Flamethrower!
Testing factory
Aquabub is a Water type Creature
Aquabub uses Water Gun!
Torragon is a Water type Creature
Torragon uses Hydro Pump!
Testing battle
Flameling is a Fire type Creature
vs.
Aquabub is a Water type Creature
fight!
Flameling uses Ember!
Aquabub uses Water Gun!
```

---

## Exercise 1: Capabilities (`ex1/`)

### 新規 capability 抽象（Creature を継承しないこと）

```python
class HealCapability(ABC):
    @abstractmethod
    def heal(self, target: str | None = None) -> str: ...

class TransformCapability(ABC):
    transformed: bool   # state 持つ
    @abstractmethod
    def transform(self) -> str: ...
    @abstractmethod
    def revert(self) -> str: ...
```

`TransformCapability` の状態は `attack` 実装に影響する（transform 後は強化された attack を返す）。

### 具象 Creature（多重継承）

| クラス     | ベース継承             | type 表示          | 内容 |
|------------|------------------------|--------------------|------|
| Sproutling | Creature, HealCapability  | `Grass`           | base healing |
| Bloomelle  | Creature, HealCapability  | `Grass/Fairy`     | evolved healing |
| Shiftling  | Creature, TransformCapability | `Normal`      | base transform |
| Morphagon  | Creature, TransformCapability | `Normal/Dragon` | evolved transform |

### Factory（ex0 の `CreatureFactory` を継承）

- `HealingCreatureFactory.create_base() -> Sproutling`, `create_evolved() -> Bloomelle`
- `TransformCreatureFactory.create_base() -> Shiftling`, `create_evolved() -> Morphagon`

### `ex1/__init__.py`

```python
from .factories import HealingCreatureFactory, TransformCreatureFactory
__all__ = ["HealingCreatureFactory", "TransformCreatureFactory"]
```

ex0 から `ex0.FlameFactory` などを再 export する必要はない（ex2 で必要なら個別 import）。

### `capacitor.py` (root) — テストシナリオ

1. `HealingCreatureFactory()` → base / evolved を作って describe → attack → heal
2. `TransformCreatureFactory()` → base / evolved を作って describe → attack → transform → attack → revert

#### 期待出力

```
Testing Creature with healing capability
base:
Sproutling is a Grass type Creature
Sproutling uses Vine Whip!
Sproutling heals itself for a small amount
evolved:
Bloomelle is a Grass/Fairy type Creature
Bloomelle uses Petal Dance!
Bloomelle heals itself and others for a large amount
Testing Creature with transform capability
base:
Shiftling is a Normal type Creature
Shiftling attacks normally.
Shiftling shifts into a sharper form!
Shiftling performs a boosted strike!
Shiftling returns to normal.
evolved:
Morphagon is a Normal/Dragon type Creature
Morphagon attacks normally.
Morphagon morphs into a dragonic battle form!
Morphagon unleashes a devastating morph strike!
Morphagon stabilizes its form.
```

`attack` が transform 状態に応じて表現を変えるのがポイント（"attacks normally." → "performs a boosted strike!"）。

---

## Exercise 2: Abstract Strategy (`ex2/`)

### 戦略抽象

```python
class BattleStrategy(ABC):
    @abstractmethod
    def is_valid(self, creature: Creature) -> bool: ...
    @abstractmethod
    def act(self, creature: Creature) -> None: ...   # 戦闘で実行
```

### 具象 Strategy

| Strategy            | is_valid 条件                              | act の動作 |
|---------------------|--------------------------------------------|--------------|
| NormalStrategy      | 常に True                                   | `attack()` を呼ぶ |
| AggressiveStrategy  | `isinstance(c, TransformCapability)`        | transform → attack → revert |
| DefensiveStrategy   | `isinstance(c, HealCapability)`             | attack → heal |

不正な組み合わせで `act` が呼ばれたら **専用例外** を raise（メッセージは PDF 例参照）:
```
Invalid Creature 'Flameling' for this aggressive strategy
```

### `tournament.py` (root)

- 3 つの factory（pm07/ex0 と ex1 から流用）と 3 つの strategy を作成
- `battle(opponents: list[tuple[CreatureFactory, BattleStrategy]])` を 1 つ定義
  - 全 opponent 同士を 1 回ずつ対戦
  - 無効な組み合わせは catch して `Battle error, aborting tournament: <msg>` と表示してそのトーナメントを中断

#### 期待出力（要点）

```
Tournament 0 (basic)
[ (Flameling+Normal), (Healing+Defensive) ]
*** Tournament ***
2 opponents involved
* Battle *
Flameling is a Fire type Creature
vs.
Sproutling is a Grass type Creature
now fight!
Flameling uses Ember!
Sproutling uses Vine Whip!
Sproutling heals itself for a small amount
Tournament 1 (error)
...
Battle error, aborting tournament: Invalid Creature 'Flameling' for this aggressive strategy
Tournament 2 (multiple)
...
```

3 つのトーナメントを順に流す。1 つ目は basic、2 つ目は意図的にエラー、3 つ目は 3 opponents で組み合わせ全網羅。

---

## 静的解析

- flake8 (79 文字制限) 必須
- mypy 必須。`from abc import ABC, abstractmethod` を使った抽象メソッドは型エラーが出ないように
- `# type: ignore` で握り潰さないこと

---

## コミット粒度（CLAUDE.md 準拠）

- `ex0` 完了 → `pm07 ex0: ft_creature_factory` 形式で 1 コミット
- `ex1` 完了 → `pm07 ex1: ft_capabilities` 形式で 1 コミット
- `ex2` 完了 → `pm07 ex2: ft_abstract_strategy` 形式で 1 コミット
- pm07 全体完了後にのみ `git push`
- `TESTING_GUIDE.md` への追記も忘れずに（各 ex のセクションを pm06 と同じスタイルで）
