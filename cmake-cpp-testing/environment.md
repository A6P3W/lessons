# 受講者向け環境手順書 (environment.md)

本教材を学習・実行するための環境要件とセットアップ手順です。

---

## 1. 必要要件

| ツール             | 推奨バージョン                                    | 確認コマンド                   | 備考                                                      |
| :----------------- | :------------------------------------------------ | :----------------------------- | :-------------------------------------------------------- |
| **C++ コンパイラ** | C++17 以上対応<br>(GCC 9+, Clang 10+, MSVC 2019+) | `g++ --version`<br>または `cl` | 最新のC++標準機能を使用                                   |
| **CMake**          | 3.20 以上                                         | `cmake --version`              | `FetchContent` やモダンCMake構文を使用                    |
| **CTest**          | CMake付属                                         | `ctest --version`              | CMakeインストール時に自動同梱                             |
| **ビルドシステム** | Ninja または Make / MSBuild                       | `ninja --version`              | Ninjaを推奨（高速ビルド）                                 |
| **Git**            | 2.20 以上                                         | `git --version`                | CMake `FetchContent` でGoogleTestを自動取得するために必要 |

---

## 2. 動作確認（疎通チェック）

端末（PowerShell、Bash、コマンドプロンプト等）を開き、以下のコマンドで環境が有効か確認してください。

```bash
cmake --version
ctest --version
git --version
```

### Windows (MSVC または MinGW) の場合

- **MinGW-w64 (GCC) + Ninja**: `g++` と `ninja` がPATHに通っていることを確認してください。
- **Visual Studio (MSVC)**: 「Developer Command Prompt for VS」または Visual Studio のターミナルから実行するか、MSVCの環境変数が設定されている状態で実行してください。

---

## 3. 基本的なビルド・テスト実行手順

本教材の各演習課題ディレクトリ（例: `./exercises/ex01-ctest-basics`）は、それぞれ独立したCMakeプロジェクトになっています。

### ビルド手順

各演習ディレクトリに移動し、以下のコマンドを実行します：

```bash
# 1. 演習ディレクトリに移動
cd exercises/ex01-ctest-basics

# 2. CMake構成（ビルドディレクトリ作成）
cmake -B build -G Ninja -DCMAKE_BUILD_TYPE=Debug

# 3. ビルド実行
cmake --build build
```

> **Note**: Ninja を使用しない場合は `-G Ninja` を省略できます（デフォルトのジェネレータが使われます）。

### テスト実行手順

ビルドが完了したら、`ctest` コマンドでテストを実行します：

```bash
# テスト実行（失敗時に詳細出力を表示）
ctest --test-dir build --output-on-failure
```

特定のテストのみを実行したい場合（例: 名前でフィルタリング）：

```bash
ctest --test-dir build -R <テスト名> --output-on-failure
```

詳細ログ（標準出力・各テストケースの経過）を見たい場合：

```bash
ctest --test-dir build -V
```

---

## 4. トラブルシューティング

### Q1. `FetchContent` で GoogleTest のダウンロードが失敗する

- **原因**: インターネット接続が切れているか、プロキシ等の環境下でGitHubへのアクセスが制限されている可能性があります。
- **対処**: インターネット接続を確認するか、Gitのプロキシ設定を確認してください。

### Q2. テストバイナリが実行時にDLLを見つけられない（Windows / MinGW）

- **原因**: 共有ライブラリ（DLL）の出力先がPATHに含まれていない場合があります。
- **対処**: 本教材の演習はすべて静的ライブラリ（`STATIC`）またはヘッダーオンリーで構成しているため通常は発生しませんが、もし発生した場合はビルド設定で `BUILD_SHARED_LIBS=OFF` を明示してください。

---

[← 目次に戻る](./README.md) | [第1章へ進む →](./01-why-testing-and-ctest.md)
