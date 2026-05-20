# pm10 DESIGN — FuncMage: Functional Programming

サブエージェント実装用の仕様書。本書だけで実装着手可。詳細は `pm10.pdf` を参照。

---

## 全体テーマ

**関数型プログラミング** の主要技法を 5 ステップで学ぶ。

| ex  | テーマ                  | 主要概念 |
|-----|-------------------------|----------|
| ex0 | Lambda Sanctum          | `lambda`, `map`, `filter`, `sorted` |
| ex1 | Higher Realm            | 高階関数 (関数を引数 / 返り値) |
| ex2 | Memory Depths           | クロージャ、`nonlocal` |
| ex3 | Ancient Library         | `functools.reduce / partial / lru_cache / singledispatch`, `operator` |
| ex4 | Master's Tower          | デコレータ、`@staticmethod` |

---

## ディレクトリ構成

```
提出用/pm10/
├── pm10.pdf
├── DESIGN.md
├── ex0/lambda_spells.py
├── ex1/higher_magic.py
├── ex2/scope_mysteries.py
├── ex3/functools_artifacts.py
└── ex4/decorator_mastery.py
```

提出ファイル名は **PDF 指定どおり厳密に**。

---

## 共通要件

- Python 3.10+ / flake8 / mypy（型注釈必須）
- 外部ライブラリ禁止
- ファイル I/O 禁止（メモリ内処理のみ）
- `eval()` / `exec()` 禁止
- **`global` 禁止 / `nonlocal` 可** (ex2 で重要)
- `Callable` を使うときは `from collections.abc import Callable` を使うこと（`typing.Callable` ではなく）

### 各 ex で許可される import

| ex  | Allowed |
|-----|---------|
| ex0 | `map`, `filter`, `sorted`, `min`, `max`, `round`, `sum`, `len`（**builtins のみ**、import 不要） |
| ex1 | `callable()`, `Callable` |
| ex2 | `nonlocal` |
| ex3 | `functools`, `operator` |
| ex4 | `functools.wraps`, `staticmethod` |

---

## Exercise 0: Lambda Sanctum — `ex0/lambda_spells.py`

### 制約

「**lambda のみで簡潔な変換を表現**。`def` で名前付き関数を作るのは避ける」

ただしトップレベルの 4 つの関数（`artifact_sorter` 等）は `def` で良い。内部の sort key / filter predicate / map transformer は `lambda` を使うこと。

### 関数シグネチャ

```python
def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    # sorted(artifacts, key=lambda a: a['power'], reverse=True)
    ...

def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    # list(filter(lambda m: m['power'] >= min_power, mages))
    ...

def spell_transformer(spells: list[str]) -> list[str]:
    # list(map(lambda s: f"* {s} *", spells))
    ...

def mage_stats(mages: list[dict]) -> dict:
    # {
    #     "max_power": max(mages, key=lambda m: m['power'])['power'],
    #     "min_power": min(mages, key=lambda m: m['power'])['power'],
    #     "avg_power": round(sum(m['power'] for m in mages) / len(mages), 2),
    # }
    ...
```

### データ形式

- artifact: `{'name': str, 'power': int, 'type': str}`
- mage: `{'name': str, 'power': int, 'element': str}`

### 期待出力例

```
Testing artifact sorter...
Fire Staff (92 power) comes before Crystal Orb (85 power)
Testing spell transformer...
* fireball * * heal * * shield *
```

`mage_stats` の戻り値 dict キー: `max_power`, `min_power`, `avg_power`（avg は round 2 桁）。

---

## Exercise 1: Higher Realm — `ex1/higher_magic.py`

### Spell 型

```python
Spell = Callable[[str, int], str]   # (target, power) -> message
```

サンプル spell:
```python
def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} for {power}"

def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"
```

### 関数シグネチャ

```python
from collections.abc import Callable

def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    """両方の spell を同じ引数で呼んでタプルで返す."""

def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    """power を multiplier 倍してから呼ぶ."""

def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    """condition が True のときだけ spell を呼ぶ. False なら 'Spell fizzled'."""

def spell_sequence(spells: list[Callable]) -> Callable:
    """同じ引数を順に渡し、結果のリストを返す."""
```

### 期待出力（例）

```
Testing spell combiner...
Combined spell result: Fireball hits Dragon, Heals Dragon
Testing power amplifier...
Original: 10, Amplified: 30
```

すべての modifier 関数が動くことをデモすること。

### 注意点

- `Callable` は `collections.abc.Callable`（PDF 明記）
- `callable()` builtin で引数チェックも可（PDF が問いかけ）

---

## Exercise 2: Memory Depths — `ex2/scope_mysteries.py`

### 関数シグネチャ

```python
def mage_counter() -> Callable:
    """呼ぶたびに 1, 2, 3, ... を返すクロージャ. 各 counter は独立."""

def spell_accumulator(initial_power: int) -> Callable:
    """initial_power を初期値、呼ぶたびに add した結果の累計値を返す."""

def enchantment_factory(enchantment_type: str) -> Callable:
    """returns a function(item_name) -> 'enchantment_type item_name'."""

def memory_vault() -> dict[str, Callable]:
    """{'store': lambda k,v, 'recall': lambda k} のクロージャベース KV store."""
```

### 実装ヒント

- `nonlocal` を使って外側変数を更新する
- `global` 使用禁止（PDF 明記）

```python
def mage_counter() -> Callable:
    count = 0
    def increment() -> int:
        nonlocal count
        count += 1
        return count
    return increment
```

### 期待出力例

```
Testing mage counter...
counter_a call 1: 1
counter_a call 2: 2
counter_b call 1: 1
Testing spell accumulator...
Base 100, add 20: 120
Base 100, add 30: 150
Testing enchantment factory...
Flaming Sword
Frozen Shield
Testing memory vault...
Store 'secret' = 42
Recall 'secret': 42
Recall 'unknown': Memory not found
```

---

## Exercise 3: Ancient Library — `ex3/functools_artifacts.py`

### 関数シグネチャ

```python
from collections.abc import Callable
from typing import Any
import functools
import operator

def spell_reducer(spells: list[int], operation: str) -> int:
    """operation in ('add', 'multiply', 'max', 'min')."""

def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    """base(power, element, target) -> str を partial で 3 種に固定して返す."""

@functools.lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    """lru_cache で memoize された fibonacci."""

def spell_dispatcher() -> Callable[[Any], str]:
    """functools.singledispatch で int/str/list を分岐する dispatcher."""
```

### `spell_reducer` の operation 対応

```python
OPS: dict[str, Callable[[int, int], int]] = {
    "add": operator.add,
    "multiply": operator.mul,
    "max": max,
    "min": min,
}
```

空リストの場合は 0 を返す。未知 operation は適切にエラー処理（`ValueError` raise が無難）。

### `partial_enchanter` — 3 種固定

例: `power=50` 固定 + 各 element ("fire", "ice", "lightning") を固定。返り値 dict は spell 名 → Callable のマップ。

### `memoized_fibonacci`

- 通常の再帰実装に `@functools.lru_cache(maxsize=None)` を付ける
- 検証用に `memoized_fibonacci.cache_info()` が使える（PDF 明記）

### `spell_dispatcher`

```python
@functools.singledispatch
def cast(spell: Any) -> str:
    return "Unknown spell type"

@cast.register
def _(spell: int) -> str:
    return f"Damage spell: {spell} damage"

@cast.register
def _(spell: str) -> str:
    return f"Enchantment: {spell}"

@cast.register
def _(spell: list) -> str:
    return f"Multi-cast: {len(spell)} spells"

def spell_dispatcher() -> Callable[[Any], str]:
    return cast
```

### 期待出力例

```
Testing spell reducer...
Sum: 100
Product: 240000
Max: 40
Testing memoized fibonacci...
Fib(0): 0
Fib(1): 1
Fib(10): 55
Fib(15): 610
Testing spell dispatcher...
Damage spell: 42 damage
Enchantment: fireball
Multi-cast: 3 spells
Unknown spell type
```

---

## Exercise 4: Master's Tower — `ex4/decorator_mastery.py`

### 関数 / クラスシグネチャ

```python
from collections.abc import Callable
import functools
import time

def spell_timer(func: Callable) -> Callable:
    """実行時間を測って Casting/Spell completed を表示."""

def power_validator(min_power: int) -> Callable:
    """デコレータファクトリ. 第1引数 power が min_power 未満ならスキップ."""

def retry_spell(max_attempts: int) -> Callable:
    """例外発生時に最大 max_attempts 回までリトライ."""

class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool: ...
    def cast_spell(self, spell_name: str, power: int) -> str: ...  # @power_validator(10) 装飾
```

### `spell_timer`

```python
def spell_timer(func: Callable) -> Callable:
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Casting {func.__name__}...")
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"Spell completed in {elapsed:.3f} seconds")
        return result
    return wrapper
```

### `power_validator(min_power)`

第 1 引数を power と仮定。`functools.wraps` を使う。

```python
def power_validator(min_power: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(power, *args, **kwargs):
            if power < min_power:
                return "Insufficient power for this spell"
            return func(power, *args, **kwargs)
        return wrapper
    return decorator
```

### `retry_spell(max_attempts)`

```python
def retry_spell(max_attempts: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == max_attempts:
                        return f"Spell casting failed after {max_attempts} attempts"
                    print(f"Spell failed, retrying... (attempt {attempt}/{max_attempts})")
            return None
        return wrapper
    return decorator
```

### `MageGuild`

```python
class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        return len(name) >= 3 and all(c.isalpha() or c.isspace() for c in name)

    @power_validator(10)   # ← どう適用するかは PDF 解釈次第
    def cast_spell(self, spell_name: str, power: int) -> str:
        # 注: @power_validator は第 1 引数を power と仮定。self が来るので
        # 引数順を変えるか、decorator 内で適応する設計を採用すること。
        return f"Successfully cast {spell_name} with {power} power"
```

**設計判断**: `power_validator` は単独関数用に設計されている。`cast_spell` (self を持つメソッド) に適用するには、decorator 側を `*args` 受けにして power 位置を可変にする方が綺麗。または PDF 指示「Applied on a standalone function whose first argument is power」を厳守し、クラスでは `power_validator` を流用ではなく、判定ロジックを内側で書き直す。

### 期待出力（例）

```
Testing spell timer...
Casting fireball...
Spell completed in 0.101 seconds
Result: Fireball cast!
Testing retrying spell...
Spell failed, retrying... (attempt 1/3)
Spell failed, retrying... (attempt 2/3)
Spell casting failed after 3 attempts
Waaaaaaagh spelled !
Testing MageGuild...
True
False
Successfully cast Lightning with 15 power
Insufficient power for this spell
```

`time.sleep(0.1)` 等で遅延をシミュレートして `spell_timer` の数字をそれっぽくして良い。

---

## 静的解析

- flake8 79 文字制限
- mypy: `Callable[..., Any]` などを許容範囲で使う
- 全 ex で型注釈必須

---

## ローカル作業用ツール

PDF "HELPER TOOL AVAILABLE": `data_generator.py` で各 ex 用のサンプルデータ（mages, artifacts, spells）を生成可。リポジトリ root の `data_generator.tar` / `generator.tar.gz` に入っているので展開して使う（**コミット対象外、ローカル作業のみ**）。

```powershell
tar -xf ../../data_generator.tar -C ./_tools/
python ./_tools/data_generator.py
```

`_tools/` ディレクトリは `.gitignore` 対象（提出ファイルではない）。必要ならローカルで pm10 内に追記でも可（`.gitignore` で除外）。

---

## コミット粒度

- ex0 完了 → `pm10 ex0: lambda_spells.py`
- ex1 完了 → `pm10 ex1: higher_magic.py`
- ex2 完了 → `pm10 ex2: scope_mysteries.py`
- ex3 完了 → `pm10 ex3: functools_artifacts.py`
- ex4 完了 → `pm10 ex4: decorator_mastery.py`
- pm10 全体完了後に `git push`
- `TESTING_GUIDE.md` への追記必須

---

## 学習成果まとめ（最後の ex 完了時に確認）

- ex0: 簡潔な変換は lambda、再利用される処理は def
- ex1: first-class function、`Callable` の型ヒント
- ex2: closure と `nonlocal` の役割、global を避ける理由
- ex3: `reduce` の集約パワー、`lru_cache` の性能効果
- ex4: 関心の分離、`@staticmethod` と instance method の違い
