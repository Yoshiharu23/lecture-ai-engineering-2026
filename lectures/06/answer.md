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

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：基礎
- やったこと：`app/mcp_server.py` で `tools.get_lecture_summary` をMCPツールとして公開した。エージェント側の設定・コードは変更していない。
- 結果：`uv run python -m app.mcp_agent --list-tools` で `glossary_get_lecture_summary` が一覧に追加されたことを確認した。`uv run pytest -q tests/test_mcp_server.py` は6件すべて成功。
- 気づき・疑問：サーバーにツールを追加すると、エージェント側を変更しなくても、起動時にツール一覧を取得して利用できる。
