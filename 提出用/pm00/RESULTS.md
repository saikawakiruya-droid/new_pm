# pm00 実行結果まとめ

pm00 の各ファイルは `if __name__ == "__main__":` を持たない純粋な関数定義です。  
以下は各関数をインポートして呼び出した結果です。

---

## ex0 — Hello Garden

**呼び出し例**
```python
from ft_hello_garden import ft_hello_garden
ft_hello_garden()
```

**出力**
```
Hello, Garden Community!
```

---

## ex1 — Garden Name

**呼び出し例** (入力: `"Community Garden"`)
```python
from ft_garden_name import ft_garden_name
ft_garden_name()   # プロンプトに "Community Garden" を入力
```

**出力**
```
Enter garden name: Garden: Community Garden
Status: Growing well!
```

---

## ex2 — Plot Area

**呼び出し例** (入力: `5`, `3`)
```python
from ft_plot_area import ft_plot_area
ft_plot_area()   # 長さ=5, 幅=3 を入力
```

**出力**
```
Enter length: Enter width: Plot area: 15
```

---

## ex3 — Harvest Total

**呼び出し例** (入力: `15`, `20`, `10`)
```python
from ft_harvest_total import ft_harvest_total
ft_harvest_total()
```

**出力**
```
Day 1 harvest: Day 2 harvest: Day 3 harvest: Total harvest: 45
```

---

## ex4 — Plant Age

**呼び出し例① 収穫可能** (入力: `75`)
```
Enter plant age in days: Plant is ready to harvest!
```

**呼び出し例② 成長中** (入力: `30`)
```
Enter plant age in days: Plant needs more time to grow.
```

---

## ex5 — Water Reminder

**呼び出し例① 水やり必要** (入力: `3`)
```
Days since last watering: Water the plants!
```

**呼び出し例② 問題なし** (入力: `1`)
```
Days since last watering: Plants are fine
```

---

## ex6 — Count Harvest (Iterative & Recursive)

**ft_count_harvest_iterative** (入力: `3`)
```
Days until harvest: Day 1
Day 2
Day 3
Harvest time!
```

**ft_count_harvest_recursive** (入力: `3`)
```
Days until harvest: Day 1
Day 2
Day 3
Harvest time!
```

---

## ex7 — Seed Inventory

**呼び出し例** (引数で直接渡す)
```python
from ft_seed_inventory import ft_seed_inventory
ft_seed_inventory("tomato", 10, "packets")
ft_seed_inventory("basil", 500, "grams")
ft_seed_inventory("sunflower", 4, "area")
```

**出力**
```
Tomato seeds: 10 packets available
Basil seeds: 500 grams total
Sunflower seeds: covers 4 square meters
```
