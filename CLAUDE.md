# プロジェクトルール (Python Module)

42 系 Python 課題（pm00〜pm10 + a_maze_ing）の作業ルール。
Claude Code はこのファイルを毎回読むので、ここに書かれた規約を遵守すること。

---

## ディレクトリ構成

```
python_module/
├── CLAUDE.md                # このファイル（ルール）
├── .gitignore
├── pmXX.pdf                 # 課題 PDF（ルート直下にも置く慣例）
├── a_maze_ing.pdf
├── _pdftxt/                 # PDF テキスト抽出（作業用・Git管理外）
├── .venv_pdf/               # 仮想環境（Git管理外）
└── 提出用/                  # 提出物本体（このツリーが採点対象）
    ├── TESTING_GUIDE.md     # 全課題の実行ガイド（解説）
    ├── pmXX/
    │   ├── pmXX.pdf         # 課題 PDF（解説）
    │   └── exN/             # 各 exercise の実装
    └── a_maze_ing/          # 大課題：迷路ジェネレータ
        ├── a_maze_ing.py    # エントリポイント
        ├── app/, mazegen/   # 実装
        ├── tests/           # pytest
        ├── README.md, SPEC.md   # 解説
        ├── pyproject.toml, Makefile, .flake8, conftest.py
        ├── output_validator.py  # subject 提供
        ├── mlx-*.whl, mlx_CLXV-*.tgz   # subject 提供
        └── mazegen-1.0.0-py3-none-any.whl  # 提出要件で root に置く
```

---

## Git 管理ルール

### コミットするもの

1. **提出コード** — `提出用/pmXX/exN/*.py` などすべての実装ファイル
2. **課題遂行に必要なデータファイル** — 例: `pm04/exN/ancient_fragment.txt`
3. **解説 / 仕様ファイル**
   - `README.md`, `SPEC.md`, `TESTING_GUIDE.md`
   - 課題 PDF（`pmXX.pdf`, `a_maze_ing.pdf` — ルートと `提出用/pmXX/` 両方）
4. **プロジェクト設定** — `pyproject.toml`, `Makefile`, `.flake8`, `.gitignore`, `conftest.py`
5. **配布アーティファクト** — subject 要件で配置必須のもの
   - `mazegen-1.0.0-py3-none-any.whl`（`提出用/a_maze_ing/` 直下）
6. **subject 提供アセット** — `output_validator.py`, `mlx-*.whl`, `mlx_CLXV-*.tgz` 等

### コミットしないもの（**提出されない非解説ファイル**）

`.gitignore` で既に除外済み。新規ファイル追加時は事前に `git status` で確認すること。

- **キャッシュ**: `__pycache__/`, `.mypy_cache/`, `.pytest_cache/`
- **ビルド出力**: `dist/`, `build/`, `*.egg-info/`
- **仮想環境**: `.venv/`, `.venv_pdf/`
- **生成ファイル**: `maze.txt`, `提出用/pm04/ex3/new_archive.txt`
- **作業用 PDF テキスト抽出**: `_pdftxt/`
- **Claude Code ローカル設定**: `**/.claude/settings.local.json`

### コミット粒度

| 種類 | 粒度 |
|------|------|
| `pmXX/exN/` 課題 | **ex 1 つにつき 1 コミット** |
| `a_maze_ing` のような大課題 | 1 プロジェクト 1 コミット（論理単位で分割可） |

### プッシュタイミング

- **1 つの pm 全体が完了したらまとめて `git push`**
- 中間状態（ex0 だけ終わった、など）では push しない
- 大課題（a_maze_ing 等）はプロジェクト完了時に push

### コミットメッセージ規約

```
pm00 ex0: ft_hello_garden
pm00 ex1: ft_garden_name
...
pm00 ex7: ft_seed_inventory
a_maze_ing: initial implementation
```

- 形式: `<scope>: <内容>` を基本に、英数字小文字 + 日本語可
- scope は `pmXX exN` または `a_maze_ing`
- 内容は要点 1 行。詳細が必要な場合のみ本文に追記
- `Co-Authored-By` 行は付けない（個人提出物のため）

---

## 作業フロー

### A. 新しい課題 (pmXX) を始めるとき

1. ルート直下に `pmXX.pdf` があることを確認（無ければ配置）
2. `提出用/pmXX/` を作成し、PDF を `提出用/pmXX/pmXX.pdf` にコピー
3. `_pdftxt/pmXX.txt`（任意）に PDF をテキスト化して仕様を確認
4. `提出用/pmXX/exN/` を作成して該当ファイルを実装

### B. 1 つの ex が完了したとき

1. **動作確認** — PDF の「期待出力」と一致するか実行して確認
   ```powershell
   cd 提出用/pmXX/exN
   python -c "from ft_xxx import ft_xxx; ft_xxx()"
   ```
2. **TESTING_GUIDE.md 更新** — 該当 ex の実行例と期待出力を追記
3. **staging 確認** — `git status` で **提出ファイルのみ** が新規/変更になっているか確認
4. **コミット**
   ```powershell
   git add 提出用/pmXX/exN/ 提出用/TESTING_GUIDE.md
   git commit -m "pmXX exN: <内容>"
   ```
5. **push しない**（pm 全体が終わるまで保留）

### C. 1 つの pm が全部完了したとき

1. 全 ex を一度通しで動作確認
2. `提出用/pmXX/pmXX.pdf` の存在確認
3. `git log --oneline` で全 ex 分のコミットが揃っているか確認
4. `git push`

### D. 大課題 (a_maze_ing 等) のフロー

1. `提出用/a_maze_ing/` 配下に実装
2. lint / 型チェック / テストを通す
   ```powershell
   cd 提出用/a_maze_ing
   make lint
   make test
   ```
3. ホイールビルド（必要な場合）
   ```powershell
   python -m build           # dist/ に生成（Git管理外）
   Copy-Item dist/mazegen-1.0.0-py3-none-any.whl .   # 提出物ルートに配置
   ```
4. `git status` でキャッシュ・`dist/`・生成ファイルが含まれていないことを確認
5. コミット → push
   ```powershell
   git add 提出用/a_maze_ing/
   git commit -m "a_maze_ing: <内容>"
   git push
   ```

---

## コミット前チェックリスト

- [ ] `git status` で **提出ファイル + 解説のみ** が staged になっている
- [ ] キャッシュ／生成ファイル／仮想環境が混入していない
- [ ] PDF の期待出力と実行結果が一致した（該当する場合）
- [ ] コミットメッセージが規約 (`pmXX exN: ...` または `a_maze_ing: ...`) に沿っている
- [ ] pm 全体完了時のみ `git push`

---

## Claude Code への指示

- 「ex を実装して」と言われたら、上記 **作業フロー B** に従い、コミットまで実施。push は明示指示があるまでしない
- 提出ファイル以外をうっかり `git add` しない（`git add .` や `git add -A` は使わない）
- `git add` は **ファイル単位または明示的なディレクトリ単位**で行う
- 新しく出てきたファイルが「提出物 / 解説 / 除外対象」のどれか判断できなければユーザに確認する
- destructive な git 操作（`reset --hard`, `push --force`, `clean -f` 等）は実行前に必ず確認
