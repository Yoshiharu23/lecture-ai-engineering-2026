# step1
uv run --with mlflow==3.18.0 python -m app.gate

2026/12/13 00:53:49 INFO mlflow.store.db.utils: Creating initial MLflow database tables...
2026/12/13 00:53:49 INFO mlflow.store.db.utils: Updating database tables
[条件] モデル gemini-3.5-flash-lite ／ 指示 b922c00126d0 ／ 評価セット data/eval/lec08_regression.jsonl v1 ／ コミット 9975018
[段階0] テストを実行します（LLM を呼びません）
  28 passed in 7.36s
  ベースラインから変わったもの: なし（答えを決めるものは同じです。CI なら段階1を省けます）
[段階1] 退行ケース 3 件で回答を作り、ルールで判定します（LLM を呼びます）
  lec01-5steps   出典 ✓  検索 ✓  検索エラーなし ✓  根拠の回 ✓  → 合格（モデル応答 2 回・2.8 秒）
  lec02-lora     出典 ✓  検索 ✓  検索エラーなし ✓  根拠の回 ✓  → 合格（モデル応答 2 回・1.9 秒）
  lec03-loop     出典 ✓  検索 ✓  検索エラーなし ✓  根拠の回 ✓  → 合格（モデル応答 3 回・2.9 秒）
[集計]
  退行ケースの合格率: 1.00（ベースライン 1.00 ± 0.00）
  出典付与率: 1.00（ベースライン 1.00 ± 0.00）
  検索エラーの割合: 0.00（ベースライン 0.00）
  1回の質問のモデル応答: 2.33（ベースライン 2.33）
  1回の質問の時間: 平均 2.5 秒・中央値 2.8 秒・最大 2.9 秒（ベースライン 平均 2.6 秒）
[判定] 合格：退行ケースはすべて合格しました
[run] MLflow に記録しました（experiment: lec08-gate ／ run: 9975018）
  画面で見るには、別のターミナルで次を実行します:
  uv run --with mlflow==3.18.0 mlflow server --backend-store-uri sqlite:///.cache/mlflow/mlflow.db --port 5000
2026/12/13 00:54:19 INFO mlflow.tracing.export.async_export_queue: Flushing the async trace logging queue before program exit. This may take a while...

# step2
uv run --with mlflow==3.18.0 python -m app.gate --name 出典の指示なし
echo $?

[条件] モデル gemini-3.5-flash-lite ／ 指示 f5b3ae3f5037 ／ 評価セット data/eval/lec08_regression.jsonl v1 ／ コミット 9975018（未コミットの変更あり）
[段階0] テストを実行します（LLM を呼びません）
  28 passed in 5.18s
  ベースラインから変わったもの: 指示（答えが変わりうるので、段階1で測る必要があります）
[段階1] 退行ケース 3 件で回答を作り、ルールで判定します（LLM を呼びます）
  lec01-5steps   出典 ✗  検索 ✓  検索エラーなし ✓  根拠の回 ✗  → 不合格（モデル応答 2 回・1.6 秒）
      回答の冒頭: 第1回講義資料によると、AIエンジニアリングは以下の5つの工程の繰り返し（改善サイクル）として説明されています。  1. **問題設定**    - 入力和出力…
  lec02-lora     出典 ✗  検索 ✓  検索エラーなし ✓  根拠の回 ✗  → 不合格（モデル応答 2 回・1.7 秒）
      回答の冒頭: 第2回の講義資料によると、LoRAでは以下のようになっています。  - **何を固定するか**：   - 元のモデルの重み（本体）は固定し、学習させません。  …
  lec03-loop     出典 ✗  検索 ✓  検索エラーなし ✓  根拠の回 ✗  → 不合格（モデル応答 2 回・1.4 秒）
      回答の冒頭: 第3回講義資料によると、エージェントの「ループ」は、**ツールの結果を自動的にモデルに入力する仕組み**として説明されています。  具体的には、モデルを動かすプ…
[集計]
  退行ケースの合格率: 0.00（ベースライン 1.00 ± 0.00）
  出典付与率: 0.00（ベースライン 1.00 ± 0.00）
  検索エラーの割合: 0.00（ベースライン 0.00）
  1回の質問のモデル応答: 2.00（ベースライン 2.33）
  1回の質問の時間: 平均 1.6 秒・中央値 1.6 秒・最大 1.7 秒（ベースライン 平均 2.6 秒）
[判定] 不合格：退行ケースのうち 3 件が不合格です。この変更はゲートで止まります
[run] MLflow に記録しました（experiment: lec08-gate ／ run: 出典の指示なし）
  画面で見るには、別のターミナルで次を実行します:
  uv run --with mlflow==3.18.0 mlflow server --backend-store-uri sqlite:///.cache/mlflow/mlflow.db --port 5000
2026/12/13 01:40:09 INFO mlflow.tracing.export.async_export_queue: Flushing the async trace logging queue before program exit. This may take a while...
1

# step3
[条件] モデル gemini-3.5-flash-lite ／ 指示 b922c00126d0 ／ 評価セット data/eval/lec08_regression.jsonl v1 ／ コミット 9975018
[段階0] テストを実行します（LLM を呼びません）
  28 passed in 4.73s
  ベースラインから変わったもの: なし（答えを決めるものは同じです。CI なら段階1を省けます）
[段階1] 退行ケース 3 件で回答を作り、ルールで判定します（LLM を呼びます）
  lec01-5steps   出典 ✓  検索 ✓  検索エラーなし ✓  根拠の回 ✓  → 合格（モデル応答 2 回・2.1 秒）
  lec02-lora     出典 ✓  検索 ✓  検索エラーなし ✓  根拠の回 ✓  → 合格（モデル応答 2 回・1.7 秒）
  lec03-loop     出典 ✓  検索 ✓  検索エラーなし ✓  根拠の回 ✓  → 合格（モデル応答 3 回・2.9 秒）
[集計]
  退行ケースの合格率: 1.00（ベースライン 1.00 ± 0.00）
  出典付与率: 1.00（ベースライン 1.00 ± 0.00）
  検索エラーの割合: 0.00（ベースライン 0.00）
  1回の質問のモデル応答: 2.33（ベースライン 2.33）
  1回の質問の時間: 平均 2.2 秒・中央値 2.1 秒・最大 2.9 秒（ベースライン 平均 2.6 秒）
[判定] 合格：退行ケースはすべて合格しました
[run] MLflow に記録しました（experiment: lec08-gate ／ run: 元に戻した）
  画面で見るには、別のターミナルで次を実行します:
  uv run --with mlflow==3.18.0 mlflow server --backend-store-uri sqlite:///.cache/mlflow/mlflow.db --port 5000
2026/12/13 01:54:16 INFO mlflow.tracing.export.async_export_queue: Flushing the async trace logging queue before program exit. This may take a while...