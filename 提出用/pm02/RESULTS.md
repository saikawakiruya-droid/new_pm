# pm02 実行結果まとめ

---

## ex0 — First Exception

**実行コマンド**
```
cd 提出用/pm02/ex0
python ft_first_exception.py
```

**出力**
```
=== Garden Temperature ===

Input data is '25'
Temperature is now 25°C

Input data is 'abc'
Caught input_temperature error: invalid literal for int() with base 10: 'abc'

All tests completed - program didn't crash!
```

---

## ex1 — Raise Exception

**実行コマンド**
```
cd 提出用/pm02/ex1
python ft_raise_exception.py
```

**出力**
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

---

## ex2 — Different Errors

**実行コマンド**
```
cd 提出用/pm02/ex2
python ft_different_errors.py
```

**出力**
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

---

## ex3 — Custom Errors

**実行コマンド**
```
cd 提出用/pm02/ex3
python ft_custom_errors.py
```

**出力**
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

---

## ex4 — Finally Block

**実行コマンド**
```
cd 提出用/pm02/ex4
python ft_finally_block.py
```

**出力**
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
