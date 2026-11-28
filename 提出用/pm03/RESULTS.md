# pm03 実行結果まとめ

---

## ex0 — Command Quest

**実行コマンド** (sys.argv を使用)
```
cd 提出用/pm03/ex0
python ft_command_quest.py hero 5 warrior
```

**出力**
```
=== Command Quest ===
Program name: ft_command_quest.py
Arguments received: 3
Argument 1: hero
Argument 2: 5
Argument 3: warrior
Total arguments: 4
```

---

## ex1 — Score Analytics

**実行コマンド** (スコアは 0〜100 かつ 5 の倍数のみ有効)
```
cd 提出用/pm03/ex1
python ft_score_analytics.py 100 75 50 85 20 abc 110
```

**出力**
```
=== Player Score Analytics ===
Invalid parameter: 'abc'
Invalid score: 110
Scores processed: [100, 75, 50, 85, 20]
Invalid scores discarded: 2
Total players: 5
Total score: 330
Average score: 66.0
High score: 100
Low score: 20
Score range: 80
```

---

## ex2 — Coordinate System

**実行コマンド** (座標を `x,y,z` 形式で 2 回入力)
```
cd 提出用/pm03/ex2
python ft_coordinate_system.py
```
```
Enter new coordinates as floats in format 'x,y,z': 1.0,2.0,3.0
Enter new coordinates as floats in format 'x,y,z': 4.0,5.0,6.0
```

**出力**
```
=== Game Coordinate System ===

Get a first set of coordinates
Enter new coordinates as floats in format 'x,y,z': Got a first tuple: (1.0, 2.0, 3.0)
It includes: X=1.0, Y=2.0, Z=3.0
Distance to center: 3.7417

Get a second set of coordinates
Enter new coordinates as floats in format 'x,y,z': Distance between the 2 sets of coordinates: 5.1962
```

---

## ex3 — Achievement Tracker

**実行コマンド**
```
cd 提出用/pm03/ex3
python ft_achievement_tracker.py
```

**出力** (set のため要素順序は実行ごとに変わる場合があります)
```
=== Achievement Tracker System ===
Player Alice: {'Collector Supreme', 'First Steps', 'Strategist', 'Untouchable', 'World Savior'}
Player Bob: {'First Steps', 'Untouchable', 'Master Explorer', 'Sharp Mind', 'Crafting Genius'}
Player Charlie: {'Collector Supreme', 'First Steps', 'Unstoppable', 'Untouchable', 'Survivor', 'Treasure Hunter', 'Hidden Path Finder', 'Crafting Genius'}
Player Dylan: {'First Steps', 'Strategist', 'Hidden Path Finder', 'Speed Runner', 'Master Explorer'}

All distinct achievements: {'Collector Supreme', 'First Steps', 'Strategist', ...}

Common achievements: {'First Steps'}

Only Alice has: {'World Savior'}
Only Bob has: {'Sharp Mind'}
Only Charlie has: {'Treasure Hunter', 'Survivor', 'Unstoppable'}
Only Dylan has: {'Speed Runner'}

Alice is missing: {'Unstoppable', 'Sharp Mind', 'Survivor', ...}
Bob is missing: {'Collector Supreme', 'Strategist', 'Unstoppable', ...}
Charlie is missing: {'Strategist', 'World Savior', 'Boss Slayer', ...}
Dylan is missing: {'Collector Supreme', 'Unstoppable', 'Untouchable', ...}
```

---

## ex4 — Inventory System

**実行コマンド** (アイテムを `名前:数量` 形式で渡す)
```
cd 提出用/pm03/ex4
python ft_inventory_system.py sword:3 potion:5 shield:1 bow:2
```

**出力**
```
=== Inventory System Analysis ===
Got inventory: {'sword': 3, 'potion': 5, 'shield': 1, 'bow': 2}
Item list: ['sword', 'potion', 'shield', 'bow']
Total quantity of the 4 items: 11
Item sword represents 27.3%
Item potion represents 45.4%
Item shield represents 9.1%
Item bow represents 18.2%
Item most abundant: potion with quantity 5
Item least abundant: shield with quantity 1
Updated inventory: {'sword': 3, 'potion': 5, 'shield': 1, 'bow': 2, 'magic_item': 1}
```

---

## ex5 — Data Stream

**実行コマンド**
```
cd 提出用/pm03/ex5
python ft_data_stream.py
```

**出力** (1000 イベントをランダム生成するため先頭のみ抜粋)
```
=== Game Data Stream Processor ===
Event 0: Player dylan did action swim
Event 1: Player dylan did action climb
Event 2: Player charlie did action grab
Event 3: Player bob did action run
Event 4: Player bob did action move
... (1000 events total, random each run) ...
Built list of 10 events: [('charlie', 'grab'), ('alice', 'move'), ...]
Got event from list: ('alice', 'grab')
Remains in list: [...]
...
Got event from list: ('alice', 'move')
Remains in list: []
```

---

## ex6 — Data Alchemist

**実行コマンド**
```
cd 提出用/pm03/ex6
python ft_data_alchemist.py
```

**出力**
```
=== Game Data Alchemist ===

Initial list of players: ['Alice', 'bob', 'Charlie', 'dylan', 'Emma', 'Gregory', 'john', 'kevin', 'Liam']
New list with all names capitalized: ['Alice', 'Bob', 'Charlie', 'Dylan', 'Emma', 'Gregory', 'John', 'Kevin', 'Liam']
New list of capitalized names only: ['Alice', 'Charlie', 'Emma', 'Gregory', 'Liam']

Score dict: {'Alice': 642, 'Bob': 221, 'Charlie': 658, 'Dylan': 492, 'Emma': 227, 'Gregory': 538, 'John': 885, 'Kevin': 594, 'Liam': 336}
Score average is 510.33
High scores: {'Alice': 642, 'Charlie': 658, 'Gregory': 538, 'John': 885, 'Kevin': 594}
```
