# pm08 DESIGN — The Matrix: Data Engineering Environment

サブエージェント実装用の仕様書。本書だけで実装着手可。詳細は `pm08.pdf` を参照。

---

## 全体テーマ

**仮想環境 / パッケージ管理 / 環境変数** — データエンジニアリングの "基礎インフラ" 3 種。

1. ex0: 仮想環境の検出と説明
2. ex1: pip と Poetry でパッケージ管理、データ分析を実行
3. ex2: `.env` ファイルと環境変数による設定管理

---

## ディレクトリ構成

```
提出用/pm08/
├── pm08.pdf
├── DESIGN.md
├── ex0/
│   ├── __init__.py        ← 空でも良いが置く
│   └── construct.py
├── ex1/
│   ├── __init__.py
│   ├── loading.py
│   ├── requirements.txt   ← pip 用
│   └── pyproject.toml     ← Poetry 用
└── ex2/
    ├── __init__.py
    ├── oracle.py
    ├── .env.example       ← サンプル設定
    └── .gitignore         ← 提出物の中の gitignore（.env を除外する指示）
```

PDF の "Submit" 行に `__init__.py` 必須要件は明記されていない（pm07 とは違う）が、`提出用/pmXX/exN/` 構造に合わせて空 `__init__.py` を置くことを推奨。

---

## 共通要件

- Python 3.10+ / flake8 / mypy（型注釈必須）
- 例外ハンドリング必須
- **テスト方法**: 仮想環境あり / なし、依存あり / なし、両方で挙動確認

---

## Exercise 0: Entering the Matrix — `ex0/construct.py`

### 許可 import

`sys`, `os`, `site` モジュールと `print()` のみ。

### 動作

1. **仮想環境内か外かを検出**
   - 一般的な手法: `sys.prefix != sys.base_prefix` または `hasattr(sys, "real_prefix")`
2. **Python 環境情報を表示**: 実行 Python のパス、仮想環境名（あれば）、site-packages パス
3. **仮想環境外**: venv 作成手順を表示（Unix と Windows 両方）
4. **仮想環境内**: env name / env path / site-packages を表示

### 期待出力（仮想環境外）

```
MATRIX STATUS: You're still plugged in
Current Python: /usr/bin/python3.11
Virtual Environment: None detected
WARNING: You're in the global environment!
The machines can see everything you install.
To enter the construct, run:
python -m venv matrix_env
source matrix_env/bin/activate  # On Unix
matrix_env\Scripts\activate     # On Windows
Then run this program again.
```

### 期待出力（仮想環境内）

```
MATRIX STATUS: Welcome to the construct
Current Python: /path/to/matrix_env/bin/python
Virtual Environment: matrix_env
Environment Path: /path/to/matrix_env
SUCCESS: You're in an isolated environment!
Safe to install packages without affecting
the global system.
Package installation path:
/path/to/matrix_env/lib/python3.11/site-packages
```

### 実装ヒント

- 仮想環境名 = `os.path.basename(sys.prefix)`
- site-packages = `site.getsitepackages()` または `sysconfig.get_paths()["purelib"]`

---

## Exercise 1: Loading Programs — `ex1/loading.py`

### 許可 import

`pandas`, `requests`, `matplotlib`, `numpy`, `sys`, `importlib`

### 動作

1. 各依存パッケージが import 可能か **graceful にチェック**（`importlib.util.find_spec()`）
2. 利用可能: バージョン番号付きで `[OK] pandas (2.1.0) - Data manipulation ready` のように表示
3. 不在: pip / Poetry 両方のインストール手順を表示
4. **numpy で 1000 点のデータ生成** → pandas で分析 → matplotlib で `matrix_analysis.png` 出力
5. `requests` で API データ取得は **任意**（やる場合のみ "Network access ready" を表示）

### 期待出力

```
LOADING STATUS: Loading programs...
Checking dependencies:
[OK] pandas (2.1.0) - Data manipulation ready
[OK] numpy (1.25.0) - Numerical computation ready
[OK] requests (2.31.0) - Network access ready    ← API 使う場合のみ
[OK] matplotlib (3.7.2) - Visualization ready
Analyzing Matrix data...
Processing 1000 data points...
Generating visualization...
Analysis complete!
Results saved to: matrix_analysis.png
```

### `requirements.txt`

```
pandas>=2.0
numpy>=1.25
matplotlib>=3.7
# requests>=2.30  ← 使う場合のみ
```

### `pyproject.toml` (Poetry)

```toml
[tool.poetry]
name = "loading"
version = "0.1.0"
description = "Matrix data analysis"
authors = ["You <you@example.com>"]

[tool.poetry.dependencies]
python = "^3.10"
pandas = "^2.0"
numpy = "^1.25"
matplotlib = "^3.7"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
```

### 静的解析の例外

PDF 明記: **import エラーに限り flake8/mypy エラー許容**。  
ただし `importlib.util.find_spec()` + 条件分岐 import で回避すれば警告 0 にできる（任意）。

---

## Exercise 2: Accessing the Mainframe — `ex2/oracle.py`

### 許可 import

`os`, `sys`, `python-dotenv` モジュール + ファイル操作

### 動作

1. `python-dotenv` で `.env` ファイルから設定読み込み
2. 環境変数で override 可能
3. 設定項目: `MATRIX_MODE`, `DATABASE_URL`, `API_KEY`, `LOG_LEVEL`, `ZION_ENDPOINT`
4. 開発 / 本番モードで挙動を分ける（**何かしらの差分を出力に反映する**）
5. 不足設定の警告 / デフォルト値処理
6. セキュリティチェック: ハードコードされた秘密がないか、`.env` が gitignore されているか

### 期待出力例

```
ORACLE STATUS: Reading the Matrix...
Configuration loaded:
Mode: development
Database: Connected to local instance
API Access: Authenticated
Log Level: DEBUG
Zion Network: Online
Environment security check:
[OK] No hardcoded secrets detected
[OK] .env file properly configured
[OK] Production overrides available
The Oracle sees all configurations.
```

### `.env.example` 例

```
MATRIX_MODE=development
DATABASE_URL=sqlite:///local.db
API_KEY=your_api_key_here
LOG_LEVEL=DEBUG
ZION_ENDPOINT=http://localhost:8080
```

### `.gitignore`（提出物内）

```
.env
```

**理由を説明できるように**: 本物の secret を Git に commit しない、開発者個別の設定を共有しない。

---

## コミット粒度

- ex0 完了 → `pm08 ex0: construct.py (virtualenv detection)`
- ex1 完了 → `pm08 ex1: loading.py + requirements/pyproject`
- ex2 完了 → `pm08 ex2: oracle.py + .env.example`
- pm08 全体完了後に `git push`

### git 関連の注意

提出物内 `.env` を実際に作成した場合は **コミットしない**（`.env.example` のみコミット）。  
`提出用/pm08/ex2/.gitignore` を提出するが、これは課題要件としての .gitignore（リポジトリ root の .gitignore とは別物）。

---

## 静的解析

- flake8: 79 文字制限。`matrix_env\Scripts\activate` のような Windows パスを表示する場合は raw string にする
- mypy: 型注釈必須（ex1 のみ import エラー許容）
- `python-dotenv` の型 stub が無ければ `# type: ignore[import-untyped]` 許容（最小限）

---

## TESTING_GUIDE.md 追記

pm08 セクションを追加。各 ex の実行コマンドと期待出力を pm06 セクションと同じスタイルで記載。
