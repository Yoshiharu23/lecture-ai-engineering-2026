# 第9回 解答

<!-- 宿題の結果を書きます。演習で試した質問や変更も、そのまま含めてかまいません。 -->
--- trace ---
[question]    第9回の演習では何をしますか？準備は何が必要ですか？
[tool call]   keyword_search(query="第9回 演習 準備")
[tool return] 5件
              7960be15 第8回_講義資料       keyword 1.00  今日は「［5］改善」の土台を作る 前回の振り返り 思い出してみよう：AIエンジニ …
              8a97876c 第8回_演習資料       keyword 1.00  第8回 演習の流れ 準備から STEP 4 までを約 23 分で進め、最後に宿題 …
              b028ac84 第8回 講義資料_予習用 keyword 1.00  前回の振り返り 今日は「［5］改善」の土台を作る 思い出してみよう：AIエンジニ …
              54fc50b7 第8回 演習資料_予習用 keyword 1.00  第8回 演習の流れ 準備から STEP 4 までを約23分で進め、最後に宿題を案 …
              729921da 第7回 講義・演習資料 keyword 1.00  演習環境：受講生ごとの専用AWSアカウント 他の受講生の環境と分離されています。 …
[tool call]   keyword_search(query="第9回 演習")
[tool return] 5件
              7960be15 第8回_講義資料       keyword 1.00  今日は「［5］改善」の土台を作る 前回の振り返り 思い出してみよう：AIエンジニ …
              b028ac84 第8回 講義資料_予習用 keyword 1.00  前回の振り返り 今日は「［5］改善」の土台を作る 思い出してみよう：AIエンジニ …
              48d1e478 第二回　講義資料     keyword 1.00  今日の後半：基盤モデルに関わる「選ぶ」と「直す」を深掘り - 2／4 知っておく …
              12473347 第8回　宿題          keyword 1.00  宿題の提出 演習と同じ lectures/08/answer.md の「宿題」欄 …
              c2d93b45 第8回_講義資料       keyword 1.00  評価を CI に入れる道具と、AI の PR を止める仕組みはもうある 品質ゲー …
[answer basis] grounded  申告 2 / 採用 2 / 外した 0
[citations]   第8回_講義資料 / 第8回_演習資料
[answer]      579字  4.9秒  入力 13,036 / 出力 473 トークン
[versions]    model=gemini-3.5-flash-lite  prompt=e8bc154203bc
--- end trace ---
INFO:     127.0.0.1:50448 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50464 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50448 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50461 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50463 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50473 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50466 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50469 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50471 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50474 - "GET /v1/threads/13af3787-c478-42c5-baf1-530fbb2c64e7 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50476 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50482 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50479 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50481 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50481 - "POST /v1/chat HTTP/1.1" 200 OK
--- trace ---
[question]    第9回の演習は、どのような手順で進めますか？
[tool call]   keyword_search(query="第9回 演習 手順")
[tool return] 5件
              350df265 第8回_講義資料       keyword 1.00  今日の演習：変更を記録し、品質が落ちる変更をゲートで止め、元に戻す 使う道具と手 …
              2f0cc200 第8回_講義資料       keyword 1.00  今日の到達点：自分のエージェントはいまどのレベルか MLOps の成熟度（Goo …
              7960be15 第8回_講義資料       keyword 1.00  今日は「［5］改善」の土台を作る 前回の振り返り 思い出してみよう：AIエンジニ …
              85a6d202 第8回_演習資料       keyword 1.00  STEP 4：提出して、Codespaces を停止する 結果を answer. …
              6b62f2d5 第8回 講義資料_予習用 keyword 1.00  今日の演習：変更を記録し、品質が落ちる変更をゲートで止め、元に戻す 使う道具と手 …
[tool call]   keyword_search(query="第9回 演習")
[tool return] 5件
              7960be15 第8回_講義資料       keyword 1.00  今日は「［5］改善」の土台を作る 前回の振り返り 思い出してみよう：AIエンジニ …
              b028ac84 第8回 講義資料_予習用 keyword 1.00  前回の振り返り 今日は「［5］改善」の土台を作る 思い出してみよう：AIエンジニ …
              48d1e478 第二回　講義資料     keyword 1.00  今日の後半：基盤モデルに関わる「選ぶ」と「直す」を深掘り - 2／4 知っておく …
              12473347 第8回　宿題          keyword 1.00  宿題の提出 演習と同じ lectures/08/answer.md の「宿題」欄 …
              c2d93b45 第8回_講義資料       keyword 1.00  評価を CI に入れる道具と、AI の PR を止める仕組みはもうある 品質ゲー …
[answer basis] mixed  申告 1 / 採用 1 / 外した 0
[citations]   第8回_講義資料
[answer]      666字  4.3秒  入力 15,181 / 出力 461 トークン
[versions]    model=gemini-3.5-flash-lite  prompt=e8bc154203bc
--- end trace ---
INFO:     127.0.0.1:50481 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50508 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50503 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50510 - "GET /v1/threads/13af3787-c478-42c5-baf1-530fbb2c64e7 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50505 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50506 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50512 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50516 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50512 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50515 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50515 - "POST /v1/chat HTTP/1.1" 200 OK
--- trace ---
[question]    STEP 2では何を確認すればよいですか？
[tool call]   keyword_search(query="第9回 STEP 2")
[tool return] 5件
              6fdbf756 第8回　宿題          keyword 1.00  宿題の進め方（発展 2／2）：PR でゲートが止まることを確かめる わざと落ちる …
              8c3d2d04 第8回　宿題          keyword 1.00  宿題の進め方（基礎）：予備のモデルで同じゲートを回す モデルを替えるのは、環境変 …
              2f0cc200 第8回_講義資料       keyword 1.00  今日の到達点：自分のエージェントはいまどのレベルか MLOps の成熟度（Goo …
              7960be15 第8回_講義資料       keyword 1.00  今日は「［5］改善」の土台を作る 前回の振り返り 思い出してみよう：AIエンジニ …
              2d96245e 第8回_演習資料       keyword 1.00  宿題の進め方（発展 2/2）：PR でゲートが止まることを確かめる わざと落ちる …
[tool call]   keyword_search(query="第9回 演習 STEP")
[tool return] 5件
              7960be15 第8回_講義資料       keyword 1.00  今日は「［5］改善」の土台を作る 前回の振り返り 思い出してみよう：AIエンジニ …
              85a6d202 第8回_演習資料       keyword 1.00  STEP 4：提出して、Codespaces を停止する 結果を answer. …
              58503c8f 第8回_演習資料       keyword 1.00  STEP 1：トレースを読む トレースを開き、検索の span の出力を確かめま …
              2edadc41 第8回_演習資料       keyword 1.00  STEP 1：run の記録を読む MLflow の画面で、run の条件（Pa …
              8a97876c 第8回_演習資料       keyword 1.00  第8回 演習の流れ 準備から STEP 4 までを約 23 分で進め、最後に宿題 …
[answer basis] grounded  申告 1 / 採用 1 / 外した 0
[citations]   第8回_演習資料
[answer]      381字  4.4秒  入力 17,801 / 出力 315 トークン
[versions]    model=gemini-3.5-flash-lite  prompt=e8bc154203bc
--- end trace ---
INFO:     127.0.0.1:50515 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50520 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50526 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50522 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50525 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50535 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50528 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50532 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50533 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50536 - "GET /v1/threads/13af3787-c478-42c5-baf1-530fbb2c64e7 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50539 - "POST /v1/chat HTTP/1.1" 200 OK
--- trace ---
[question]    第８回のSTEP 3では何を変更して、何と何を比較しますか？
[tool call]   keyword_search(query="第8回 STEP 3")
[tool return] 5件
              85a6d202 第8回_演習資料       keyword 1.00  STEP 4：提出して、Codespaces を停止する 結果を answer. …
              65c8e549 第8回_演習資料       keyword 1.00  第8回で使うファイル 書き換えるのは app/agent.py だけです（STE …
              8a97876c 第8回_演習資料       keyword 1.00  第8回 演習の流れ 準備から STEP 4 までを約 23 分で進め、最後に宿題 …
              056d0a22 第8回 演習資料_予習用 keyword 1.00  STEP 4 ：提出して、Codespaces を停止する 結果を answer …
              ef535596 第8回 演習資料_予習用 keyword 1.00  第8回で使うファイル 書き換えるのは app/agent.py だけです（STE …
[answer basis] grounded  申告 3 / 採用 3 / 外した 0
[citations]   第8回_演習資料 / 第8回_演習資料 / 第8回_演習資料
[answer]      310字  3.2秒  入力 9,311 / 出力 322 トークン
[versions]    model=gemini-3.5-flash-lite  prompt=e8bc154203bc
--- end trace ---
INFO:     127.0.0.1:50539 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50545 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50551 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50550 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50547 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50553 - "GET /v1/threads/13af3787-c478-42c5-baf1-530fbb2c64e7 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50555 - "POST /v1/chat HTTP/1.1" 200 OK
--- trace ---
[question]    演習でopen-quriを起動するには、どのコマンドを実行しますか？
[tool call]   keyword_search(query="open-quri 起動 コマンド 演習")
[tool return] 5件
              10fb179d 第6回 宿題解説資料   keyword 1.00  発展の解説：考え方は同じで、場所とキーの名前が違う どのソフトウェアにも、コマン …
              53708ea3 第6回　宿題          keyword 1.00  宿題の進め方（実装・発展） 実装では自分でツールを追加します。 発展では、自分が …
              9e930a31 第6回 演習講義資料‗予習用 keyword 1.00  宿題の進め方（実装・発展） 実装では自分でツールを追加します。 発展では、自分が …
              ecd1794a 第6回 演習講義資料‗予習用 keyword 1.00  STEP 2：エージェントに質問して、ツールの呼び出しを見る 約 4 分｜ゴール …
              d9e76355 第6回 演習講義資料   keyword 1.00  宿題の進め方（実装・発展） 実装では自分でツールを追加します。 発展では、自分が …
[tool call]   keyword_search(query="open-quri")
[tool return] 2件
              fac5b7b0 AIE2026_最終課題_全体概要 keyword 1.00  PJT01 Quri の学習体験と RAG 応答の改善 - 3つのテーマから1つ …
              328fc2c6 AIE2026_最終課題_全体概要 keyword 1.00  プロジェクト（PJT）一覧 - いずれも松尾・岩澤研究室で実際に使う、または使う …
[tool call]   keyword_search(query="open-quri 起動 実行 uv run python")
[tool return] 5件
              144c686b 第6回 宿題解説資料   keyword 1.00  基礎の解説：サーバー側の 1 行でツールが増える サーバー側に 1 行を書き足す …
              5e74cb85 第6回　宿題          keyword 1.00  宿題の進め方（基礎）：ツールをもう 1 つ公開する 書き換えるのは、サーバー側の …
              7e5b877e 第6回 演習講義資料‗予習用 keyword 1.00  宿題の進め方（基礎）：ツールをもう 1 つ公開する 書き換えるのは、サーバー側の …
              70088113 第6回 演習講義資料‗予習用 keyword 1.00  STEP 4：外部で動くサーバーに接続する 約5分｜ゴール：AWSが動かしている …
              bcea6bda 第6回 演習講義資料‗予習用 keyword 1.00  STEP 3：公開されているサーバーを取得して使う 約 5 分｜ゴール：Web  …
[answer basis] 申告なし（record_answer_basis が呼ばれていない）
[citations]   なし
[answer]      455字  4.7秒  入力 19,869 / 出力 285 トークン
[versions]    model=gemini-3.5-flash-lite  prompt=e8bc154203bc
--- end trace ---
INFO:     127.0.0.1:50555 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50566 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50560 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50565 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50562 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50562 - "POST /v1/chat HTTP/1.1" 200 OK
--- trace ---
[question]    演習用のブランチを作り直すには、どのコマンドを実行しますか？
[tool call]   keyword_search(query="ブランチ")
[tool return] 5件
              12473347 第8回　宿題          keyword 1.00  宿題の提出 演習と同じ lectures/08/answer.md の「宿題」欄 …
              6fdbf756 第8回　宿題          keyword 1.00  宿題の進め方（発展 2／2）：PR でゲートが止まることを確かめる わざと落ちる …
              493fc9f5 第8回　宿題          keyword 1.00  宿題の進め方（発展 1/2）：GitHub Actions を準備する PR を …
              28e7982a 第8回_講義資料       keyword 1.00  第8回のまとめ：4つの芯と、明日やること 仕組みにすると、変更しても品質を保てる …
              f4acd3f7 第8回_講義資料       keyword 1.00  3/4 変更を、どう自動で止めるか？ Coding Agent とゲート：通させ …
[tool call]   keyword_search(query="git switch")
[tool return] 5件
              6fdbf756 第8回　宿題          keyword 1.00  宿題の進め方（発展 2／2）：PR でゲートが止まることを確かめる わざと落ちる …
              2d96245e 第8回_演習資料       keyword 1.00  宿題の進め方（発展 2/2）：PR でゲートが止まることを確かめる わざと落ちる …
              f1bc9e20 第8回_演習資料       keyword 1.00  うまくいかないとき 解決しないときは、チャットで、症状と表示されたメッセージを知 …
              c51d5265 第8回_演習資料       keyword 1.00  準備：lec08 ブランチを作る 第8回の更新を fork に取り込み、作業用の …
              44dc7d71 第8回 演習資料_予習用 keyword 1.00  うまくいかないとき 解決しないときは、チャットで、症状と表示されたメッセージを知 …
[answer basis] grounded  申告 1 / 採用 1 / 外した 0
[citations]   第8回_演習資料
[answer]      496字  5.2秒  入力 18,902 / 出力 317 トークン
[versions]    model=gemini-3.5-flash-lite  prompt=e8bc154203bc
--- end trace ---
INFO:     127.0.0.1:50562 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50577 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50570 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50575 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50573 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50578 - "GET /v1/threads/13af3787-c478-42c5-baf1-530fbb2c64e7 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50581 - "POST /v1/chat HTTP/1.1" 200 OK
--- trace ---
[question]    app/agent.pyの役割を教えて
[tool call]   keyword_search(query="app agent.py")
[tool return] 5件
              6fdbf756 第8回　宿題          keyword 1.00  宿題の進め方（発展 2／2）：PR でゲートが止まることを確かめる わざと落ちる …
              bf2648a1 第8回_講義資料       keyword 1.00  何を版で管理するか：答えを決めるもの全部 Git に置けるものは Git に置く …
              1b0a4825 第8回_講義資料       keyword 1.00  変更の対象：重みから、答えを決めるもの全部へ MLOps では重みが主役だった。 …
              2d96245e 第8回_演習資料       keyword 1.00  宿題の進め方（発展 2/2）：PR でゲートが止まることを確かめる わざと落ちる …
              66637f63 第8回_演習資料       keyword 1.00  STEP 3：元に戻して、ゲートを通す 変更を取り消すと、ゲートの結果がベースラ …
[answer basis] grounded  申告 2 / 採用 2 / 外した 0
[citations]   第8回_講義資料 / 第8回_講義資料
[answer]      370字  3.1秒  入力 11,474 / 出力 319 トークン
[versions]    model=gemini-3.5-flash-lite  prompt=e8bc154203bc
--- end trace ---
INFO:     127.0.0.1:50581 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50592 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50585 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50589 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50588 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50593 - "GET /v1/threads/13af3787-c478-42c5-baf1-530fbb2c64e7 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50593 - "POST /v1/chat HTTP/1.1" 200 OK
--- trace ---
[question]    品質ゲートと評価セットには、どのような関係がありますか？
[tool call]   keyword_search(query="品質ゲート 評価セット")
[tool return] 5件
              c2d93b45 第8回_講義資料       keyword 1.00  評価を CI に入れる道具と、AI の PR を止める仕組みはもうある 品質ゲー …
              6cc45b0e 第8回_講義資料       keyword 1.00  監視で見つけた失敗を評価セットに足し、ループを閉じる - 本番で見つけた失敗を評 …
              aeece0e4 第8回_講義資料       keyword 1.00  今日の地図：測る → 止める → 見張る → 戻す - 1／4 何が変わり、何が …
              cf85b035 第8回_講義資料       keyword 1.00  今日の用語：先に10個だけ押さえる - くわしくは各塊で。 ここでは一言の意味だ …
              bb9f9d49 第8回_講義資料       keyword 1.00  前回までの振り返り 第3・4・7回で決めたことを、今日は仕組みにする 前の回で決 …
[tool call]   vector_search(query="品質ゲート 評価セット 違い 関係")
[tool return] 5件
              041383e5 第8回 文字起こし資料 vector 0.85  あとはもう1つ通るケースで言うと、例えば返答の口調を変えるみたいなことをプロンプ …
              041383e5 第8回 文字起こし資料 vector 0.82  あとはもう1つ通るケースで言うと、例えば返答の口調を変えるみたいなことをプロンプ …
              1a831209 第8回_講義資料       vector 0.80  ゲートの限界：評価セットにないものは守れない ゲートが守れるのは、評価セットが表 …
              7771a08d 第8回 講義資料_予習用 vector 0.79  ゲートの限界：評価セットにないものは守れない ゲートが守れるのは、評価セットが表 …
              041383e5 第8回 文字起こし資料 vector 0.78  あとはもう1つ通るケースで言うと、例えば返答の口調を変えるみたいなことをプロンプ …
[answer basis] grounded  申告 1 / 採用 1 / 外した 0
[citations]   第8回_講義資料
[answer]      385字  4.7秒  入力 20,610 / 出力 316 トークン
[versions]    model=gemini-3.5-flash-lite  prompt=e8bc154203bc
--- end trace ---
INFO:     127.0.0.1:50593 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50598 - "POST /v1/chat HTTP/1.1" 200 OK
--- trace ---
[question]    awsコンソールとは何ですか？
[tool call]   keyword_search(query="awsコンソール")
[tool return] 0件
[tool call]   vector_search(query="awsコンソール")
[tool return] 5件
              c36b859c AIエンジニアリング実践講座_AWSアクセスポータルへの初回ログイン手順 vector 0.72  AWS アクセスポータルへの初回ログイン 新たにパスワードの登録を行う **Fi …
              9f5cd30e AIエンジニアリング実践講座_AWSアクセスポータルへの初回ログイン手順 vector 0.72  AWS アクセスポータルへの初回ログイン - 下記のURLにアクセスし、講座登録 …
              6cd1a116 AIエンジニアリング実践講座_AWSアクセスポータルへの初回ログイン手順 vector 0.72  AWS アクセスポータルへの初回ログイン 下記のように表示されることを確認してく …
              9f5cd30e AIエンジニアリング実践講座_AWSアクセスポータルへの初回ログイン手順 vector 0.71  AWS アクセスポータルへの初回ログイン - 下記のURLにアクセスし、講座登録 …
              6cd1a116 AIエンジニアリング実践講座_AWSアクセスポータルへの初回ログイン手順 vector 0.71  AWS アクセスポータルへの初回ログイン 下記のように表示されることを確認してく …
[answer basis] grounded  申告 3 / 採用 3 / 外した 0
[citations]   AIエンジニアリング実践講座_AWSアクセスポータルへの初回ログイン手順 / AIエンジニアリング実践講座_AWSアクセスポータルへの初回ログイン手順 / AIエンジニアリング実践講座_AWSアクセスポータルへの初回ログイン手順
[answer]      392字  5.0秒  入力 15,736 / 出力 341 トークン
[versions]    model=gemini-3.5-flash-lite  prompt=e8bc154203bc
--- end trace ---
INFO:     127.0.0.1:50598 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50609 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50602 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50604 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50607 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50610 - "GET /v1/threads/13af3787-c478-42c5-baf1-530fbb2c64e7 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50610 - "POST /v1/chat HTTP/1.1" 200 OK
--- trace ---
[question]    宿題の提出物には、何を書けばよいですか？
[tool call]   keyword_search(query="宿題 提出物")
[tool return] 5件
              9c042cda 第5回　宿題          keyword 1.00  宿題：どれか1つで完了 基礎・実装・発展から1つ選びます。 どれか1つに取り組め …
              769300c7 第一回 音声書き起こし keyword 1.00  ちょっと第一回ってこともあって、あの、色々と準備中のところもあって恐縮なんですけ …
              6e35be97 受講の手引き Student Guide keyword 1.00  ### 【重要】提出物（出欠アンケート・宿題）締切[Important] Dea …
              6db0b003 受講の手引き Student Guide keyword 1.00  ご了承ください。 - 受付期間は、全回2027年2月1日(月)17:00です。  …
              12473347 第8回　宿題          keyword 1.00  宿題の提出 演習と同じ lectures/08/answer.md の「宿題」欄 …
[answer basis] grounded  申告 2 / 採用 2 / 外した 0
[citations]   第5回　宿題 / 第8回　宿題
[answer]      360字  3.4秒  入力 12,267 / 出力 315 トークン
[versions]    model=gemini-3.5-flash-lite  prompt=e8bc154203bc
--- end trace ---
INFO:     127.0.0.1:50610 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50610 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50621 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50619 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50618 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50633 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50626 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50629 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50631 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50634 - "GET /v1/threads/13af3787-c478-42c5-baf1-530fbb2c64e7 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50650 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50644 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50648 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50646 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50651 - "GET /v1/threads/13af3787-c478-42c5-baf1-530fbb2c64e7 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50659 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50653 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50656 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50658 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50667 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50661 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50666 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50664 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50669 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50676 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50672 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50673 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50677 - "GET /v1/threads/13af3787-c478-42c5-baf1-530fbb2c64e7 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50685 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50679 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50682 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50684 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50696 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50690 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50693 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50695 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50704 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50699 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50700 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50703 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50713 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50707 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50709 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50710 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50714 - "GET /v1/threads/13af3787-c478-42c5-baf1-530fbb2c64e7 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50716 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50722 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50719 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50721 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50724 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50730 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50727 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50729 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50742 - "GET /v1/users/me/instructor-questions HTTP/1.1" 404 Not Found
INFO:     127.0.0.1:50736 - "GET /v1/users/me/settings HTTP/1.1" 200 OK
INFO:     127.0.0.1:50738 - "GET /v1/users/me/courses HTTP/1.1" 200 OK
INFO:     127.0.0.1:50744 - "GET /v1/threads/13af3787-c478-42c5-baf1-530fbb2c64e7 HTTP/1.1" 200 OK
INFO:     127.0.0.1:50741 - "GET /v1/threads?limit=50 HTTP/1.1" 200 OK



## 使った環境

- 使った環境：open-quri（手元のパソコン） / Quri（quri.omnicamp.us）
- 使ったモデル（open-quri のとき。トレースの `[versions]` の `model=`）：

## 質問と判定

<!-- 必要なだけ行を足します。 -->

| # | 質問 | 判定（○・△・×） | 一言メモ |
|---|---|---|---|
| 1 |第7回の宿題は、どれか1つに取り組めば完了になりますか？ |○ | 複数の資料から根拠を抽出できた。|
| 2 |演習用ブランチの作り方を教えて |○ | 具体的な回を用いて説明できた。|
| 3 | TreeとGraphは、どのように使い分ければよいですか？|○ | 根拠を持って解答はできた。|

- 原因がありそうなところ（一言）：根拠で外されたIDが1つ存在した。写し間違いだと推測する。また[citations]から外されたのは第6回に関係するIDではないかと推測した。
- 失敗の分類と件数：失敗はなかった。質問３のみ外されたIDが存在する理由は何だろうと思った。質問３とそれ以外の質問の違いは「具体的な用語の説明」という点なのでそこに原因が潜んでいるかもしれないと思った。

## 変更と前後の比較

<!-- 実装・発展で書きます。基礎でも、演習の STEP 3 を行ったときは書いてかまいません。 -->
演習のstep3では一般的な説明は入った。一般的な説明が入ることで抽象を押さえることができ理解がしやすくなったと思った。

- 変えた 1 か所：
- 比べた質問：
- 変更前の回答（要点）とトレースの `prompt=`：
- 変更後の回答（要点）とトレースの `prompt=`：
- 違い（変わらなかった場合も、そのまま書く）：

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

| # | 質問 | 判定（○・△・×） | 一言メモ |
|---|---|---|---|
| 1 |第9回の演習では何をしますか？準備は何が必要ですか？ |× | 正確に回答できていない|
| 2 | 第9回の演習は、どのような手順で進めますか| ×| 正確に回答できていない|
| 3 |STEP 2では何を確認すればよいですか？ |○ | 資料に根拠がないと正確に回答できている|
| 4 |第８回のSTEP 3では何を変更して、何と何を比較しますか？|○ |根拠が明確 |
| 5 |演習でopen-quriを起動するには、どのコマンドを実行しますか？|× | 誤った情報を提供している|
| 6 | 演習用のブランチを作り直すには、どのコマンドを実行しますか？|○ |正確に回答している |
| 7 |app/agent.pyの役割を教えて |○ | 正確に回答している|
| 8 |品質ゲートと評価セットには、どのような関係がありますか？ |○ |根拠があり、分かりやすい |
| 9 | awsコンソールとは何ですか？|○ | 根拠があり正確に回答できている|
| 10 |宿題の提出物には、何を書けばよいですか？ |○ |根拠があり正確に回答できている |
| 11 || | |
| 12 | | | |
| 13 | | | |
| 14 || | |

- 取り組んだレベル：基礎 / 実装 / 発展
- 仮説（実装・発展）：
- 結果（発展は、秒数かトークン数の前後も）：
基礎の結果：○;7件　×;3件。×の3件はいずれもdetaにない第9回に関しての質問。根拠がなく分からないものに対して「分からない」ではなく、誤りである尤もらしい回答をした。ハルシーネーションの典型例であった。
- 気づき・疑問：
基礎の気づき・疑問：また質問1、質問2ともツールを2回呼び出し根拠を見つけているが、その見つけた根拠自体が間違っているので間違った出力になった。質問5に関してはツールを3回呼び出し、[answer basis] は「申告なし」となった。つまり根拠を見つけていないのにまるで正解のように回答してしまった。
