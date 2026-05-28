# Python Module - 課題テストガイド

各課題の実行方法、期待される出力、学習目的をまとめたドキュメント。
出力・仕様はすべて配布 PDF（`pmXX/pmXX.pdf`, Version 3.x）準拠で、提出コードを実際に実行して検証済み。

> **実行環境について**
> - `pm00` の各 exercise は **関数のみ**（`main` 無し）。PDF の指示どおり `main.py` ヘルパー、
>   または `python3 -c "..."` でインポートして呼び出す。
> - `pm01`〜`pm05` は `if __name__ == "__main__":` を持つので `python3 ファイル名.py` で実行。
> - `pm06` は `exN/` 階層を持たず、`pm06/` 直下にすべての `ft_*.py` とパッケージを配置。
>   `pm06/` ディレクトリで `python3 ft_xxx.py` で実行。
> - PDF の例は macOS/Linux 想定。ファイルアクセス系（`pm04`）の `errno` 表記は OS で異なる
>   （該当箇所に注記）。

---

## pm00 - Growing Code（Python Fundamentals Through Garden Data）

**学習目的**: 式・変数・関数・制御フローなど Python の基本構文

各 exercise は要求された関数 1 つだけを書く（`main` も `if __name__` も書かない）。
PDF 配布の `main.py` を作業ディレクトリにコピーして `python3 main.py` で対話的にテストできる。
ここでは `python3 -c` で直接インポートして確認する。

### ex0: Hello Garden — `ex0/ft_hello_garden.py`
```bash
cd pm00/ex0
python3 -c "from ft_hello_garden import ft_hello_garden; ft_hello_garden()"
```
**期待出力**:
```
Hello, Garden Community!
```
**学ぶこと**: 関数定義、`print()`

### ex1: Garden Name — `ex1/ft_garden_name.py`
```bash
cd pm00/ex1
echo "Community Garden" | python3 -c "from ft_garden_name import ft_garden_name; ft_garden_name()"
```
**期待出力**（`Community Garden` 入力時）:
```
Enter garden name: Garden: Community Garden
Status: Growing well!
```
`Status: Growing well!` は常に固定で表示される。
**学ぶこと**: `input()`、f-string

### ex2: Garden Plot Area — `ex2/ft_plot_area.py`
```bash
cd pm00/ex2
printf '5\n3\n' | python3 -c "from ft_plot_area import ft_plot_area; ft_plot_area()"
```
**期待出力**（length=5, width=3）:
```
Enter length: Enter width: Plot area: 15
```
**学ぶこと**: `input()` + `int()`、算術演算（戻り値ではなく `print` で出力）

### ex3: Harvest Total — `ex3/ft_harvest_total.py`
```bash
cd pm00/ex3
printf '5\n8\n3\n' | python3 -c "from ft_harvest_total import ft_harvest_total; ft_harvest_total()"
```
**期待出力**（5, 8, 3）:
```
Day 1 harvest: Day 2 harvest: Day 3 harvest: Total harvest: 16
```
**学ぶこと**: 複数入力の処理、型変換 `int()`

### ex4: Plant Age Check — `ex4/ft_plant_age.py`
```bash
cd pm00/ex4
echo 75 | python3 -c "from ft_plant_age import ft_plant_age; ft_plant_age()"
```
**期待出力**: age が **60 より大きい**（strictly more than 60）と `Plant is ready to harvest!`、
それ以外は `Plant needs more time to grow.`
```
Enter plant age in days: Plant is ready to harvest!     # 75 のとき
Enter plant age in days: Plant needs more time to grow. # 45 のとき
```
**学ぶこと**: `if/else` 条件分岐、比較演算子

### ex5: Water Reminder — `ex5/ft_water_reminder.py`
```bash
cd pm00/ex5
echo 4 | python3 -c "from ft_water_reminder import ft_water_reminder; ft_water_reminder()"
```
**期待出力**: 最後の水やりから **2 日より多い**と `Water the plants!`、それ以外は `Plants are fine`
```
Days since last watering: Water the plants!  # 4 のとき
Days since last watering: Plants are fine     # 1 のとき
```
**学ぶこと**: 条件分岐 + 比較演算子

### ex6: Count to Harvest — `ex6/ft_count_harvest_iterative.py`, `ex6/ft_count_harvest_recursive.py`
```bash
cd pm00/ex6
echo 5 | python3 -c "from ft_count_harvest_iterative import ft_count_harvest_iterative; ft_count_harvest_iterative()"
echo 5 | python3 -c "from ft_count_harvest_recursive import ft_count_harvest_recursive; ft_count_harvest_recursive()"
```
**期待出力**（両方とも同一、入力 5）:
```
Days until harvest: Day 1
Day 2
Day 3
Day 4
Day 5
Harvest time!
```
**学ぶこと**: `for` ループ vs 再帰。再帰版はネスト helper 関数で実装（PDF 許容パターンの 1 つ）。
反復版と再帰版は同一出力になること。

### ex7: Seed Inventory with Type Annotations — `ex7/ft_seed_inventory.py`
```bash
cd pm00/ex7
python3 -c "from ft_seed_inventory import ft_seed_inventory; ft_seed_inventory('tomato', 15, 'packets'); ft_seed_inventory('carrot', 8, 'grams'); ft_seed_inventory('lettuce', 12, 'area'); ft_seed_inventory('mint', 3, 'boxes')"
```
**期待出力**:
```
Tomato seeds: 15 packets available
Carrot seeds: 8 grams total
Lettuce seeds: covers 12 square meters
Unknown unit type
```
シグネチャは `def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:`。
種別は先頭大文字化（`str.capitalize()`）。対応単位は `packets` / `grams` / `area`、
それ以外は **その行に `Unknown unit type` のみ**。
**学ぶこと**: 3 引数の関数、必須の型ヒント（mypy で確認）、文字列メソッド

---

## pm01 - Code Cultivation（Object-Oriented Garden Systems）

**学習目的**: クラス、継承、カプセル化、static/class メソッド

ex1 以降は全 exercise でクラスを使用。各ファイルは `python3 ファイル名.py` で実行。

### ex0: Planting Your First Seed — `ex0/ft_garden_intro.py`
```bash
cd pm01/ex0
python3 ft_garden_intro.py
```
**期待出力**:
```
=== Welcome to My Garden ===
Plant: Rose
Height: 25cm
Age: 30 days

=== End of Program ===
```
厳密な出力チェックは無し（出力を模倣すればよい）。`#!` shebang 行の意味を説明できること。
**学ぶこと**: `if __name__ == "__main__":`、変数、`print()`

### ex1: Garden Data Organizer — `ex1/ft_garden_data.py`
```bash
python3 ft_garden_data.py
```
**期待出力**:
```
=== Garden Plant Registry ===
Rose: 25cm, 30 days old
Sunflower: 80cm, 45 days old
Cactus: 15cm, 120 days old
```
**学ぶこと**: `Plant` クラス、`show()` メソッド、3 つ以上のインスタンス

### ex2: Plant Growth Simulator — `ex2/ft_plant_growth.py`
```bash
python3 ft_plant_growth.py
```
**期待出力**:
```
=== Garden Plant Growth ===
Rose: 25.0cm, 30 days old
=== Day 1 ===
Rose: 25.8cm, 31 days old
=== Day 2 ===
Rose: 26.6cm, 32 days old
=== Day 3 ===
Rose: 27.4cm, 33 days old
=== Day 4 ===
Rose: 28.2cm, 34 days old
=== Day 5 ===
Rose: 29.0cm, 35 days old
=== Day 6 ===
Rose: 29.8cm, 36 days old
=== Day 7 ===
Rose: 30.6cm, 37 days old
Growth this week: 5.6cm
```
**学ぶこと**: 状態を変更するメソッド `grow()` / `age()`、1 週間のシミュレーション

### ex3: Plant Factory — `ex3/ft_plant_factory.py`
```bash
python3 ft_plant_factory.py
```
**期待出力**:
```
=== Plant Factory Output ===
Created: Rose: 25.0cm, 30 days old
Created: Oak: 200.0cm, 365 days old
Created: Cactus: 5.0cm, 90 days old
Created: Sunflower: 80.0cm, 45 days old
Created: Fern: 15.0cm, 120 days old
```
**学ぶこと**: パラメータ付きコンストラクタ（`__init__`）、5 つ以上のインスタンス

### ex4: Garden Security System — `ex4/ft_garden_security.py`
```bash
python3 ft_garden_security.py
```
**期待出力**:
```
=== Garden Security System ===
Plant created: Rose: 15.0cm, 10 days old

Height updated: 25cm
Age updated: 30 days

Rose: Error, height can't be negative
Height update rejected
Rose: Error, age can't be negative
Age update rejected

Current state: Rose: 25cm, 30 days old
```
**学ぶこと**: 保護属性（`_name` 等、name mangling は使わない）、getter/setter、負値バリデーション

### ex5: Specialized Plant Types — `ex5/ft_plant_types.py`
```bash
python3 ft_plant_types.py
```
**期待出力**:
```
=== Garden Plant Types ===
=== Flower
Rose: 15.0cm, 10 days old
 Color: red
 Rose has not bloomed yet
[asking the rose to bloom]
Rose: 15.0cm, 10 days old
 Color: red
 Rose is blooming beautifully!

=== Tree
Oak: 200.0cm, 365 days old
 Trunk diameter: 5.0cm
[asking the oak to produce shade]
Tree Oak now produces a shade of 200.0cm long and 5.0cm wide.

=== Vegetable
Tomato: 5.0cm, 10 days old
 Harvest season: April
 Nutritional value: 0
[make tomato grow and age for 20 days]
Tomato: 47.0cm, 30 days old
 Harvest season: April
 Nutritional value: 20
```
**学ぶこと**: `Flower`/`Tree`/`Vegetable` の継承、`super()`、`show()` オーバーライド

### ex6: Garden Analytics — `ex6/ft_garden_analytics.py`
```bash
python3 ft_garden_analytics.py
```
**期待出力**:
```
=== Garden statistics ===
=== Check year-old
Is 30 days more than a year? -> False
Is 400 days more than a year? -> True

=== Flower
Rose: 15.0cm, 10 days old
 Color: red
 Rose has not bloomed yet
[statistics for Rose]
Stats: 0 grow, 0 age, 1 show
[asking the rose to grow and bloom]
Rose: 23.0cm, 10 days old
 Color: red
 Rose is blooming beautifully!
[statistics for Rose]
Stats: 1 grow, 0 age, 2 show

=== Tree
Oak: 200.0cm, 365 days old
 Trunk diameter: 5.0cm
[statistics for Oak]
Stats: 0 grow, 0 age, 1 show
 0 shade
[asking the oak to produce shade]
Tree Oak now produces a shade of 200.0cm long and 5.0cm wide.
[statistics for Oak]
Stats: 0 grow, 0 age, 1 show
 1 shade

=== Seed
Sunflower: 80.0cm, 45 days old
 Color: yellow
 Sunflower has not bloomed yet
 Seeds: 0
[make sunflower grow, age and bloom]
Sunflower: 110.0cm, 65 days old
 Color: yellow
 Sunflower is blooming beautifully!
 Seeds: 42
[statistics for Sunflower]
Stats: 1 grow, 1 age, 2 show

=== Anonymous
Unknown plant: 0.0cm, 0 days old
[statistics for Unknown plant]
Stats: 0 grow, 0 age, 1 show
```
**学ぶこと**: `@staticmethod`（年齢判定）、`@classmethod`（匿名生成）、ネストクラス `_Stats`、
`Flower` を継承した `Seed`、クラス外の統計表示関数

---

## pm02 - Garden Guardian（Data Engineering for Smart Agriculture）

**学習目的**: try/except/finally、組み込み例外、カスタム例外。プログラムは決してクラッシュしない。

### ex0: Agricultural Data Validation — `ex0/ft_first_exception.py`
```bash
cd pm02/ex0
python3 ft_first_exception.py
```
**期待出力**:
```
=== Garden Temperature ===

Input data is '25'
Temperature is now 25°C

Input data is 'abc'
Caught input_temperature error: invalid literal for int() with base 10: 'abc'

All tests completed - program didn't crash!
```
**学ぶこと**: `input_temperature()` / `test_temperature()`、基本的な try/except

### ex1: Agricultural Data Validation Pipeline — `ex1/ft_raise_exception.py`
```bash
python3 ft_raise_exception.py
```
**期待出力**:
```
=== Garden Temperature Checker ===

Input data is '25'
Temperature is now 25°C

Input data is 'abc'
Caught input_temperature error: invalid literal for int() with base 10: 'abc'

Input data is '100'
Caught input_temperature error: 100°C is too hot for plants (max 40°C)

Input data is '-50'
Caught input_temperature error: -50°C is too cold for plants (min 0°C)

All tests completed - program didn't crash!
```
**学ぶこと**: 範囲検証（0〜40℃、両端含む）、`raise`

### ex2: Different Types of Problems — `ex2/ft_different_errors.py`
```bash
python3 ft_different_errors.py
```
**期待出力**:
```
=== Garden Error Types Demo ===
Testing operation 0...
Caught ValueError: invalid literal for int() with base 10: 'abc'
Testing operation 1...
Caught ZeroDivisionError: division by zero
Testing operation 2...
Caught FileNotFoundError: [Errno 2] No such file or directory: '/non/existent/file'
Testing operation 3...
Caught TypeError: can only concatenate str (not "int") to str
Testing operation 4...
Operation completed successfully

All error types tested successfully!
```
**学ぶこと**: ValueError / ZeroDivisionError / FileNotFoundError / TypeError、複数例外を 1 つの try で捕捉
**注意**: `_ = "plant" + 5` は mypy がエラーを出す。PDF に *"That's its job! So, to test
this exception, we need to keep this error on purpose."* と明記されており、**意図的に残す**。
変数名を `_s` などにすると flake8 F841（未使用変数）で落ちるため、慣例で許容される `_` 単独にする。

### ex3: Making Your Own Error Types — `ex3/ft_custom_errors.py`
```bash
python3 ft_custom_errors.py
```
**期待出力**:
```
=== Custom Garden Errors Demo ===

Testing PlantError...
Caught PlantError: The plant is wilting!

Testing WaterError...
Caught WaterError: Not enough water in the tank!

Testing catching all garden errors...
Caught GardenError: The plant is wilting!
Caught GardenError: Not enough water in the tank!

All custom error types work correctly!
```
**学ぶこと**: `GardenError` → `PlantError` / `WaterError` の継承階層、デフォルトメッセージ

### ex4: Finally Block - Always Clean Up — `ex4/ft_finally_block.py`
```bash
python3 ft_finally_block.py
```
**期待出力**:
```
=== Garden Watering System ===

Testing valid plants...
Opening watering system
Watering Tomato: [OK]
Watering Lettuce: [OK]
Watering Carrots: [OK]
Closing watering system

Testing invalid plants...
Opening watering system
Watering Tomato: [OK]
Caught PlantError: Invalid plant name to water: 'lettuce'
.. ending tests and returning to main
Closing watering system

Cleanup always happens, even with errors!
```
**学ぶこと**: try/except/finally、`finally` は例外有無に関わらず必ず実行される

---

## pm03 - Data Quest（Mastering Python Collections）

**学習目的**: list, tuple, set, dict, generator, comprehension。
コマンドライン引数は `sys` モジュール経由。ファイル I/O は禁止。

### ex0: Command Quest — `ex0/ft_command_quest.py`
```bash
cd pm03/ex0
python3 ft_command_quest.py
python3 ft_command_quest.py hello world 42
python3 ft_command_quest.py "Data Quest"
```
**期待出力**:
```
=== Command Quest ===
Program name: ft_command_quest.py
No arguments provided!
Total arguments: 1
```
```
=== Command Quest ===
Program name: ft_command_quest.py
Arguments received: 3
Argument 1: hello
Argument 2: world
Argument 3: 42
Total arguments: 4
```
（`Program name` は実行時のパス文字列。`python3 path/to/ft_command_quest.py` だと
そのパスがそのまま表示される。）
**学ぶこと**: `import sys`、`sys.argv`、リストの添字アクセス

### ex1: Score Cruncher — `ex1/ft_score_analytics.py`
有効スコアは **0〜100 かつ 5 の倍数**。整数化失敗・範囲外・5 の倍数違反は
破棄し、破棄総数を `Invalid scores discarded:` として報告する（PDF 例から
カスタマイズ）。
```bash
python3 ft_score_analytics.py 20 40 60 80 100
python3 ft_score_analytics.py
python3 ft_score_analytics.py ab ac
python3 ft_score_analytics.py 20 ab 7 105 -5 50
```
**期待出力**:
```
=== Player Score Analytics ===
Scores processed: [20, 40, 60, 80, 100]
Invalid scores discarded: 0
Total players: 5
Total score: 300
Average score: 60.0
High score: 100
Low score: 20
Score range: 80
```
```
=== Player Score Analytics ===
Invalid scores discarded: 0
No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...
```
```
=== Player Score Analytics ===
Invalid parameter: 'ab'
Invalid parameter: 'ac'
Invalid scores discarded: 2
No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...
```
```
=== Player Score Analytics ===
Invalid parameter: 'ab'
Invalid score: 7
Invalid score: 105
Invalid score: -5
Scores processed: [20, 50]
Invalid scores discarded: 4
Total players: 2
Total score: 70
Average score: 35.0
High score: 50
Low score: 20
Score range: 30
```
非整数は `Invalid parameter: '<arg>'`、整数だが範囲外/5 の倍数違反は
`Invalid score: <n>` で報告し、両方とも `invalid_count` に加算される。
**学ぶこと**: list、`sum()`/`max()`/`min()`、try/except による入力サニタイズ、
範囲チェックと剰余判定の組み合わせ

### ex2: Position Tracker — `ex2/ft_coordinate_system.py`
```bash
cd pm03/ex2
printf 'hello world\n1.0 , 2.5, 3.0\n4,abc,5\n4,5,6\n' | python3 ft_coordinate_system.py
```
**期待出力**:
```
=== Game Coordinate System ===

Get a first set of coordinates
Enter new coordinates as floats in format 'x,y,z': Invalid syntax
Enter new coordinates as floats in format 'x,y,z': Got a first tuple: (1.0, 2.5, 3.0)
It includes: X=1.0, Y=2.5, Z=3.0
Distance to center: 4.0311

Get a second set of coordinates
Enter new coordinates as floats in format 'x,y,z': Error on parameter 'abc': could not convert string to float: 'abc'
Enter new coordinates as floats in format 'x,y,z': Distance between the 2 sets of coordinates: 4.9244
```
不正入力時は再入力を促す。距離はユークリッド距離（3D ピタゴラス）を `round(..., 4)`。
**学ぶこと**: tuple のイミュータブル性、`math.sqrt()`、`get_player_pos()` のリトライ

### ex3: Achievement Hunter — `ex3/ft_achievement_tracker.py`
```bash
python3 ft_achievement_tracker.py
```
**期待出力**: `random` を使うため**実行ごとに内容は変わる**が、構造は固定:
```
=== Achievement Tracker System ===

Player Alice: {...}
Player Bob: {...}
Player Charlie: {...}
Player Dylan: {...}

All distinct achievements: {...}

Common achievements: {...}

Only Alice has: {...}    # 空なら set()
...

Alice is missing: {...}
...
```
空集合は `set()` と表示される（`{}` は dict のため）。
**学ぶこと**: `set` の union / intersection / difference、`random.sample()`

### ex4: Inventory Master — `ex4/ft_inventory_system.py`
```bash
python3 ft_inventory_system.py sword:1 potion:5 shield:2 armor:3 helmet:1 sword:2 hello key:value
```
**期待出力**:
```
=== Inventory System Analysis ===
Redundant item 'sword' - discarding
Error - invalid parameter 'hello'
Quantity error for 'key': invalid literal for int() with base 10: 'value'
Got inventory: {'sword': 1, 'potion': 5, 'shield': 2, 'armor': 3, 'helmet': 1}
Item list: ['sword', 'potion', 'shield', 'armor', 'helmet']
Total quantity of the 5 items: 12
Item sword represents 8.3%
Item potion represents 41.7%
Item shield represents 16.7%
Item armor represents 25.0%
Item helmet represents 8.3%
Item most abundant: potion with quantity 5
Item least abundant: sword with quantity 1
Updated inventory: {'sword': 1, 'potion': 5, 'shield': 2, 'armor': 3, 'helmet': 1, 'magic_item': 1}
```
有効アイテムが 1 つも追加されなかった場合（引数なし・全引数が不正）:
```bash
python3 ft_inventory_system.py
```
**期待出力**:
```
=== Inventory System Analysis ===
Got inventory: {}
Error - inventory is empty
Usage: python3 ft_inventory_system.py <item_name>:<quantity> [<item_name>:<quantity> ...]
Example: python3 ft_inventory_system.py sword:1 potion:5 shield:2
```
`<item>:<quantity>` 形式。不正・重複は破棄。同値時はコマンドラインで先のものを採用。
**学ぶこと**: dict、`dict.keys()`/`values()`/`update()`、割合計算

### ex5: Stream Wizard — `ex5/ft_data_stream.py`
```bash
python3 ft_data_stream.py
```
**期待出力**: `random` のため値は毎回変わる。構造:
```
=== Game Data Stream Processor ===
Event 0: Player <name> did action <action>
...
Event 999: Player <name> did action <action>
Built list of 10 events: [(...), ...]
Got event from list: (...)
Remains in list: [...]
...   # リストが空になるまで（最後は Remains in list: []）
```
`gen_event()` は無限ジェネレータ、`consume_event()` は要素をランダムに pop して yield。
**学ぶこと**: `yield`、`typing.Generator[...]`、`next()`、遅延評価

### ex6: Data Alchemist — `ex6/ft_data_alchemist.py`
```bash
python3 ft_data_alchemist.py
```
**期待出力**: スコアは `random` で変動。構造:
```
=== Game Data Alchemist ===

Initial list of players: ['Alice', 'bob', 'Charlie', 'dylan', 'Emma', 'Gregory', 'john', 'kevin', 'Liam']
New list with all names capitalized: ['Alice', 'Bob', 'Charlie', 'Dylan', 'Emma', 'Gregory', 'John', 'Kevin', 'Liam']
New list of capitalized names only: ['Alice', 'Charlie', 'Emma', 'Gregory', 'Liam']
Score dict: {'Alice': <n>, ...}
Score average is <avg>
High scores: {<平均超のみ>}
```
**学ぶこと**: list 内包表記、dict 内包表記（各 1 行）

---

## pm04 - Data Archivist（Digital Preservation in the Cyber Archives）

**学習目的**: ファイル I/O、`typing.IO`、標準ストリーム、`with` 文。
`with` は ex3 まで使用禁止（ex0〜ex2 は `open`/`close` を明示的に扱う）。

### ex0: Ancient Text Recovery — `ex0/ft_ancient_text.py`
```bash
cd pm04/ex0
python3 ft_ancient_text.py
python3 ft_ancient_text.py foo
python3 ft_ancient_text.py ancient_fragment.txt
```
**期待出力**:
```
Usage: ft_ancient_text.py <file>
```
```
=== Cyber Archives Recovery ===
Accessing file 'foo'
Error opening file 'foo': [Errno 2] No such file or directory: 'foo'
```
```
=== Cyber Archives Recovery ===
Accessing file 'ancient_fragment.txt'
---
[FRAGMENT 001] Digital preservation protocols established 2087
[FRAGMENT 002] Knowledge must survive the entropy wars
[FRAGMENT 003] Every byte saved is a victory against oblivion
---
File 'ancient_fragment.txt' closed.
```
**学ぶこと**: `sys.argv`、`open()`/`read()`/`close()`、`typing.IO`、失敗ケースの処理

### ex1: Archive Creation — `ex1/ft_archive_creation.py`
```bash
cd pm04/ex1
echo "" | python3 ft_archive_creation.py ancient_fragment.txt          # 保存しない
echo "new_fragment.txt" | python3 ft_archive_creation.py ancient_fragment.txt  # 保存する
```
**期待出力**（空入力＝保存しない）:
```
=== Cyber Archives Recovery & Preservation ===
Accessing file 'ancient_fragment.txt'
---
[FRAGMENT 001] Digital preservation protocols established 2087
[FRAGMENT 002] Knowledge must survive the entropy wars
[FRAGMENT 003] Every byte saved is a victory against oblivion
---
File 'ancient_fragment.txt' closed.

Transform data:
---
[FRAGMENT 001] Digital preservation protocols established 2087#
[FRAGMENT 002] Knowledge must survive the entropy wars#
[FRAGMENT 003] Every byte saved is a victory against oblivion#
---
Enter new file name (or empty): Not saving data.
```
ファイル名を入力した場合は末尾が:
```
Enter new file name (or empty): Saving data to 'new_fragment.txt'
Data saved in file 'new_fragment.txt'.
```
各行末に `#` を付加。ファイル名を入れると保存（既存なら上書き）。
**学ぶこと**: 読み込み + 書き込み、`io.write()`、`input()`

### ex2: Stream Management — `ex2/ft_stream_management.py`
```bash
cd pm04/ex2
python3 ft_stream_management.py foo
echo "" | python3 ft_stream_management.py ancient_fragment.txt
```
**期待出力**（存在しないファイル）:
```
=== Cyber Archives Recovery & Preservation ===
Accessing file 'foo'
[STDERR] Error opening file 'foo': [Errno 2] No such file or directory: 'foo'
```
正常系は ex1 と同じ内容で末尾が `Not saving data.`（空入力時）。
**学ぶこと**: `sys.stdout`/`sys.stderr`/`sys.stdin`（`input()` 不使用）。
**注意**: エラーは標準エラー出力に `[STDERR]` プレフィックス付きで出す。stdout/stderr を
まとめてキャプチャすると、バッファリングの違いで `[STDERR]` 行の表示順が前後することがある。

### ex3: Vault Security — `ex3/ft_vault_security.py`
```bash
cd pm04/ex3
python3 ft_vault_security.py
```
**期待出力**:
```
=== Cyber Archives Security ===
Using 'secure_archive' to read from a nonexistent file:
(False, "[Errno 2] No such file or directory: '/not/existing/file'")

Using 'secure_archive' to read from an inaccessible file:
(False, "[Errno 13] Permission denied: '/etc/master.passwd'")

Using 'secure_archive' to read from a regular file:
(True, '[FRAGMENT 001] Digital preservation protocols established 2087\n[FRAGMENT 002] Knowledge must survive the entropy wars\n[FRAGMENT 003] Every byte saved is a victory against oblivion\n')

Using 'secure_archive' to write previous content to a new file:
(True, 'Content successfully written to file')
```
**注意**: 上記は PDF（macOS/Linux）の例。Windows では `/etc/master.passwd` が存在しないため
2 番目は `(False, "[Errno 2] No such file or directory: ...")` になる（プラットフォーム依存）。
`secure_archive()` は `(True|False, str)` のタプルを返す。
**学ぶこと**: `with` 文（コンテキストマネージャ）によるリソース管理、`tuple[bool, str]` 返却

---

## pm05 - Code Nexus（Polymorphic Data Streams in the Digital Matrix）

**学習目的**: 抽象基底クラス（ABC）、メソッドオーバーライド、ポリモーフィズム、Protocol。
許可 import は `abc` と `typing` のみ。

### ex0: Data Processor — `ex0/data_processor.py`
```bash
cd pm05/ex0
python3 data_processor.py
```
**期待出力**:
```
=== Code Nexus - Data Processor ===

Testing Numeric Processor...
 Trying to validate input '42': True
 Trying to validate input 'Hello': False
 Test invalid ingestion of string 'foo' without prior validation:
 Got exception: Improper numeric data
 Processing data: [1, 2, 3, 4, 5]
 Extracting 3 values...
 Numeric value 0: 1
 Numeric value 1: 2
 Numeric value 2: 3

Testing Text Processor...
 Trying to validate input '42': False
 Processing data: ['Hello', 'Nexus', 'World']
 Extracting 1 value...
 Text value 0: Hello

Testing Log Processor...
 Trying to validate input 'Hello': False
 Processing data: [{'log_level': 'NOTICE', 'log_message': 'Connection to server'}, {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}]
 Extracting 2 values...
 Log entry 0: NOTICE: Connection to server
 Log entry 1: ERROR: Unauthorized access!!
```
`DataProcessor(ABC)` と `@abstractmethod`、3 つの specialized クラス。
`validate(self, data: Any) -> bool` は共通シグネチャ、`ingest` は各クラスで型を絞る。
**注意**: PDF 指示どおり、検証なしで不正データを `ingest`（`num.ingest("foo")`）するテストを
含めるため、**mypy の `[arg-type]` 警告は意図的（"on purpose"）**。また specialized 側の
`ingest` は仕様上シグネチャを変える設計のため `[override]` 警告が出るが、これも仕様。
`# type: ignore` で抑制しない。

### ex1: Polymorphic Processing of a Data Stream — `ex1/data_stream.py`
```bash
cd pm05/ex1
python3 data_stream.py
```
**期待出力**:
```
=== Code Nexus - Data Stream ===

Initialize Data Stream...
== DataStream statistics ==
No processor found, no data

Registering Numeric Processor

Send first batch of data on stream: ['Hello world', [3.14, -1, 2.71], [{'log_level': 'WARNING', 'log_message': 'Telnet access! Use ssh instead'}, {'log_level': 'INFO', 'log_message': 'User wil is connected'}], 42, ['Hi', 'five']]
DataStream error - Can't process element in stream: Hello world
DataStream error - Can't process element in stream: [{'log_level': 'WARNING', 'log_message': 'Telnet access! Use ssh instead'}, {'log_level': 'INFO', 'log_message': 'User wil is connected'}]
DataStream error - Can't process element in stream: ['Hi', 'five']
== DataStream statistics ==
Numeric Processor: total 4 items processed, remaining 4 on processor

Registering other data processors
Send the same batch again
== DataStream statistics ==
Numeric Processor: total 8 items processed, remaining 8 on processor
Text Processor: total 3 items processed, remaining 3 on processor
Log Processor: total 2 items processed, remaining 2 on processor

Consume some elements from the data processors: Numeric 3, Text 2, Log 1
== DataStream statistics ==
Numeric Processor: total 8 items processed, remaining 5 on processor
Text Processor: total 3 items processed, remaining 1 on processor
Log Processor: total 2 items processed, remaining 1 on processor
```
**学ぶこと**: `DataStream` の `register_processor` / `process_stream` /
`print_processors_stats`、ポリモーフィックなルーティング

### ex2: Data Pipeline — `ex2/data_pipeline.py`
```bash
cd pm05/ex2
python3 data_pipeline.py
```
**期待出力**:
```
=== Code Nexus - Data Pipeline ===

Initialize Data Stream...
== DataStream statistics ==
No processor found, no data

Registering Processors

Send first batch of data on stream: ['Hello world', [3.14, -1, 2.71], [{'log_level': 'WARNING', 'log_message': 'Telnet access! Use ssh instead'}, {'log_level': 'INFO', 'log_message': 'User wil is connected'}], 42, ['Hi', 'five']]
== DataStream statistics ==
Numeric Processor: total 4 items processed, remaining 4 on processor
Text Processor: total 3 items processed, remaining 3 on processor
Log Processor: total 2 items processed, remaining 2 on processor

Send 3 processed data from each processor to a CSV plugin:
CSV Output:
3.14,-1,2.71
CSV Output:
Hello world,Hi,five
CSV Output:
WARNING: Telnet access! Use ssh instead,INFO: User wil is connected
== DataStream statistics ==
Numeric Processor: total 4 items processed, remaining 1 on processor
Text Processor: total 3 items processed, remaining 0 on processor
Log Processor: total 2 items processed, remaining 0 on processor

Send another batch of data: [21, ['I love AI', 'LLMs are wonderful', 'Stay healthy'], [{'log_level': 'ERROR', 'log_message': '500 server crash'}, {'log_level': 'NOTICE', 'log_message': 'Certificate expires in 10 days'}], [32, 42, 64, 84, 128, 168], 'World hello']
== DataStream statistics ==
Numeric Processor: total 11 items processed, remaining 8 on processor
Text Processor: total 7 items processed, remaining 4 on processor
Log Processor: total 4 items processed, remaining 2 on processor

Send 5 processed data from each processor to a JSON plugin:
JSON Output:
{"item_3": "42", "item_4": "21", "item_5": "32", "item_6": "42", "item_7": "64"}
JSON Output:
{"item_3": "I love AI", "item_4": "LLMs are wonderful", "item_5": "Stay healthy", "item_6": "World hello"}
JSON Output:
{"item_2": "ERROR: 500 server crash", "item_3": "NOTICE: Certificate expires in 10 days"}
== DataStream statistics ==
Numeric Processor: total 11 items processed, remaining 3 on processor
Text Processor: total 7 items processed, remaining 0 on processor
Log Processor: total 4 items processed, remaining 0 on processor
```
**学ぶこと**: `Protocol` によるダックタイピング、`ExportPlugin` プラグイン
（CSV / JSON）、`output_pipeline()`

---

## pm06 - The Codex（Mastering Python's Import Mysteries）

**学習目的**: Python の import 機構 — パッケージ初期化 (`__init__.py`)、絶対 vs 相対 import、
モジュールが公開する API、循環依存の回避

`pm06/` には `exN/` 階層が無く、PDF 指定のツリーをそのままルート直下に配置:

```
提出用/pm06/
├── alchemy/                       ← パッケージ
│   ├── __init__.py                ← 公開 API (create_air, strength_potion, heal, lead_to_gold)
│   ├── elements.py                ← create_earth, create_air
│   ├── potions.py                 ← healing_potion, strength_potion
│   ├── transmutation/
│   │   ├── __init__.py            ← lead_to_gold を公開
│   │   └── recipes.py             ← 絶対 import + 相対 import を両方使用
│   └── grimoire/
│       ├── __init__.py
│       ├── light_spellbook.py     ← 遅延 import で循環依存を回避
│       ├── light_validator.py     ← validate_ingredients (lazy)
│       ├── dark_spellbook.py      ← わざと循環 import
│       └── dark_validator.py
├── elements.py                    ← create_fire, create_water (ルート)
├── ft_alembic_0.py 〜 ft_alembic_5.py     ← Part I: 各 import 構文をテスト
├── ft_distillation_0.py, ft_distillation_1.py   ← Part II: nested import + alias
├── ft_transmutation_0.py 〜 ft_transmutation_2.py ← Part III: 絶対 vs 相対 import
└── ft_kaboom_0.py, ft_kaboom_1.py              ← Part IV: 循環 import の回避と発生
```

実行はすべて `pm06/` 直下から `python3 ft_xxx.py`。

### Part I: The Alembic — 各種 import 構文の使い分け

| ファイル | 構文 | 期待出力（要点） |
|----------|------|------------------|
| `ft_alembic_0.py` | `import elements` | `Testing create_fire: Fire element created` |
| `ft_alembic_1.py` | `from elements import create_water` | `Testing create_water: Water element created` |
| `ft_alembic_2.py` | `import alchemy.elements` | `Testing create_earth: Earth element created` |
| `ft_alembic_3.py` | `from alchemy.elements import create_air` | `Testing create_air: Air element created` |
| `ft_alembic_4.py` | `import alchemy` | `create_air` は成功するが、隠された `create_earth` 呼び出しで **`AttributeError` を意図的に発生** |
| `ft_alembic_5.py` | `from alchemy import create_air` | `Testing create_air: Air element created` |

`ft_alembic_4.py` は mypy で `[attr-defined]` 警告も出る（PDF 仕様：*"A mypy error will also raise,
again, on purpose."*）。

### Part II: Distillation — nested import とエイリアス

| ファイル | 内容 |
|----------|------|
| `ft_distillation_0.py` | `from alchemy.potions import healing_potion, strength_potion` で直接 |
| `ft_distillation_1.py` | `import alchemy` 経由で `alchemy.strength_potion()` と `alchemy.heal()`（`healing_potion` の alias）|

`alchemy/__init__.py` で `from .potions import healing_potion as heal` してエイリアスを公開。

### Part III: The Great Transmutation — 絶対 import vs 相対 import

`alchemy/transmutation/recipes.py` は 1 ファイル内に絶対と相対の両方を使用:

```python
from elements import create_fire              # 絶対（プロジェクトルート）
from alchemy.potions import strength_potion   # 絶対（パッケージ内）
from ..elements import create_air             # 相対（親パッケージ）
```

| ファイル | アクセス方法 |
|----------|------------|
| `ft_transmutation_0.py` | `import alchemy.transmutation.recipes` でファイル直接 |
| `ft_transmutation_1.py` | `from alchemy import transmutation` でモジュール直接 |
| `ft_transmutation_2.py` | `import alchemy` のみ — `alchemy/__init__.py` で `lead_to_gold` を再公開 |

期待出力（共通）:
```
Testing lead to gold: Recipe transmuting Lead to Gold: brew 'Air element created' and 'Strength potion brewed with 'Fire element created' and 'Water element created'' mixed with 'Fire element created'
```

### Part IV: Avoid the Explosion — 循環 import

#### `ft_kaboom_0.py` — light 版（爆発しない）

`light_spellbook.py` は `validate_ingredients` を**モジュールトップで** import するが、
`light_validator.py` は `light_spell_allowed_ingredients()` を**関数内で遅延 import** する。
これで両モジュールが完全初期化された後にのみクロス参照が起きるため循環が解ける。

期待出力:
```
=== Kaboom 0 ===
Using grimoire module directly
Testing record light spell: Spell recorded: Fantasy (Earth, wind and fire - VALID)
```

#### `ft_kaboom_1.py` — dark 版（**意図的に爆発**）

`dark_spellbook.py` と `dark_validator.py` の両方がトップで相互 import しているため、
最初の import が完了する前にもう一方が参照され `ImportError` (partially initialized module)。

```
ImportError: cannot import name 'dark_spell_allowed_ingredients' from partially
initialized module 'alchemy.grimoire.dark_spellbook' (most likely due to a
circular import)
```

PDF が「pedagogical purposes」と明記しており、例外は catch しない。

---

## pm07 - DataDeck（Abstract Card Architecture）

**学習目的**: 抽象クラスを用いたデザインパターン 3 種 — Abstract Factory / Capability Mixin / Strategy

PDF 構造に従い、テストスクリプト (`battle.py` / `capacitor.py` / `tournament.py`) は
`pm07/` 直下に置き、`exN/` はそれぞれ独立したパッケージとする:

```
提出用/pm07/
├── battle.py        ← ex0 driver
├── capacitor.py     ← ex1 driver
├── tournament.py    ← ex2 driver
├── ex0/{creatures.py, factories.py, __init__.py}
├── ex1/{capabilities.py, creatures.py, factories.py, __init__.py}
└── ex2/{strategies.py, __init__.py}
```

### ex0: Creature Factory — `battle.py`

```bash
cd pm07
python3 battle.py
```

**期待出力**:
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
**学ぶこと**: Abstract Factory パターン、`ex0/__init__.py` で factory のみ公開

### ex1: Capabilities — `capacitor.py`

```bash
cd pm07
python3 capacitor.py
```

**期待出力**:
```
Testing Creature with healing capability
base:
Sproutling is a Grass type Creature
Sproutling uses Vine Whip!
Sproutling heals itself for a small amount
evolved:
...
Testing Creature with transform capability
base:
Shiftling is a Normal type Creature
Shiftling attacks normally.
Shiftling shifts into a sharper form!
Shiftling performs a boosted strike!
Shiftling returns to normal.
evolved:
Morphagon is a Normal/Dragon type Creature
...
```
**学ぶこと**: 多重継承 (`Creature` + capability mixin)、`TransformCapability.transformed`
状態が `attack()` の出力に影響、`isinstance` ナローイングで安全に capability メソッドを呼ぶ

### ex2: Abstract Strategy — `tournament.py`

```bash
cd pm07
python3 tournament.py
```

**期待出力**（要点）:
```
Tournament 0 (basic)
[ (Flameling+Normal), (Healing+Defensive) ]
*** Tournament ***
2 opponents involved
* Battle *
...
Tournament 1 (error)
[ (Flameling+Aggressive), (Healing+Defensive) ]
...
Battle error, aborting tournament: Invalid Creature 'Flameling' for this aggressive strategy
Tournament 2 (multiple)
...
```
**学ぶこと**: Strategy パターン、`is_valid()` で適合性チェック、
`InvalidStrategyError` で無効な組み合わせを表現、round-robin で全 opponent を対戦

---

## pm08 - The Matrix（Data Engineering Environment）

**学習目的**: 仮想環境、pip / Poetry、`.env` 環境変数の 3 種の基礎インフラ

### ex0: Entering the Matrix — `ex0/construct.py`

```bash
cd pm08/ex0
python3 construct.py                    # global Python の場合
python3 -m venv matrix_env              # 仮想環境作成
matrix_env\Scripts\activate             # Windows
python3 construct.py                    # 仮想環境内で再実行
```

仮想環境の有無で出力が変わる（`sys.prefix != sys.base_prefix` で判定）。

### ex1: Loading Programs — `ex1/loading.py`

```bash
cd pm08/ex1
pip install -r requirements.txt
python3 loading.py
```

**期待出力**:
```
LOADING STATUS: Loading programs...
Checking dependencies:
[OK] pandas (X.X.X) - Data manipulation ready
[OK] numpy (X.X.X) - Numerical computation ready
[OK] matplotlib (X.X.X) - Visualization ready
Analyzing Matrix data...
Processing 1000 data points...
Generating visualization...
Analysis complete!
Results saved to: matrix_analysis.png
```
`matrix_analysis.png` は実行のたびに生成される（`.gitignore` 済み）。

**学ぶこと**: `importlib.util.find_spec()` で graceful な依存チェック、
`requirements.txt` (pip) と `pyproject.toml` (Poetry) の使い分け

### ex2: Accessing the Mainframe — `ex2/oracle.py`

```bash
cd pm08/ex2
pip install python-dotenv
cp .env.example .env       # 環境別の値を書く
python3 oracle.py
MATRIX_MODE=production API_KEY=secret123 python3 oracle.py  # env で override
```

**期待出力**: 設定値表示 + セキュリティチェック。`.env` は `.gitignore` 済み、
`.env.example` のみコミット。

**学ぶこと**: `python-dotenv` で `.env` 読み込み、`os.environ` による override、
本物の secret を git に commit しない設計

---

## pm09 - Cosmic Data（Pydantic Models & Validation）

**学習目的**: Pydantic 2.x によるデータバリデーション — 基本制約 / カスタムルール / ネスト

**実行前に**:
```bash
pip install pydantic
```

### ex0: Space Station Data — `ex0/space_station.py`

```bash
python3 pm09/ex0/space_station.py
```

**期待出力**:
```
Space Station Data Validation
========================================
Valid station created:
ID: ISS001
...
========================================
Expected validation error:
Input should be less than or equal to 20
```
**学ぶこと**: `BaseModel` + `Field(min_length, max_length, ge, le)`、`Optional`、
`ValidationError` のメッセージ取得

### ex1: Alien Contact Logs — `ex1/alien_contact.py`

```bash
python3 pm09/ex1/alien_contact.py
```

**期待出力**:
```
Alien Contact Log Validation
======================================
Valid contact report:
...
======================================
Expected validation error:
Telepathic contact requires at least 3 witnesses
```
**学ぶこと**: `@model_validator(mode="after")` でビジネスルール
（contact_id prefix、physical → verified 必須、telepathic → witness ≥ 3、
strong signal → message 必須）、validator は最後に `return self`

### ex2: Space Crew Management — `ex2/space_crew.py`

```bash
python3 pm09/ex2/space_crew.py
```

**期待出力**: 有効 mission の crew 表示 + 無効 mission の validation error。

**学ぶこと**: ネストモデル（`SpaceMission` 内に `list[CrewMember]`）、
`Rank` Enum、長期 mission の 50% 経験者ルール、commander/captain 必須

---

## pm10 - FuncMage（Functional Programming）

**学習目的**: 関数型プログラミング — lambda / 高階関数 / クロージャ / functools / decorator

外部ライブラリ禁止、ファイル I/O 禁止、`global` 禁止 (`nonlocal` は可)。

### ex0: Lambda Sanctum — `ex0/lambda_spells.py`

```bash
python3 pm10/ex0/lambda_spells.py
```

**期待出力**（要点）:
```
Testing artifact sorter...
Fire Staff (92 power) comes before Crystal Orb (85 power)
Testing spell transformer...
* fireball * * heal * * shield *
```
**学ぶこと**: lambda + `sorted()` / `filter()` / `map()` / `min()` / `max()`、
`mage_stats()` の集約処理（`round()` で 2 桁丸め）

### ex1: Higher Realm — `ex1/higher_magic.py`

```bash
python3 pm10/ex1/higher_magic.py
```

**期待出力**（要点）:
```
Testing spell combiner...
Combined spell result: ...
Testing power amplifier...
Original: 10, Amplified: 30
```
**学ぶこと**: 高階関数 (`spell_combiner` / `power_amplifier` / `conditional_caster`
/ `spell_sequence`)、first-class function、`Callable` は `collections.abc` から import

### ex2: Memory Depths — `ex2/scope_mysteries.py`

```bash
python3 pm10/ex2/scope_mysteries.py
```

**期待出力**:
```
Testing mage counter...
counter_a call 1: 1
counter_a call 2: 2
counter_b call 1: 1
...
```
**学ぶこと**: クロージャ、`nonlocal`、`global` 禁止の理由、独立した state を持つ
複数 counter

### ex3: Ancient Library — `ex3/functools_artifacts.py`

```bash
python3 pm10/ex3/functools_artifacts.py
```

**期待出力**（要点）:
```
Testing spell reducer...
Sum: 100
Product: 240000
Max: 40
Testing memoized fibonacci...
Fib(15): 610
Testing spell dispatcher...
Damage spell: 42 damage
Enchantment: fireball
Multi-cast: 3 spells
Unknown spell type
```
**学ぶこと**: `functools.reduce` + `operator`、`functools.partial`、
`functools.lru_cache`、`functools.singledispatch`

### ex4: Master's Tower — `ex4/decorator_mastery.py`

```bash
python3 pm10/ex4/decorator_mastery.py
```

**期待出力**（要点）:
```
Testing spell timer...
Casting fireball...
Spell completed in 0.XXX seconds
Testing retrying spell...
Spell failed, retrying... (attempt 1/3)
...
Testing MageGuild...
True
False
Successfully cast Lightning with 15 power
Insufficient power for this spell
```
**学ぶこと**: decorator (`spell_timer` / `power_validator` / `retry_spell`)、
`functools.wraps` で metadata 保持、`@staticmethod` vs instance method、
decorator factory（引数付き decorator）

---

# 全体を通しての学習ロードマップ

| Module | プロジェクト名 | テーマ | 主要概念 |
|--------|---------------|-------|---------|
| pm00 | Growing Code | 基礎 | 関数、条件分岐、ループ、再帰 |
| pm01 | Code Cultivation | OOP | クラス、継承、カプセル化、static/class メソッド |
| pm02 | Garden Guardian | 堅牢性 | 例外処理、独自例外、finally |
| pm03 | Data Quest | データ構造 | list/tuple/set/dict、generator、内包表記 |
| pm04 | Data Archivist | I/O | ファイル操作、`with`、標準ストリーム |
| pm05 | Code Nexus | 抽象化 | ABC、Protocol、ポリモーフィズム |
| pm06 | The Codex | import 機構 | パッケージ初期化、絶対/相対 import、循環依存回避 |
| pm07 | DataDeck | デザインパターン | Abstract Factory、Capability Mixin、Strategy |
| pm08 | The Matrix | 環境管理 | venv、pip/Poetry、`.env` と環境変数 |
| pm09 | Cosmic Data | バリデーション | Pydantic 2.x、Field 制約、`@model_validator`、ネスト |
| pm10 | FuncMage | 関数型 | lambda、高階関数、クロージャ、functools、decorator |

**段階的な習熟**: 手続き型 → オブジェクト指向 → 防御的プログラミング → データ操作 →
I/O → 設計パターン → import → 高度な OOP → 環境管理 → データ整合性 → 関数型、
という順で実務で必要な Python 技能を積み上げる構成。

---

# 静的解析チェック

全 PDF が要求するとおり、すべてのファイルは flake8（行 79 文字以内）/ mypy（型ヒント）準拠。
pm00 は ex0〜ex6 が型ヒント任意・ex7 は必須、pm01 以降は全て必須。

```bash
flake8 提出用/
mypy 提出用/
```

**意図的に残された mypy 警告（PDF で指示）**:
- `pm02/ex2`: `_ = "plant" + 5` — PDF に *"That's its job!"* と明記。TypeError を発生させる
  ためのコードなので残す（変数名 `_` 単独で flake8 F841 を回避）。
- `pm05/ex0`: `num.ingest("foo")` — 検証なしの不正 ingest テストで `[arg-type]` 警告が出るが
  PDF が *"on purpose"* と明記。
- `pm05/ex0,ex1,ex2`: specialized クラスの `ingest` は仕様上シグネチャを絞る設計のため
  `[override]` 警告が出る。
- `pm06/ft_alembic_4.py`: `alchemy.create_earth()` 呼び出しで `[attr-defined]` 警告。
  PDF が *"A mypy error will also raise, again, on purpose"* と明記。

これらは仕様書で **意図的に残すよう指示** されている警告のため、`# type: ignore` で
抑制してはならない。
