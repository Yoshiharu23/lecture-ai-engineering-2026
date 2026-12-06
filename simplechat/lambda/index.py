# lambda/index.py
import json
import os
import boto3
import urllib.error
import urllib.parse
import urllib.request

# モデルID
MODEL_ID = os.environ.get("MODEL_ID", "gemini-3.5-flash-lite")
GEMINI_API_KEY_SECRET_ARN = os.environ.get("GEMINI_API_KEY_SECRET_ARN", "")

secretsmanager_client = None
gemini_api_key = None


def get_gemini_api_key():
    global secretsmanager_client, gemini_api_key
    if gemini_api_key:
        return gemini_api_key
    if not GEMINI_API_KEY_SECRET_ARN:
        raise RuntimeError("GEMINI_API_KEY_SECRET_ARN is not configured")
    if secretsmanager_client is None:
        secretsmanager_client = boto3.client("secretsmanager")
    gemini_api_key = secretsmanager_client.get_secret_value(
        SecretId=GEMINI_API_KEY_SECRET_ARN
    ).get("SecretString")
    if not gemini_api_key or not gemini_api_key.strip():
        raise RuntimeError("Gemini API key secret is empty")
    gemini_api_key = gemini_api_key.strip()
    return gemini_api_key

# 1 回のリクエストで受け付ける量の上限（Bedrock の料金が増えすぎないようにする）
MAX_MESSAGE_CHARS = 4000     # 1 つのメッセージの文字数
MAX_HISTORY_MESSAGES = 20    # モデルに送る会話の履歴の数（古いものから捨てる）

# 画面に返す HTTP ヘッダー（CORS）
RESPONSE_HEADERS = {
    "Content-Type": "application/json",
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Headers": "Content-Type,X-Amz-Date,Authorization,X-Api-Key,X-Amz-Security-Token",
    "Access-Control-Allow-Methods": "OPTIONS,POST"
}


# リクエストの内容に誤りがあるときに使う例外（400 を返す）
class BadRequest(Exception):
    pass


def make_response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": RESPONSE_HEADERS,
        "body": json.dumps(body)
    }


# リクエストボディを確かめ、メッセージと会話履歴を取り出す
def parse_request(event):
    try:
        body = json.loads(event.get('body') or '')
    except json.JSONDecodeError:
        raise BadRequest("request body must be JSON")
    if not isinstance(body, dict):
        raise BadRequest("request body must be a JSON object")

    message = body.get('message')
    if not isinstance(message, str) or not message.strip():
        raise BadRequest("message must be a non-empty string")
    if len(message) > MAX_MESSAGE_CHARS:
        raise BadRequest(f"message must be at most {MAX_MESSAGE_CHARS} characters")

    conversation_history = body.get('conversationHistory', [])
    if not isinstance(conversation_history, list):
        raise BadRequest("conversationHistory must be a list")
    for msg in conversation_history:
        if (not isinstance(msg, dict)
                or msg.get("role") not in ("user", "assistant")
                or not isinstance(msg.get("content"), str)
                or len(msg["content"]) > MAX_MESSAGE_CHARS):
            raise BadRequest("conversationHistory has an invalid message")

    # 新しいほうから MAX_HISTORY_MESSAGES 件だけ使う。
    # 会話はユーザーの発言から始める必要があるので、先頭の assistant は捨てる
    history = conversation_history[-MAX_HISTORY_MESSAGES:]
    while history and history[0]["role"] != "user":
        history = history[1:]

    return message, history


def lambda_handler(event, context):
    try:
        # event には、ログインのトークン（Authorization ヘッダー）やメールアドレスが
        # 含まれるため、ログにはそのまま書かない

        # リクエストボディの解析
        message, conversation_history = parse_request(event)

        print("Processing message:", message)
        print("Using model:", MODEL_ID)

        # 会話履歴を使用
        messages = conversation_history.copy()

        # ユーザーメッセージを追加
        messages.append({
            "role": "user",
            "content": message
        })

        # Gemini API 用に会話履歴を contents/parts の形へ変換する
        gemini_contents = []
        for msg in messages:
            if msg["role"] == "user":
                role = "user"
            elif msg["role"] == "assistant":
                role = "model"
            else:
                continue
            if gemini_contents and gemini_contents[-1]["role"] == role:
                gemini_contents[-1]["parts"].append({"text": msg["content"]})
            else:
                gemini_contents.append({
                    "role": role,
                    "parts": [{"text": msg["content"]}]
                })

        request_payload = {
            "contents": gemini_contents,
            "generationConfig": {
                "maxOutputTokens": 512,
                "temperature": 0.7,
                "topP": 0.9
            }
        }

        # ensure_ascii=False：日本語を \uXXXX ではなく、読める文字のままログに書く
        print("Calling Gemini generateContent API with payload:",
              json.dumps(request_payload, ensure_ascii=False))

        model_name = urllib.parse.quote(MODEL_ID, safe="")
        url = (
            "https://generativelanguage.googleapis.com/v1beta/models/"
            f"{model_name}:generateContent"
        )
        http_request = urllib.request.Request(
            url,
            data=json.dumps(request_payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "x-goog-api-key": get_gemini_api_key()
            },
            method="POST"
        )
        try:
            with urllib.request.urlopen(http_request, timeout=25) as response:
                response_body = json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as error:
            error_body = error.read().decode("utf-8", errors="replace")
            print("Gemini API HTTP error:", error.code, error_body)
            raise RuntimeError("Gemini API request failed") from error
        except urllib.error.URLError as error:
            print("Gemini API connection error:", str(error.reason))
            raise RuntimeError("Gemini API connection failed") from error

        print("Gemini response:", json.dumps(response_body, ensure_ascii=False))

        candidates = response_body.get("candidates") or []
        if not candidates:
            raise RuntimeError("No response content from the model")
        parts = candidates[0].get("content", {}).get("parts") or []
        text_parts = [part.get("text", "") for part in parts if isinstance(part, dict)]
        assistant_response = "".join(text_parts).strip()
        if not assistant_response:
            raise RuntimeError("No response content from the model")

        # アシスタントの応答を会話履歴に追加
        messages.append({
            "role": "assistant",
            "content": assistant_response
        })

        # 成功レスポンスの返却
        return make_response(200, {
            "success": True,
            "response": assistant_response,
            "conversationHistory": messages
        })

    except BadRequest as error:
        print("Bad request:", str(error))
        return make_response(400, {
            "success": False,
            "error": str(error)
        })

    except Exception as error:
        # 詳しい内容はログにだけ書く（ロールの ARN などを画面に返さない）
        print("Error:", str(error))
        return make_response(500, {
            "success": False,
            "error": "Internal server error"
        })
