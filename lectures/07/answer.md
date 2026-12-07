# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：Plan: 36 to add, 0 to change, 0 to destroy.
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
  # aws_lambda_function.chat will be created
  + resource "aws_lambda_function" "chat" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "./.build/chat_lambda.zip"
      + function_name                  = "simplechat-chat"
      + handler                        = "index.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + region                         = "us-east-1"
      + reserved_concurrent_executions = -1
      + response_streaming_invoke_arn  = (known after apply)
      + role                           = (known after apply)
      + runtime                        = "python3.14"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "97za2F2JQ5p2DkQFhVZZKgsRebHPG5rElraaqnXIPoM="
      + source_code_size               = (known after apply)
      + tags_all                       = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + timeout                        = 30
      + version                        = (known after apply)

      + environment {
          + variables = {
              + "MODEL_ID"                = "us.amazon.nova-lite-v1:0"
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }
```

- STEP 4 の apply の最後の行：website_bucket_name = "simplechat-web-2a4d1a8cb9262d343018d8ae00"
- STEP 4 の `cloudfront_distribution_id`： "E18M1WWHGHLBXR"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401 
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：REPORT RequestId: 1b1720ce-792f-41a7-ab87-5eed3028d93d        Duration: 3860.97 ms    Billed Duration: 3861 ms        Memory Size: 128 MB Max Memory Used: 90 MB

```text

```

- 気づき・疑問：terraformの便利さに使って見て初めて実感した。Infraをコードで管理することで再現性と管理のレベルが大幅に向上したことを学んだ。LLMの応答の質は低いと感じた。しかし今回はクラウド上でのデプロイを学ぶことなのでそこは達成できた。理解の時間のほとんどをterraformに使用した。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：発展2
- やったこと：基礎、実装、発展１と発展２
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：実行時刻は12/6 (日)の12時半頃。使用したモデルはAmazon Nova Lite。実行時間は3.8秒。作成したチャットボットの公開範囲は世界で、ログインしたらチャットボット機能を使用できる。構成はアプリ表と同じ。VPC,SGとかの設定はしていない。月30000(100✖️10✖️30)リクエストとして指定の方法で計算したところ月$5.4となった。
- AI ツールを使った箇所と、自分で確かめた範囲：発展一人と発展２はAIを使用した。
- 気づき・疑問：このBlue/Greenは実際の現場で使用されているのかという疑問が残った。テスト環境で検証して本番環境にあげる。この本番でもさらに２環境用意するのは手間とコストの面で現実的ではないと感じた。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：temperatureを0.7から1.0に変更。ここを変更した理由はこのamazon nova liteのtemperature設計が気になったから。また確立分布の分散を大きくし、モデルの自由度を上げた状態を見ることでnova liteの特徴がわかるのではないかと思ったから。
- plan の差分（最後の行と、変わるリソース）：Plan: 0 to add, 1 to change, 0 to destroy.変わるリソースはLambda。
- 変更の前後の結果（同じ質問での違い）：「terraformとは何ですか？」と共通の質問をした。変更前ではterraformのコード付きの具体的な例が合ったが、変更後ではなかった。変更後ではその分概念の説明が丁寧にされていた。分布の分散を大きくした結果具体例が消えるという結果になった。LLMは欧米式の論、具体例、論の出力形式なのでそこを崩せて良かった。LLMの出力形式が壊れる予想が当たって良かった。
　
- 戻し方と、戻した結果：temperatureを0.7に再度戻したらコード付き具体例が復活した。amazon npva liteの具体例がつく、付かないの境界が0.7~1.0の間にあるかもしれないという面白い仮説がたった。

### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：gemini-3.5-flash-lite
- API の仕様（認証・リクエストとレスポンスの形）：まず、Cognito認証でLambdaに入る。そしてLambdaがSecrets ManagerからAPIキーを取得し、x-goog-api-keyヘッダーでGeminiに送る。リクエストは[POST https://generativelanguage.googleapis.com/v1beta/models/<MODEL_ID>:generateContent
x-goog-api-key: <Secrets Managerから取得したキー>
Content-Type: application/json]。レスポンスは[Gemini response: 
{
    "candidates": [
        {
            "content": {
                "parts": [
                    {
                        "text": "桃から生まれた桃太郎が、犬・猿・キジを仲間にして鬼ヶ島へ行き、見事に鬼を退治しました。\n道中で出会った動物たちにきびだんごをあげて家来にするのが有名です。\n宝物を持って村へ帰り、おじいさんとおばあさんと幸せに暮らしました。",
                        "thoughtSignature": "EqMBCqABAVjVB3sh0Vxi5gdY4LnzMW8+/b7gqQbGqL0Cxh8FLE3uf1X5CoH9BiJ809M14mZ1huQhCEStJgojXU9/6169M+0V2y5wtE4Ox240wPOhmSnKMb3eh4Gpx3OQglcR/VH1+Fgmf4CMNx29rVRvvUwL4rNri0Ljt89ZbKSISomyLuw8fcn59bvr0zyzVgmNJqZu4xXegMFMYoxpLFn2LqaTSQ=="
                    }
                ],
                "role": "model"
            },
            "finishReason": "STOP",
            "index": 0
        }
    ],
    "usageMetadata": {
        "promptTokenCount": 9,
        "candidatesTokenCount": 75,
        "totalTokenCount": 84,
        "promptTokensDetails": [
            {
                "modality": "TEXT",
                "tokenCount": 9
            }
        ],
        "serviceTier": "standard"
    },
    "modelVersion": "gemini-3.5-flash-lite",
    "responseId": "RFUVa8OcCpGko_UP4b6HgAs"
}
]と返った。
- API キーの渡し方：LambdaがSecrets ManagerからAPIキーを取得し、x-goog-api-keyヘッダーでGeminiに送っている。キーそのものはリクエスト本文や画面向けレスポンスには含めていない。
- 観測した失敗と、その原因・修正の根拠：観測は失敗しなかった。
- 動作の結果（Lambda のログなど）：Cloudwatchを確認したところ正常に動作したことを確認した。
- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：

### 発展2 の記録

<!-- 発展2 まで進んだら書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます。plan は STEP 3 の手順 5 のコマンドの結果から貼ります）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：エラーが0件
- 2-1 Green の変更：Amazon Nova Lite から Nova Micro に変更し、version 1 を Blue として 10% のカナリアを設定した。
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：エイリアス化 `Plan: 3 to add, 3 to change, 2 to destroy.`。カナリア `Plan: 0 to add, 2 to change, 0 to destroy.`。全体切り替え・Terraform での切り戻しは、それぞれ `Plan: 0 to add, 1 to change, 0 to destroy.`。
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：30回のうちversion 1（Nova Lite）が26回、version 2（Nova Micro）が4回。両方ともエラー0件。コールドスタートを除くログの平均実行時間はversion 1が約704ms（25回）、version 2が約443ms（3回）。Green の観測数は4回で、3回未満なら追加で30回呼ぶという目安を上回った。
- 2-1 切り替えたか、切り戻したか、その理由：基準のエラー0件を満たしたため、live をversion 2に全体切り替えした。30回の追加呼び出しがすべてversion 2であることを確認。その後、演習の切り戻しとしてliveをversion 1に戻し、最終状態もversion 1にした。
- 2-1 切り戻しにかかった時間：Terraform apply の開始から完了まで約12秒。
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：AWS CLI でliveをversion 2に直接変更すると、plan は `Plan: 0 to add, 1 to change, 0 to destroy.`（version 2から1へ戻す差分）。Terraform の設定を正として再適用し、実物をversion 1にそろえた。`model_id` はNova Microのままだが、liveが指すversion 1はNova Liteの設定で動く。
- 2-2 使った AI と、指示（貼り付け）：Copilot SDK in VS Code。「2-2を行なってください。GreenはmaxTokensを16にする。判断基準はエラー0件、応答時間はBlueの2倍以内、回答が途中で切れずstopReasonがmax_tokensでないこと。Greenが3件未満なら追加で30回呼び出す。3段階の承認前に停止して報告し、承認されたplanだけをapplyする。」と依頼した。
- 2-2 ① デプロイの報告と、自分の判断：AWSプロファイルがTerraform管理対象と一致することを確認（IDは記録しない）。planは `Plan: 0 to add, 2 to change, 0 to destroy.`。Lambdaのコード・MODEL_IDをNova Liteに戻して新versionを発行し、liveに10%のrouting_configを設定。削除・置き換えなし。報告とplanを確認して承認し、apply後にversion 3ができた。
- 2-2 ② カナリアの状況の報告と、自分の判断：30回中version 1（Nova Lite）が24回、version 3（Nova Lite・maxTokens 16）が6回。エラーは両方0件。Warm平均応答時間はversion 1が約630ms（24件）、version 3が約475ms（5件、コールドスタート除外）。stopReasonはversion 1がend_turn 24件、version 3がmax_tokens 6件。Greenの回答が途中で切れ、基準に不合格のため、AIの提案どおり切り戻しを選んだ。
- 2-2 ③ 切り替えの報告と、自分の判断：planは `Plan: 0 to add, 1 to change, 0 to destroy.`。liveのversion 3への10% routing_configを外し、version 1へ全量を戻す内容。planを確認して承認し、apply後の10回の呼び出しがすべてversion 1であることを確認した。
- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：2-2では3つの承認ゲートでAIが停止し、承認されたplanだけをapplyした。判断基準の「回答が途中で切れない」をstopReasonと回答内容で検証できた。2-1では個別の承認ゲートを設けず進めた点が異なる。GreenのmaxTokens 16はversion 3として残り、liveはversion 1を指している。

### 2-2 の実施の流れ

1. Greenを`maxTokens=16`にし、エラー0件・応答時間がBlueの2倍以内・回答が途中で切れないことを判断基準にした。Greenが3件未満なら追加で30回呼び出すことも決めた。
2. AIがAWSの適用先を確認し、Green用のplanを作成した。planは`0 to add, 2 to change, 0 to destroy`で、Lambdaの更新とliveエイリアスへの10%カナリア設定のみだった。内容を確認して承認し、applyした結果、Greenはversion 3になった。
3. AIがliveを30回呼び出し、CloudWatch Logsからバージョン別のエラー・応答時間・stopReasonを集計した。Greenは6回で最低観測数を満たしたが、6回すべて`stopReason=max_tokens`で回答が途切れた。エラー数と応答時間は基準内だったが、回答の完全性が基準外だったため、AIは切り戻しを提案し、その提案を選んだ。
4. AIが切り戻しplanを提示した。planは`0 to add, 1 to change, 0 to destroy`で、version 3への重み付けを外してversion 1へ戻す内容だった。確認して承認した後にapplyし、liveへの追加10回の呼び出しがすべてversion 1であることを確かめた。
5. 最終状態は`stable_version = "1"`、`canary_weight = 0`。Terraform planは変更なし。Greenのversion 3は残っているが、liveはversion 1を指している。

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：済
- `terraform destroy` の最後の行：Destroy complete! Resources: 37 destroyed.
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：バケット simplechat-tfstate-<アカウント名>-us-east-1 を削除しました。
