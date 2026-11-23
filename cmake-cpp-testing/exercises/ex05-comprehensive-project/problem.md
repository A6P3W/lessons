# 演習 ex05: 銀行口座 & 送金管理システムのテスト

[第5章に戻る](../../05-practical-operations-and-coverage.md) | [解答解説へ](./solution_guide.md)

---

## 課題の目的

本演習は、全5章で学んだテスト技法の集大成です。

1. クラスの内部状態・不変条件（Invariants）の単体テスト
2. `EXPECT_THROW` による例外ハンドリングの検証
3. Test Fixture（`TEST_F`）によるテスト環境の構造化
4. GoogleMock による監査ロガーの振る舞い検証（正常・異常の両面）

---

## 課題内容

提供されているファイル：

- `src/account.h` / `src/account.cpp`: 銀行口座クラス `BankAccount`
- `src/audit_logger.h`: 監査ログインターフェース `IAuditLogger`
- `src/bank_service.h` / `src/bank_service.cpp`: 送金サービス `BankService`

`tests/test_bank_system.cpp` の TODO に従って、以下のテストを実装してください：

1. **TODO 1**: `IAuditLogger` を実装するモッククラス `MockAuditLogger` を定義する。
2. **TODO 2**: `BankAccount` の入出金、境界値（0 や負数）、残高不足例外の単体テストを作成する。
3. **TODO 3**: 共通の口座ペア（残高 1000 と 500）およびモックロガーを提供する Fixture `BankServiceTest` を実装する。
4. **TODO 4**: 送金成功シナリオをテストする（残高更新 + ログ記録 `success=true` の検証）。
5. **TODO 5**: 残高不足による送金失敗シナリオをテストする（残高不変 + ログ記録 `success=false` の検証）。

---

## ビルド & 実行方法

本ディレクトリ（`exercises/ex05-comprehensive-project`）で以下を実行します：

```bash
# 1. ビルド設定
cmake -B build -G Ninja

# 2. ビルド
cmake --build build

# 3. CTest でテスト実行
ctest --test-dir build --output-on-failure
```

すべてのテストケースが PASS すれば、本コースのすべての演習課題がクリアとなります！おめでとうございます！

実装に迷った場合は、`solution.cpp` および [解答解説 (solution_guide.md)](./solution_guide.md) を参照してください。
