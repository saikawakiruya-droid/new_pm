# A-Maze-ing 実装仕様書

> 出典: `提出用/a_maze_ing.pdf`（42 課題 *A-Maze-ing — This is the way*, Version 2.1, 全18ページ）
> 本書は PDF の忠実な翻訳ではなく、**実装者がそのまま着手できる粒度**にまで具体化した設計仕様である。
> 既存の pm00〜pm05（Python module 練習課題）とは独立した別プロジェクト。

---

## 1. プロジェクト概要 / 目的

設定ファイルを入力として迷路を生成し、所定フォーマットでファイル出力、かつ視覚表示する Python プログラムを作成する。生成ロジックは将来プロジェクトで再利用できるよう単一クラス・単一パッケージとして切り出す。

### 成果物一覧

| 区分 | 成果物 | 必須 |
|---|---|---|
| メイン | `a_maze_ing.py`（ファイル名固定） | ✅ |
| 再利用モジュール | `mazegen/`（`MazeGenerator` クラスを含む独立モジュール） | ✅ |
| 配布パッケージ | `mazegen-<ver>-py3-none-any.whl` または `.tar.gz`（git ルート） | ✅ |
| ビルド設定 | `pyproject.toml` | ✅ |
| 既定設定 | `config.txt`（デフォルト設定、リポジトリに同梱） | ✅ |
| 自動化 | `Makefile`（install/run/debug/clean/lint〔/lint-strict〕） | ✅ |
| ドキュメント | `README.md`（git ルート） | ✅ |
| 除外設定 | `.gitignore`（Python 生成物） | ✅ |
| テスト | `tests/`（pytest/unittest、提出・採点対象外） | 推奨 |

### 評価ポイント（PDF より）

- クラッシュしない（未処理例外＝非機能とみなす）
- mypy をエラーなしで通す（全関数）
- flake8 準拠 / PEP257 docstring
- 出力ファイルが付属 validation スクリプトで整合する
- 迷路に可視「42」が含まれる
- `PERFECT=True` で完全迷路（入口⇄出口の経路が唯一）
- 再利用パッケージが clean な venv で再ビルド・インストールできる
- 評価時に小さな改修（数行〜1機能）を即興で求められる場合がある

---

## 2. 全体アーキテクチャ

```
                ┌──────────────────────────┐
                │  a_maze_ing.py (CLI)     │  引数検証・全体フロー
                └────────────┬─────────────┘
                             │ uses
        ┌────────────────────┼─────────────────────────┐
        ▼                    ▼                          ▼
 ┌─────────────┐   ┌────────────────────┐   ┌────────────────────┐
 │ config 層   │   │ mazegen パッケージ │   │ display 層         │
 │ ConfigLoader│──▶│ MazeGenerator      │──▶│ TerminalRenderer   │
 │ MazeConfig  │   │  ├ generate()      │   │ (任意) MlxRenderer │
 └─────────────┘   │  ├ solve() (BFS)   │   │ + 対話操作          │
                    │  ├ to_hex_rows()  │   └────────────────────┘
                    │  └ 制約充足/"42"  │
                    └─────────┬──────────┘
                              ▼
                    ┌────────────────────┐
                    │ output 層          │  16進グリッド + 経路の書き出し
                    │ MazeWriter         │
                    └────────────────────┘
```

責務分割の原則:
- **CLI 層**: 引数 1 個（config パス）の受領・検証、例外の最終捕捉、終了コード決定、表示モード起動。生成ロジックを持たない。
- **config 層**: 設定ファイルの読込・パース・バリデーション。`MazeConfig`（イミュータブルなデータクラス）を返す。
- **mazegen パッケージ（再利用対象）**: 迷路の生成・制約充足・「42」埋め込み・解経路探索・16進変換。**I/O も CLI 依存も持たない**（純粋なロジック）。
- **output 層**: `MazeGenerator` の公開データを所定フォーマットでファイルへ書く。context manager 使用。
- **display 層**: ターミナル ASCII（必須）/ MLX（任意）。対話操作を提供。

---

## 3. ディレクトリ構成案

```
（git リポジトリルート）
├── a_maze_ing.py              # メインプログラム（名前固定）
├── config.txt                 # 既定設定ファイル
├── Makefile
├── pyproject.toml             # mazegen パッケージのビルド定義
├── README.md
├── .gitignore
├── mazegen-1.0.0-py3-none-any.whl   # ビルド済み配布物（git ルート）
├── mazegen/                   # 再利用パッケージ（importable）
│   ├── __init__.py            # 公開 API 再エクスポート
│   ├── generator.py           # MazeGenerator 本体
│   ├── algorithms.py          # backtracker / prim / kruskal
│   ├── constraints.py         # 外周/整合/連結/2セル幅/42 検証・是正
│   ├── solver.py              # BFS 最短経路
│   ├── codec.py               # 壁ビット ⇄ 16進
│   └── exceptions.py          # 例外階層
├── app/                       # CLI 側（再利用対象外）
│   ├── config_loader.py       # ConfigLoader / MazeConfig
│   ├── writer.py              # MazeWriter（出力ファイル）
│   └── render/
│       ├── terminal.py        # TerminalRenderer + 対話
│       └── mlx.py             # （任意）
└── tests/                     # pytest（提出・採点対象外）
```

> `mazegen/` 配下に I/O・CLI・表示を入れないこと（再利用性要件）。CLI 専用コードは `app/` に隔離する。

### 課題配布の同梱物（`提出用/a_maze_ing/` に格納済み）

実装とは別に、課題から配布される以下のリソースを本仕様書と同じフォルダに保持している。

| ファイル | 用途 |
|---|---|
| `output_validator.py` | 出力ファイルの整合検査スクリプト（PDF 記載の付属物。§12 参照） |
| `mlx_CLXV-2.2.tgz` | MiniLibX (MLX) ライブラリ ソース配布 |
| `mlx-2.2-py3-fedora-any.whl` | MLX wheel（Fedora 用） |
| `mlx-2.2-py3-ubuntu-any.whl` | MLX wheel（Ubuntu 用） |

> MLX wheel は **Linux（Fedora/Ubuntu）専用**で Windows 版は配布されない。Windows 開発時の
> 視覚表示はターミナル ASCII（必須・クロスプラットフォーム）で行い、MLX 表示（任意拡張・§13）は
> Linux 環境または評価環境で有効化する設計とする。

---

## 4. CLI 仕様

実行コマンド（固定）:

```bash
python3 a_maze_ing.py config.txt
```

- 引数は **設定ファイルパス 1 個のみ**。ファイル名は任意（`config.txt` 以外も可）。
- 引数個数が 1 でない → 使用法を表示して終了。
- 全てのエラーを握り、ユーザに明確なメッセージを出す。**未処理例外で落ちない**。

終了コード方針:

| コード | 状況 |
|---|---|
| 0 | 正常終了（生成・出力・表示すべて成功） |
| 1 | 設定エラー / ファイルアクセスエラー / 迷路生成不能 等の処理済みエラー |
| 2 | 引数の個数・使用法エラー |

フロー:

1. 引数検証 → `ConfigLoader.load(path)` → `MazeConfig`
2. `MazeGenerator(**config).generate()`
3. 「42」が埋め込めないサイズなら警告を `stderr` に出し、迷路自体は生成継続
4. `solver` で最短経路算出
5. `MazeWriter` で `OUTPUT_FILE` に書き出し
6. `TerminalRenderer` で表示＋対話ループ（非対話環境では描画のみ）

---

## 5. 設定ファイル仕様

### 構文

- 1 行 = `KEY=VALUE`。
- `#` で始まる行はコメント、無視。
- 空行は無視。
- 前後空白はトリム。`KEY` は大文字想定。未知キーは「無視 or 警告」（実装選択、README に明記）。

### 必須キー

| キー | 説明 | 型 / 形式 | バリデーション |
|---|---|---|---|
| `WIDTH` | 迷路の幅（セル数） | int | `>= 1`、「42」要件上は実用的に十分大きい値を推奨 |
| `HEIGHT` | 迷路の高さ（セル数） | int | `>= 1` |
| `ENTRY` | 入口座標 | `x,y` | 0 ≤ x < WIDTH かつ 0 ≤ y < HEIGHT、外周セル上 |
| `EXIT` | 出口座標 | `x,y` | 範囲内、`ENTRY` と相異 |
| `OUTPUT_FILE` | 出力ファイル名 | str | 空でない。書込み可能なパス |
| `PERFECT` | 完全迷路か | bool | `True`/`False`（大文字小文字許容、README に表記規約） |

### 任意キー（追加可、PDF 許容）

| キー | 説明 | 既定 |
|---|---|---|
| `SEED` | 乱数シード（再現性） | 未指定なら実行ごとにランダム、ただし使用 seed を記録/表示 |
| `ALGORITHM` | `backtracker`/`prim`/`kruskal` | `backtracker` |
| `DISPLAY` | `terminal`/`mlx` | `terminal` |

### 座標系

`(0,0)` を左上、`x` を右方向（列＝WIDTH 方向）、`y` を下方向（行＝HEIGHT 方向）とする。README とコード docstring に同一定義を明記。

### 既定 config.txt 例

```ini
# A-Maze-ing default configuration
WIDTH=20
HEIGHT=15
ENTRY=0,0
EXIT=19,14
OUTPUT_FILE=maze.txt
PERFECT=True
# Optional
SEED=42
ALGORITHM=backtracker
DISPLAY=terminal
```

### `MazeConfig`（データクラス、イミュータブル）

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class MazeConfig:
    width: int
    height: int
    entry: tuple[int, int]
    exit: tuple[int, int]
    output_file: str
    perfect: bool
    seed: int | None = None
    algorithm: str = "backtracker"
    display: str = "terminal"
```

`ConfigLoader.load(path: str) -> MazeConfig` は context manager でファイルを開き、構文・型・範囲を検証して上記を返す。不正時は `ConfigError`（→ 14 章）を送出。

---

## 6. データモデル

### 壁のビット表現（出力・内部共通の基準）

各セルは N/E/S/W の 4 壁を 4 bit で保持する。**bit=1 が「壁あり（閉）」、bit=0 が「壁なし（開）」**。

| bit | 方向 | 重み |
|---|---|---|
| 0 (LSB) | North | 1 |
| 1 | East | 2 |
| 2 | South | 4 |
| 3 | West | 8 |

例: `0b0011 = 0x3` → North,East が閉（South,West が開）。`0b1010 = 0xA` → East,West が閉。
（PDF 本文の例: `3` は south/west が開、`A` は east/west が閉。本仕様は同一定義。）

### 内部表現

- グリッドは `list[list[int]]`（`grid[y][x]` に 0–15 の壁マスク）または `dict[tuple[int,int], int]`。実装は前者を推奨。
- 「42」用に「完全閉鎖（マスク=0xF）かつ生成・経路探索から除外する」セル集合 `blocked: set[tuple[int,int]]` を保持。
- 隣接整合性: セル `(x,y)` の East 壁と `(x+1,y)` の West 壁は常に一致させる（生成・是正で保証）。

### `MazeGenerator` が公開する構造

- `grid` プロパティ: 壁マスクの 2 次元配列（読み取り用コピー）。
- `solution` プロパティ: 入口→出口の最短経路（`list[str]`, 各要素 `"N"|"E"|"S"|"W"`）。
- `to_hex_rows() -> list[str]`: 出力ファイル用に各行を 16 進文字列化したもの。

> 公開構造は出力ファイル形式と**必ずしも同一でなくてよい**（PDF 明記）。内部は int マスク、外部出力は 16 進テキスト。

---

## 7. `MazeGenerator` クラス設計（再利用モジュール）

`mazegen/generator.py`。I/O・CLI・表示に非依存。型ヒント必須・PEP257 docstring 必須。

```python
class MazeGenerator:
    """設定から迷路を生成し、解経路と16進表現を提供する再利用可能クラス。

    座標系は (0,0)=左上、x=右、y=下。壁マスクは bit0=N,1=E,2=S,3=W、1=閉。
    """

    def __init__(
        self,
        width: int,
        height: int,
        entry: tuple[int, int],
        exit: tuple[int, int],
        *,
        perfect: bool = True,
        seed: int | None = None,
        algorithm: str = "backtracker",
    ) -> None: ...

    def generate(self) -> None:
        """迷路を生成する。制約充足と '42' 埋め込みまで完了させる。

        Raises:
            MazeParameterError: 入口/出口が不正、サイズが不能 等。
            FortyTwoTooSmallError: '42' を描けないサイズ（呼び出し側で警告化）。
        """

    @property
    def grid(self) -> list[list[int]]:
        """壁マスクの2次元配列（防御的コピー）。"""

    @property
    def solution(self) -> list[str]:
        """入口→出口の最短経路（N/E/S/W）。generate() 後に有効。"""

    def solve(self) -> list[str]:
        """BFS で最短経路を再計算して返す。"""

    def to_hex_rows(self) -> list[str]:
        """各行を16進1桁/セルの文字列に変換して返す。"""

    @property
    def used_seed(self) -> int:
        """実際に使用した乱数シード（再現用）。"""
```

- 乱数は `self._rng = random.Random(seed)` をインスタンス保持し、全ランダム処理で `self._rng` を使う（再現性）。`seed is None` のときは内部で seed を 1 つ生成して `used_seed` に保持。
- `algorithm` は `"backtracker"`（既定）/`"prim"`/`"kruskal"`。
- `__init__` では検証のみ。重い処理は `generate()`。
- `mazegen/__init__.py` で `MazeGenerator` と例外群を公開。

---

## 8. 迷路生成アルゴリズム

### 推奨: 再帰的バックトラッカ（recursive backtracker / DFS）

- 全セルを「壁で囲まれた」状態から開始（全マスク=0xF、ただし「42」blocked と外周は別扱い）。
- ランダム DFS で隣接セルを訪問し、訪問時に両セル間の壁を 1 枚開ける（双方向に整合させる）。
- 結果は**全域木**＝全セル連結・閉路なし＝**完全迷路（経路が唯一）**。`PERFECT=True` を自然に満たす。
- `blocked`（「42」セル）は探索対象から除外し、その分を迂回しても全連結になるよう開始セル選択と接続を保証。

### `PERFECT=False` の扱い

完全迷路を生成後、内部壁の一部をランダムに追加で取り除いて閉路（複数経路）を導入する。除去本数は `width*height` に比例した割合（例: 内部壁の 5–10%）。除去しても **2 セル幅超の開放空間を作らない**（9 章の検査を通す）。

### 再現性

`SEED` 指定時は `random.Random(seed)` により完全に決定的。未指定時も実際に使った seed を `used_seed` で取得でき、README/表示・出力に記録可能（PDF「reproducibility via a seed is required」）。

### 代替アルゴリズム

`prim`（ランダム化 Prim）/`kruskal`（素集合）も完全迷路を生成。`algorithm` キーで選択。**採用理由は README に記載**（バックトラッカは実装が単純で長い通路が出やすい等）。

---

## 9. 制約充足ロジック（`mazegen/constraints.py`）

`generate()` 内で順に保証/是正する。

1. **入口・出口の妥当性**: 範囲内、相異、外周セル上。違反 → `MazeParameterError`。
2. **外周の壁**: 迷路の外周セルは、迷路外側に面する辺の壁を必ず閉じる。ただし入口・出口セルの外向き辺は「開口部」として開ける（出入口の表現。実装方針は README に明記）。
3. **隣接整合性**: 任意の隣接セル対で共有辺の壁状態が一致（`(x,y).E == (x+1,y).W` 等）。生成時に双方向更新し、最後に検査。
4. **全連結・孤立なし**: `blocked` を除く全セルが入口から到達可能であること（BFS/flood fill で検査）。未到達があれば壁を 1 枚開けて接続（是正）。
5. **開放空間 ≤ 2 セル幅**: 任意の 3×3 セル窓が「内部壁ゼロ（全開放）」になっていないことを検査。`2×3`/`3×2` は許容、`3×3` 全開放は禁止。違反箇所には壁を 1 枚追加して是正し、是正後に 3・4 を再検査（収束まで反復、上限回数を設けて無限ループ防止）。
6. 反復是正で解消不能なら `MazeGenerationError`。

> 検査関数はそれぞれ純粋関数（grid を受け取り bool/違反座標を返す）として実装し、pytest で単体テストする。

---

## 10. 「42」パターン埋め込み

- 「42」を**完全閉鎖セル（マスク=0xF、生成・経路から除外）**の集合で描画する。
- ビットマップ的に "4" と "2" の字形を定義（例: 各文字 3×5 セルのドット行列、文字間 1 セル空け）。`blocked` に登録。
- 配置: 迷路中央付近で、入口・出口セルおよびその近傍を避ける。
- **必要最小サイズ**: 文字行列＋余白が収まること（例: 幅 ≥ 9＋余白、高さ ≥ 5＋余白程度。実装で定数化し README に明記）。
- サイズ不足で「42」を描けない場合: **コンソール（stderr）にエラーメッセージを出力して「42」を省略**し、迷路生成自体は継続（PDF 明記の挙動）。この場合も 9 章の全連結は `blocked` 無しで満たす。
- 「42」セルは生成 DFS の対象外・経路探索の通行不可。これらを除いた残りで全連結を保証する。

---

## 11. 経路探索（`mazegen/solver.py`）

- 入口→出口の**最短経路**を **BFS**（重みなしグリッド最短）で求める。
- 隣接移動は「両セル間の壁が開いている」場合のみ可。`blocked` セルは通行不可。
- 経路を方向文字列へ変換: 北へ移動=`"N"`、東=`"E"`、南=`"S"`、西=`"W"`。返り値 `list[str]`。
- 経路が存在しない（到達不能）→ `MazeGenerationError`（生成・是正が正しければ起こらないはず。防御的に検出）。

---

## 12. 出力ファイルフォーマット（`app/writer.py`）

`OUTPUT_FILE` に以下を書く。**全行 `\n` 終端**。`with open(path, "w", encoding="utf-8") as f:` を使用（context manager）。

1. **迷路本体**: 1 セル = 16 進 1 桁（小文字/大文字は固定。例として大文字 `0-9A-F` を採用、README に明記）。1 行 = 迷路 1 行ぶんを左→右に連結。行数 = `HEIGHT`、各行長 = `WIDTH`。
2. 続けて**空行**を 1 行。
3. その後に 3 行:
   - 入口座標（`x,y` 形式）
   - 出口座標（`x,y` 形式）
   - 入口→出口の最短経路（`N/E/S/W` の連結文字列）

出力例（イメージ; WIDTH=4,HEIGHT=3 の場合）:

```
F9...           ← 16進1桁×WIDTH の行が HEIGHT 行続く
...
                ← 空行
0,0             ← 入口
3,2             ← 出口
ESES...         ← 最短経路（N/E/S/W）
```

- 「42」blocked セルは完全閉鎖なので `F` で出力される（壁マスク=0xF）。
- 課題に**付属の validation スクリプト**で整合検査される前提。`to_hex_rows()` の桁順・行順・空行・3 行の順序を厳守。

### 付属 validation スクリプトの実挙動（`output_validator.py`）

同梱の `output_validator.py`（実コードを精査済み）が**実際に何を検査し、何を検査しないか**を踏まえて出力を作ること。`python3 output_validator.py <output_file>` で実行する。

- **読み取り範囲**: 先頭から**最初の空行まで**を迷路グリッドとして読む。空行以降（入口/出口/最短経路の 3 行）は**一切検査しない**。
- **検査内容**: 各セルについて、隣接 4 方向の**共有壁ビットが相手セルと一致**することのみ検査:
  - 北: 自セル bit0(N) == 上セル bit2(S)
  - 東: 自セル bit1(E) == 右セル bit3(W)
  - 南: 自セル bit2(S) == 下セル bit0(N)
  - 西: 自セル bit3(W) == 左セル bit1(E)

  これは §6 のビット定義（bit0=N,1=E,2=S,3=W / 1=閉）と**完全一致**。
- **16 進**: `int(c, 16)` のため**大文字小文字どちらでも可**（出力側は大文字 `0-9A-F` で統一を推奨）。
- **検査しない**（スクリプト冒頭コメントに明記）: 外周の壁、全連結/孤立、`PERFECT` の唯一性、「42」パターン、入口/出口/最短経路の妥当性、ファイルの形式不正そのもの。
  → これらは validator では担保されないため、**自前の単体テスト（§18）と §9/§10/§11 のロジックで保証**すること。
- 各行のセル数（`g[0]` の長さ）が全行同一の矩形である前提。行ごとにセパレータを入れない（16 進数字の連結のみ）。

> 結論: validator を通すには「隣接壁の双方向整合」を生成段階で必ず満たすこと（§9-3）。
> ただし validator 通過＝課題合格ではない。validator が見ない要件は別途検証する。

---

## 13. 視覚表示（`app/render/`）

ターミナル ASCII レンダリング（**必須**）または MiniLibX（**任意拡張**）。

### ターミナル ASCII

- 壁を罫線（`#`/`+`/`-`/`|` 等）、開口を空白で描画。
- 入口・出口・最短経路・「42」を区別して表示（色付け可）。
- セル境界の整合（隣接壁一致）が見た目に出るよう、セルを 2 文字以上の幅で描く実装を推奨。

### 必須の対話操作

| 操作 | 内容 |
|---|---|
| 再生成 | 新しい迷路を生成し再描画（seed を変える） |
| 経路表示の切替 | 入口→出口最短経路の表示/非表示 |
| 壁色変更 | 壁の色を切り替え |
| （任意）「42」配色 | 「42」セルに専用色 |

- 追加の対話操作を足してよい（PDF 許容）。
- 非対話環境（パイプ実行・CI）では入力待ちで停止しないよう、TTY 判定で描画のみにフォールバックする。
- MLX 実装時は `DISPLAY=mlx` で切替。リソース（ウィンドウ等）は確実に解放。
- MLX ライブラリは課題配布物として同梱済み（`提出用/a_maze_ing/` の `mlx-2.2-py3-{fedora,ubuntu}-any.whl` / `mlx_CLXV-2.2.tgz`）。**Linux 専用**のため、`pip install ./mlx-2.2-py3-ubuntu-any.whl` 等で導入し、Windows では ASCII 表示にフォールバックする（§3 同梱物の注記参照）。

---

## 14. エラー処理方針（`mazegen/exceptions.py`）

例外を握り潰さず、ユーザに**明確なメッセージ**を出す。`with` でリソース確実解放。**未処理例外でクラッシュさせない**（CLI 最上位で捕捉）。

例外階層案:

```python
class MazeError(Exception): ...
class ConfigError(MazeError): ...            # 設定ファイル不正/構文/型/欠落
class MazeParameterError(MazeError): ...     # 入口/出口/サイズが不能
class MazeGenerationError(MazeError): ...    # 是正不能・到達不能
class FortyTwoTooSmallError(MazeError): ...  # "42" が描けない（→ 警告化して継続）
```

想定エラーと対応:

| 状況 | 例外 | 挙動 |
|---|---|---|
| 引数の個数違い | — | 使用法を表示、exit 2 |
| 設定ファイルが無い/読めない | `ConfigError` | メッセージ表示、exit 1 |
| `KEY=VALUE` 構文不正 / 型不正 / 必須キー欠落 | `ConfigError` | 行番号付きメッセージ、exit 1 |
| 入口・出口が範囲外/同一/非外周 | `MazeParameterError` | メッセージ、exit 1 |
| 制約是正が収束しない/到達不能 | `MazeGenerationError` | メッセージ、exit 1 |
| 「42」が描けないサイズ | `FortyTwoTooSmallError` | **stderr に警告し継続**（exit 0 もあり得る） |
| 出力ファイルが書けない | `OSError` 系を `MazeError` 化 | メッセージ、exit 1 |

---

## 15. 再利用パッケージ（`mazegen-*`）

- 迷路生成ロジックを `mazegen/` パッケージにまとめ、**pip でインストール可能**にする。
- パッケージ名は `mazegen-*`。ビルド成果物（`.whl` または `.tar.gz`）を **git リポジトリのルート**に置く。例: `mazegen-1.0.0-py3-none-any.whl`。
- ソースからの再ビルドに必要な要素一式（`pyproject.toml` 等）をリポジトリに含める。評価時に「clean な venv でツールを入れて再ビルド」を求められる。

### `pyproject.toml` 骨子

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "mazegen"
version = "1.0.0"
description = "Reusable maze generator (A-Maze-ing)"
requires-python = ">=3.10"

[tool.hatch.build.targets.wheel]
packages = ["mazegen"]
```

### ビルド/インストール手順（README にも記載）

```bash
python3 -m venv .venv && . .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install build
python3 -m build            # dist/ に .whl と .tar.gz 生成
cp dist/mazegen-1.0.0-py3-none-any.whl .        # git ルートへ配置
pip install mazegen-1.0.0-py3-none-any.whl
```

### 利用サンプル（README とパッケージ docstring に記載）

```python
from mazegen import MazeGenerator

gen = MazeGenerator(20, 15, entry=(0, 0), exit=(19, 14),
                     perfect=True, seed=42)
gen.generate()
grid = gen.grid                 # list[list[int]] 壁マスク
path = gen.solution             # ['E','S','E', ...]
rows = gen.to_hex_rows()        # ['F9..', ...]
```

ドキュメントには最低限「インスタンス化・基本利用例」「カスタムパラメータ（サイズ・seed）」「生成構造と解へのアクセス」を含める。

---

## 16. Makefile 仕様

| ターゲット | 内容 |
|---|---|
| `install` | 依存導入（pip/uv/pipx 等いずれか） |
| `run` | メインスクリプト実行（例: `python3 a_maze_ing.py config.txt`） |
| `debug` | pdb 等の組込みデバッガで実行（例: `python3 -m pdb a_maze_ing.py config.txt`） |
| `clean` | `__pycache__`, `.mypy_cache` 等の一時/キャッシュ削除 |
| `lint` | `flake8 .` と `mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs` |
| `lint-strict`（任意） | `flake8 .` と `mypy . --strict` |

`lint` の mypy フラグは PDF 指定どおり厳守。`lint-strict` は任意だが強く推奨。

---

## 17. README.md 要件（git ルート）

プロジェクトを知らない人（ピア/スタッフ/採用担当）が概要・実行方法・参考情報を素早く理解できること。最低限:

- **1 行目はイタリックで定型文**:
  `*This project has been created as part of the 42 curriculum by <login1>[, <login2>[, ...]].*`
- **Description** — 目的と概要
- **Instructions** — ビルド/インストール/実行方法
- **Resources** — 古典的参考文献（迷路生成アルゴリズム等）＋ **AI の利用箇所・用途の明記**
- 加えて本課題固有として:
  - 設定ファイルの完全な構造とフォーマット
  - 採用した迷路生成アルゴリズム
  - その選定理由
  - コードのどの部分が再利用可能で、どう使うか
  - チーム/プロジェクト管理（各メンバーの役割、当初計画と変遷、良かった点/改善点、使用ツール）
- 高度機能（複数アルゴリズム・表示オプション）を実装した場合はここに記載
- 言語は英語推奨（または campus の主要言語）

---

## 18. 品質基準

- Python **3.10+**
- **flake8** 準拠（無警告）
- **mypy** を**全関数エラーゼロ**で通す（`lint` のフラグ、可能なら `--strict`）
- 関数・クラスに **PEP257 docstring**（Google または NumPy スタイル）
- 例外を握り潰さない／リソースは context manager
- **pytest/unittest** で単体テスト（エッジケース含む。提出・採点対象外だが品質担保に必須）
- `.gitignore` で Python 生成物（`__pycache__/`, `*.pyc`, `.mypy_cache/`, `dist/`, `.venv/` 等）を除外

---

## 19. 受け入れ基準チェックリスト（PDF 必須要件 ↔ 実装検証）

- [ ] `python3 a_maze_ing.py config.txt` で起動し、引数 1 個・名前固定（`a_maze_ing.py`）
- [ ] 不正設定・ファイル無し・構文不正・不能パラメータでもクラッシュせず明確なメッセージ
- [ ] 設定: `KEY=VALUE`、`#` コメント無視、必須6キー（WIDTH/HEIGHT/ENTRY/EXIT/OUTPUT_FILE/PERFECT）処理
- [ ] 既定 `config.txt` をリポジトリに同梱
- [ ] ランダム生成だが `SEED` で完全再現可能
- [ ] 各セル N/E/S/W に 0–4 壁、bit0=N,1=E,2=S,3=W、1=閉
- [ ] 入口・出口が範囲内・相異・外周、外周に壁、出入口は開口
- [ ] 隣接セルの共有壁が常に整合
- [ ] 孤立セルなし・全連結（「42」セルを除く）
- [ ] 開放空間が 2 セル幅以下（3×3 全開放が存在しない、2×3/3×2 は可）
- [ ] 可視「42」が完全閉鎖セルで描かれる／小さすぎる場合はコンソールにエラー出力し省略
- [ ] `PERFECT=True` で入口⇄出口の経路が唯一（完全迷路）
- [ ] 出力: 16進1桁/セル・1行1迷路行 → 空行 → 入口 / 出口 / 最短経路（N/E/S/W）、全行 `\n`
- [ ] 付属 validation スクリプトで出力が整合
- [ ] 視覚表示（ターミナル ASCII 必須）＋対話操作（再生成/経路表示切替/壁色変更〔/42色〕）
- [ ] 迷路生成が単一クラス `MazeGenerator` で独立モジュール化、I/O・CLI 非依存
- [ ] `mazegen-*` を git ルートに `.whl`/`.tar.gz` で配置、ソースから再ビルド可能
- [ ] 利用ドキュメント（README＋モジュール）に: 使い方例 / カスタムパラメータ / 構造・解アクセス
- [ ] `Makefile`: install/run/debug/clean/lint〔/lint-strict〕、lint の mypy フラグ厳守
- [ ] README: 1 行目イタリック定型文＋Description/Instructions/Resources＋固有セクション
- [ ] flake8/mypy/PEP257 準拠、`.gitignore` 同梱

---

### 付記（実装外メモ）

- **実装済み**（2026-05-16）: `a_maze_ing.py` / `mazegen/`（codec, exceptions, algorithms, constraints, fortytwo, solver, generator）/ `app/`（config_loader, writer, render/terminal）/ `config.txt` / `Makefile` / `pyproject.toml` / `README.md` / `.gitignore` / `tests/` / `conftest.py` を本仕様に従い新規作成。検証結果: 既定 config 実行成功、`output_validator.py` 整合（backtracker/prim/kruskal・PERFECT True/False とも）、flake8 クリーン、mypy（subject フラグ）エラーゼロ（18 ファイル）、pytest 16 件パス、`mazegen` を wheel ビルド→単独 import 成功、CLI エラー処理（exit 2/1、クラッシュ無し）確認。
- 仕様との差異（軽微・許容範囲）: MLX 表示は §13 のとおり**任意拡張**として未実装（推測 API のダミー実装を避けた）。`DISPLAY=mlx` 指定時は通知してターミナル ASCII にフォールバック（PDF は「ターミナル ASCII か MLX のいずれか」で要件充足）。SPEC §3 の `app/render/mlx.py` は作成していない。
- フォルダ統一済み: 旧 `提出用/A-Maze-ing/`（提供物）と `提出用/a_maze_ing/`（SPEC）を `提出用/a_maze_ing/` に統合。命名は必須メインファイル `a_maze_ing.py` および `pm00`〜`pm05` の規則に合わせ小文字＋アンダースコア。
- `提出用/a_maze_ing/` の現状: `SPEC.md`（本書）＋課題配布物（`output_validator.py`, `mlx_CLXV-2.2.tgz`, `mlx-2.2-py3-{fedora,ubuntu}-any.whl`）。
- 仕様書作成のために一時生成した `python_module/.venv_pdf/` と `python_module/_pdftxt/` は本課題の成果物ではない（不要なら削除可）。
- git への追加・コミット・push はユーザー指示があるまで行わない。
