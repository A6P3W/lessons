# Contributing

このリポジトリへ教材を追加・修正する際のルールです。

---

## コミット規則

```text
<type>(<scope>): <summary>
```

※ レッスン外の変更（`chore`）では `(<scope>)` を省略します。

### `type` 一覧

| type | 用途 | 例 |
| :--- | :--- | :--- |
| `add` | 新しいレッスンの追加 | `add(matrix-coordinate-transforms): 行列と座標変換コースを追加` |
| `update` | 既存レッスンの更新（加筆・修正・整理） | `update(matrix-coordinate-transforms): 演習をシンプル化` |
| `chore` | レッスン外の更新（README、ルール、`.gitignore` 等） | `chore: .gitignore に Python キャッシュを追加` |

### ガイドライン

- `<scope>` は対象コースのディレクトリ名（例: `cmake-cpp-testing`, `cpp20-recursion`, `matrix-coordinate-transforms`）を指定します。
- `<summary>` は日本語で、変更内容がひと目で分かる簡潔な表現にします。

---

## 新しいコースを追加するとき

1. リポジトリ直下にケバブケース（`kebab-case`）でコースを作成します。
2. トップの [README.md](./README.md) のコース一覧にリンクを追加します。