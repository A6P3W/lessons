# ex04 解説: モックによる外部依存の切り離し

[演習問題に戻る](./problem.md) | [第4章に戻る](../../04-googlemock-and-di.md)

---

## 1. 解法の着眼点・アプローチ

### ① `Times(0)` による不要な処理の防止チェック

モックの真価の1つは、「呼ばれてはならない関数が呼ばれていないか」を検証できる点にあります。  
例えば `is_connected()` が `false` だった場合、ハードウェアが存在しないため、温度や湿度のレジスタを読みに行くとハードウェアエラーや遅延が発生します。  
`EXPECT_CALL(mock, get_temperature_celsius()).Times(0);` と記述しておくことで、もしコードのバグで無駄な呼び出しが行われた場合にテストが自動的に失敗してくれます。

### ② `Throw` による耐障害性（フォールトインジェクション）

本物のセンサーで「通信パケット破損」や「電源電圧低下によるI2Cエラー」を起こすのは困難ですが、モックであれば：

```cpp
EXPECT_CALL(mock, get_temperature_celsius())
    .WillOnce(Throw(std::runtime_error("I2C Bus Error")));
```

と書くだけで、いつでも確実に異常系を発生させられます。プロダクションコードが適切に `catch` して `SystemFault` にフォールバックできているかを検証する理想的な方法です。

---

## 2. よくある間違い・注意点 (Gotchas)

1. **`EXPECT_CALL` の記述順序**:
   `EXPECT_CALL` は必ず **「対象メソッドが呼ばれる前」**（すなわち `station.check_weather_alert()` の前）に設定する必要があります。呼び出しの後に書いてもモックは記録してくれません。
2. **デフォルトの戻り値警告 (Uninteresting mock function call)**:
   `EXPECT_CALL` で明示的に指定していないメソッドが呼ばれると、gMock はコンソールに警告を出力します。これを厳格にエラーにしたい場合は `testing::StrictMock<MockSensor>` を、警告を無視したい場合は `testing::NiceMock<MockSensor>` を使用します。
