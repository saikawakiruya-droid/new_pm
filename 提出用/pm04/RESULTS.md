# pm04 実行結果まとめ

---

## ex0 — Ancient Text

**実行コマンド**
```
cd 提出用/pm04/ex0
python ft_ancient_text.py ancient_fragment.txt
```

**出力**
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

---

## ex1 — Archive Creation

**実行コマンド** (保存ファイル名に `new_archive.txt` を入力)
```
cd 提出用/pm04/ex1
python ft_archive_creation.py ancient_fragment.txt
```
```
Enter new file name (or empty): new_archive.txt
```

**出力**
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
Enter new file name (or empty): Saving data to 'new_archive.txt'
Data saved in file 'new_archive.txt'.
```

---

## ex2 — Stream Management

**実行コマンド** (保存ファイル名を空白のまま Enter)
```
cd 提出用/pm04/ex2
python ft_stream_management.py ancient_fragment.txt
```
```
Enter new file name (or empty): [Enter]
```

**出力**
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

---

## ex3 — Vault Security

**実行コマンド**
```
cd 提出用/pm04/ex3
python ft_vault_security.py ancient_fragment.txt
```

**出力**
```
=== Cyber Archives Security ===
Using 'secure_archive' to read from a nonexistent file:
(False, "[Errno 2] No such file or directory: '/not/existing/file'")

Using 'secure_archive' to read from an inaccessible file:
(False, "[Errno 2] No such file or directory: '/etc/master.passwd'")

Using 'secure_archive' to read from a regular file:
(True, '[FRAGMENT 001] Digital preservation protocols established 2087\n[FRAGMENT 002] Knowledge must survive the entropy wars\n[FRAGMENT 003] Every byte saved is a victory against oblivion\n')

Using 'secure_archive' to write previous content to a new file:
(True, 'Content successfully written to file')
```

---

## ex4 — Close Check

**実行コマンド**
```
cd 提出用/pm04/ex4
python ft_close_check.py ancient_fragment.txt
```

**出力**
```
=== Close Verification ===
Accessing file 'ancient_fragment.txt'
[check] after open  : f.closed = False
---
[FRAGMENT 001] Digital preservation protocols established 2087
[FRAGMENT 002] Knowledge must survive the entropy wars
[FRAGMENT 003] Every byte saved is a victory against oblivion
---
[check] before close: f.closed = False
[check] after close : f.closed = True
File 'ancient_fragment.txt' closed.
[check] read after close -> ValueError: I/O operation on closed file.
```

---

## ex5 — Close Check (with)

**実行コマンド**
```
cd 提出用/pm04/ex5
python ft_close_check_with.py ancient_fragment.txt
```

**出力**
```
=== Close Verification (with) ===
Accessing file 'ancient_fragment.txt'
[check] inside with : f.closed = False
---
[FRAGMENT 001] Digital preservation protocols established 2087
[FRAGMENT 002] Knowledge must survive the entropy wars
[FRAGMENT 003] Every byte saved is a victory against oblivion
---
[check] after with  : f.closed = True
File 'ancient_fragment.txt' closed.
[check] read after close -> ValueError: I/O operation on closed file.
```
