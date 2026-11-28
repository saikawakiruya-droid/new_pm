# pm08 実行結果まとめ

---

## ex0 — construct.py (仮想環境の検出)

```
cd 提出用/pm08/ex0
python construct.py
```

**出力 (仮想環境なしの場合)**
```
MATRIX STATUS: You're still plugged in

Current Python: C:\Python314\python.exe
Virtual Environment: None detected

WARNING: You're in the global environment!
The machines can see everything you install.

To enter the construct, run:
python -m venv matrix_env
source matrix_env/bin/activate  # On Unix
matrix_env\Scripts\activate     # On Windows

Then run this program again.
```

> 仮想環境内で実行した場合は、venv のパスやパッケージディレクトリの詳細が表示されます。

---

## ex1 — loading.py (外部パッケージの検出)

```
cd 提出用/pm08/ex1
python loading.py
```

**出力 (pandas が未インストールの場合)**
```
LOADING STATUS: Loading programs...
Checking dependencies:
[MISSING] pandas - import failed: DLL load failed while importing ops: ...
[OK] numpy (2.4.6) - Numerical computation ready
[OK] matplotlib (3.11.0) - Visualization ready

Missing dependencies detected. Install with pip:
    pip install -r requirements.txt
Or with Poetry:
    poetry install

Cannot proceed without all dependencies. Aborting.
```

> すべての依存パッケージ (pandas / numpy / matplotlib) がインストール済みの場合、  
> numpy でマトリックスデータを生成し、pandas で集計、matplotlib で `matrix_analysis.png` を保存します。

---

## ex2 — oracle.py (環境変数の読み込み)

```
cd 提出用/pm08/ex2
python oracle.py
```

**出力 (development モードの .env の場合)**
```
ORACLE STATUS: Reading the Matrix...

Configuration loaded:
Mode: development
Database: Connected to local instance (sqlite:///local.db)
API Access: MISSING (warn)
Log Level: INFO
Zion Network: Online
[DEV ] Verbose logging enabled; using local fixtures.

Environment security check:
[WARN] API_KEY missing or placeholder; set a real value
[OK] .env.example provided; copy to .env to start
[OK] Production overrides available

The Oracle sees all configurations.
```

> `.env` に `MATRIX_MODE=production` を設定すると production モードの出力になります。
