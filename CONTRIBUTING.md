# Contributing

このリポジトリへ教材を追加・修正する際のルールです。

---

## コミット規則

[Conventional Commits](https://www.conventionalcommits.org/) をベースに、`scope` にコースのディレクトリ名を入れる形式を使用します。

```text
<type>(<scope>): <summary>
```

※ リポジトリ全体に関わる変更では `(<scope>)` を省略します。

### `type` 一覧


| type       | 用途                           | 例                                                                                 |
| :---------- | :---------------------------- | :--------------------------------------------------------------------------------- |
| `feat`     | 新しいコース・章・演習の追加               | `feat(matrix-coordinate-transforms): add matrix and coordinate transforms course` |
| `fix`      | 誤字脱字・数式ミス・コード/解答の修正          | `fix(cpp20-recursion): fix boundary condition in binary search`                   |
| `docs`     | README・環境手順・解説文の加筆や改善        | `docs: add root README`                                                           |
| `refactor` | 構成の整理・コード例のリファクタリング          | `refactor(cmake-cpp-testing): reorganize exercise layout`                         |
| `chore`    | `.gitignore` やツール設定など教材以外の作業 | `chore: update .gitignore for python cache`                                       |


### ガイドライン

- `<scope>` は対象コースのディレクトリ名（例: `cmake-cpp-testing`, `cpp20-recursion`, `matrix-coordinate-transforms`）を指定します。
- `<summary>` は変更内容がひと目で分かる簡潔な表現にします。

---

## 新しいコースを追加するとき

1. リポジトリ直下にケバブケース（`kebab-case`）でコースを作成します。
2. トップの [README.md](./README.md) のコース一覧にリンクを追加します。