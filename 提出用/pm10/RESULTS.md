# pm10 実行結果まとめ

---

## ex0 — lambda_spells.py (Lambda Sanctum)

**実行コマンド**
```
cd 提出用/pm10/ex0
python lambda_spells.py
```

**出力**
```
Testing artifact sorter...
Fire Staff (92 power) comes before Crystal Orb (85 power)
Testing power filter (min_power=75)...
  Merlin (95 power)
  Gandalf (80 power)
Testing spell transformer...
* fireball * * heal * * shield *
Testing mage stats...
max=95 min=55 avg=75.0
```

---

## ex1 — higher_magic.py (Higher Realm)

**実行コマンド**
```
cd 提出用/pm10/ex1
python higher_magic.py
```

**出力**
```
Testing spell combiner...
Combined: Fireball hits Dragon for 50 | Heal restores Dragon for 50 HP
Testing power amplifier...
Original: Fireball hits Goblin for 10
Amplified: Fireball hits Goblin for 30
Testing conditional caster...
Strong cast: Fireball hits Orc for 75
Weak cast:   Spell fizzled
Testing spell sequence...
  -> Fireball hits Hero for 40
  -> Heal restores Hero for 40 HP
  -> Shield protects Hero with 40 barrier
```

---

## ex2 — scope_mysteries.py (Memory Depths)

**実行コマンド**
```
cd 提出用/pm10/ex2
python scope_mysteries.py
```

**出力**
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

## ex3 — functools_artifacts.py (Ancient Library)

**実行コマンド**
```
cd 提出用/pm10/ex3
python functools_artifacts.py
```

**出力**
```
Testing spell reducer...
Sum: 100
Product: 240000
Max: 40
Min: 10
Empty sum: 0
Testing partial enchanter...
fire enchantment on sword (+50)
ice enchantment on shield (+50)
lightning enchantment on bow (+50)
Testing memoized fibonacci...
Fib(0): 0
Fib(1): 1
Fib(10): 55
Fib(15): 610
Cache info: CacheInfo(hits=16, misses=16, maxsize=None, currsize=16)
Testing spell dispatcher...
Damage spell: 42 damage
Enchantment: fireball
Multi-cast: 3 spells
Unknown spell type
```

---

## ex4 — decorator_mastery.py (Master's Tower)

**実行コマンド**
```
cd 提出用/pm10/ex4
python decorator_mastery.py
```

**出力**
```
Testing spell timer...
Casting fireball_demo...
Spell completed in 0.100 seconds
Result: Fireball cast on Dragon!
Testing retrying spell (always fails)...
Spell failed, retrying... (attempt 1/3)
Spell failed, retrying... (attempt 2/3)
Spell casting failed after 3 attempts
Testing retrying spell (always succeeds)...
Waaaaaaagh spelled !
Testing MageGuild...
True
False
Successfully cast Lightning with 15 power
Insufficient power for this spell
```
