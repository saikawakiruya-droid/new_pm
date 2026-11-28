# pm07 実行結果まとめ

pm07 のエントリポイントはルートの `battle.py`, `capacitor.py`, `tournament.py` です。  
実行はすべて `提出用/pm07/` ディレクトリから行います。

---

## ex0 — battle.py (Abstract Factory)

```
cd 提出用/pm07
python battle.py
```

**出力**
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

## ex1 — capacitor.py (Capabilities)

```
python capacitor.py
```

**出力**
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

---

## ex2 — tournament.py (Abstract Strategy)

```
python tournament.py
```

**出力**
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
[ (Flameling+Aggressive), (Healing+Defensive) ]
*** Tournament ***
2 opponents involved
* Battle *
Flameling is a Fire type Creature
vs.
Sproutling is a Grass type Creature
now fight!
Battle error, aborting tournament: Invalid Creature 'Flameling' for this aggressive strategy
Tournament 2 (multiple)
[ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]
*** Tournament ***
3 opponents involved
* Battle *
Aquabub is a Water type Creature
vs.
Sproutling is a Grass type Creature
now fight!
Aquabub uses Water Gun!
Sproutling uses Vine Whip!
Sproutling heals itself for a small amount
* Battle *
Aquabub is a Water type Creature
vs.
Shiftling is a Normal type Creature
now fight!
Aquabub uses Water Gun!
Shiftling shifts into a sharper form!
Shiftling performs a boosted strike!
Shiftling returns to normal.
* Battle *
Sproutling is a Grass type Creature
vs.
Shiftling is a Normal type Creature
now fight!
Sproutling uses Vine Whip!
Sproutling heals itself for a small amount
Shiftling shifts into a sharper form!
Shiftling performs a boosted strike!
Shiftling returns to normal.
```
