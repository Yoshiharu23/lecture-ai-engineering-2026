# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：glossary_search_glossary
- STEP 2 の [tool call]：
  - [tool call]   search_materials({'query': '3レベル'})
  - [tool call]   search_materials({'query': 'レベル'})
  - [tool call]   search_materials({'query': 'AIエンジニアリングの3層'})
- STEP 3 の [tool call]：[tool call]   fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：
  - [tool call]   aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要', 'topics': ['general']})
  - [tool call]   aws_aws___search_documentation({'search_phrase': '"Using versioning" Amazon S3 S3 バージョニング', 'topics': ['general']})
- 気づき・疑問：
  - STEP 2：回答ではAIエンジニアリングの3層（アプリケーション開発・モデル開発・インフラストラクチャ）と、アプリケーション層から始めて必要に応じて下の層へ進む考え方が説明された。
  - STEP 3：fetchサーバーからMCP公式ページを取得できた。MCPはAIアプリケーションと外部のデータソースやツールを接続する標準規格。
  - STEP 4：AWS Knowledge MCPサーバーの検索結果を使い、S3バージョニングはオブジェクトの変更履歴を保持し、誤上書き・削除からの復元に役立つと説明された。
  - fetchはコマンドで起動し、AWSサーバーはURLで接続する点が異なる。

## 宿題

<!-- 実装と発展に取り組んだ。 -->

- 取り組んだレベル：実装 / 発展
- 実装でやったこと：`app/tools.py` に `make_quiz(lecture: int) -> str` を追加し、指定回の用語から確認問題と解答を返すようにした。範囲外の回では例外を返すのではなく、指定可能な回の一覧を含む説明文を `return` で返す。`app/mcp_server.py` で `make_quiz` を `@server.tool()` 相当の公開方法でMCPツールとして登録した。
- 実装の結果：`uv run python -m app.mcp_agent --list-tools` で `glossary_make_quiz` が一覧に追加されたことを確認した。TestModelを使ったMCP往復テストでは範囲外メッセージがツールの戻り値として届き、利用可能な回を案内できることを確認した。`uv run pytest -q tests/test_tools.py tests/test_mcp_server.py` はすべて成功した。
- 発展で調べたこと：VS Code を対象に、公式ドキュメントでMCPサーバーの設定場所と登録方法を調査した。調査日は2026年11月28日。
- 発展で参照したURL：
  - https://code.visualstudio.com/docs/agent-customization/mcp-servers
  - https://code.visualstudio.com/docs/copilot/customization/mcp-servers
  - https://code.visualstudio.com/docs/agent-customization/mcp-servers.md
- 発展で比べたこと：
  - 設定場所：VS CodeではGlobalまたはワークスペースの`.vscode/mcp.json`（ワークスペースルートの`.mcp.json`が案内される場合もある）に設定できる。演習の`app/mcp_servers.json`は、リポジトリ内に固定された単一ファイルで、エージェントがそのファイルを読む方式だった。
  - コマンドで起動する場合：VS Codeでは`command`と`args`相当のstdio設定を使う。演習の`"command": "uv"`と`"args"`、サーバー名を前置詞として付ける方式に相当する。
  - URLで接続する場合：VS CodeではHTTPを選びエンドポイントを登録する。演習の`"url": "https://knowledge-mcp.global.api.aws"`と目的は同じだが、設定キーやUIからの登録手順が異なる。
  - 有効範囲：VS CodeのGlobal設定はホスト上のワークスペースや対応するCopilot利用環境で共有できる一方、ワークスペース設定はそのワークスペースでのみ共有できる。演習の設定はプログラムが参照するリポジトリ内ファイルであり、プロジェクト単位で有効になる。
- 気づき・疑問：MCPの標準的な接続形が同じでも、設定形式と有効範囲はクライアントごとに異なる。範囲外の引数を例外ではなく説明的な文字列で返すと、ツールの失敗をモデルが通常の会話として次の応答に使いやすくなる。
