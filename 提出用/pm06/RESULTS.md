# pm06 実行結果まとめ

pm06 は `ex` サブディレクトリを持たないフラット構造です。  
実行はすべて `提出用/pm06/` ディレクトリから行います。

---

## ft_alembic_0 — import 構造でアクセス

```
cd 提出用/pm06
python ft_alembic_0.py
```

```
=== Alembic 0 ===
Using: 'import ...' structure to access elements.py
Testing create_fire: Fire element created
```

---

## ft_alembic_1 — from ... import でアクセス

```
python ft_alembic_1.py
```

```
=== Alembic 1 ===
Using: 'from ... import ...' structure to access elements.py
Testing create_water: Water element created
```

---

## ft_alembic_2 — サブパッケージを import でアクセス

```
python ft_alembic_2.py
```

```
=== Alembic 2 ===
Accessing alchemy/elements.py using 'import ...' structure
Testing create_earth: Earth element created
```

---

## ft_alembic_3 — サブパッケージを from ... import でアクセス

```
python ft_alembic_3.py
```

```
=== Alembic 3 ===
Accessing alchemy/elements.py using 'from ... import ...' structure
Testing create_air: Air element created
```

---

## ft_alembic_4 — モジュール経由で公開外関数へアクセス (意図的エラー)

```
python ft_alembic_4.py
```

```
=== Alembic 4 ===
Accessing the alchemy module using 'import alchemy'
Testing create_air: Air element created
Now show that not all functions can be reached
This will raise an exception!
Testing the hidden create_earth: Traceback (most recent call last):
  File "ft_alembic_4.py", line 10, in <module>
    print(f"{alchemy.create_earth()}")
AttributeError: module 'alchemy' has no attribute 'create_earth'. Did you mean: 'create_air'?
```

> `__init__.py` で公開されていない `create_earth` はモジュール経由でアクセスできないことを示す (意図的な挙動)

---

## ft_alembic_5 — from alchemy import でアクセス

```
python ft_alembic_5.py
```

```
=== Alembic 5 ===
Accessing the alchemy module using 'from alchemy import ...'
Testing create_air: Air element created
```

---

## ft_distillation_0 — potions.py への直接アクセス

```
python ft_distillation_0.py
```

```
=== Distillation 0 ===
Direct access to alchemy/potions.py
Testing strength_potion: Strength potion brewed with 'Fire element created' and 'Water element created'
Testing healing_potion: Healing potion brewed with 'Earth element created' and 'Air element created'
```

---

## ft_distillation_1 — import alchemy 経由でポーションにアクセス

```
python ft_distillation_1.py
```

```
=== Distillation 1 ===
Using: 'import alchemy' structure to access potions
Testing strength_potion: Strength potion brewed with 'Fire element created' and 'Water element created'
Testing heal alias: Healing potion brewed with 'Earth element created' and 'Air element created'
```

---

## ft_transmutation_0 — recipes.py への直接アクセス

```
python ft_transmutation_0.py
```

```
=== Transmutation 0 ===
Using file alchemy/transmutation/recipes.py directly
Testing lead to gold: Recipe transmuting Lead to Gold: brew 'Air element created' and 'Strength potion brewed with 'Fire element created' and 'Water element created'' mixed with 'Fire element created'
```

---

## ft_transmutation_1 — transmutation モジュールのインポート

```
python ft_transmutation_1.py
```

```
=== Transmutation 1 ===
Import transmutation module directly
Testing lead to gold: Recipe transmuting Lead to Gold: brew 'Air element created' and 'Strength potion brewed with 'Fire element created' and 'Water element created'' mixed with 'Fire element created'
```

---

## ft_transmutation_2 — alchemy モジュールのみでアクセス

```
python ft_transmutation_2.py
```

```
=== Transmutation 2 ===
Import alchemy module only
Testing lead to gold: Recipe transmuting Lead to Gold: brew 'Air element created' and 'Strength potion brewed with 'Fire element created' and 'Water element created'' mixed with 'Fire element created'
```

---

## ft_kaboom_0 — grimoire モジュールへの正常アクセス

```
python ft_kaboom_0.py
```

```
=== Kaboom 0 ===
Using grimoire module directly
Testing record light spell: Spell recorded: Fantasy (Earth, wind and fire - VALID)
```

---

## ft_kaboom_1 — 循環インポートによる意図的クラッシュ

```
python ft_kaboom_1.py
```

```
=== Kaboom 1 ===
Access to alchemy/grimoire/dark_spellbook.py directly
Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION
Traceback (most recent call last):
  File "ft_kaboom_1.py", line 10, in <module>
    ft_kaboom_1("Cursed", "bats and frogs")
  File "ft_kaboom_1.py", line 5, in ft_kaboom_1
    from alchemy.grimoire.dark_spellbook import dark_spell_record
  File "alchemy/grimoire/dark_spellbook.py", line 1, in <module>
    from .dark_validator import validate_ingredients
  File "alchemy/grimoire/dark_validator.py", line 1, in <module>
    from .dark_spellbook import dark_spell_allowed_ingredients
ImportError: cannot import name 'dark_spell_allowed_ingredients' from partially initialized module
'alchemy.grimoire.dark_spellbook' (most likely due to a circular import)
```

> `dark_spellbook` ↔ `dark_validator` の循環インポートを意図的に示す課題 (例外は正しい挙動)
