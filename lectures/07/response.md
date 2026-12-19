# 演習：実装
・curlからのGemini APIの返答
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": "桃から生まれた桃太郎が、犬・猿・キジを仲間にして鬼ヶ島へ行き、見事に鬼を退治しました。\n道中で出会った動物たちにきびだんごをあげて家来にするエピソードが有名です。\n最後は宝物を持って村へ帰り、おじいさんとおばあさんと幸せに暮らしました。",
            "thoughtSignature": "EqQBCqEBAVjVB3sUM01/5qNbf7uselLlMt209nkMZlUNg41zBTlDHvBE12+PYmpoyxRgHzYAy0Xa781Zt4csOiJ2QJFMBhJpZsZDqGrhCBni5cgiF28PHw2fWFZCUbZzkfbnP0K85gb/QxUk21Yhd7Xka3yIc2ory2X3ia3Yr73KJ3MfZtN0rvwOjNBpPsFm18HcbDceHXvomsE+pjsTktOd7+0zUxE="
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
    "candidatesTokenCount": 79,
    "totalTokenCount": 88,
    "promptTokensDetails": [
      {
        "modality": "TEXT",
        "tokenCount": 9
      }
    ],
    "serviceTier": "standard"
  },
  "modelVersion": "gemini-3.5-flash-lite",
  "responseId": "_EgVa6riIuX8v_gP3Y-NkA0"
}

## index.pyを変更後のplanの内容
Plan: 1 to add, 1 to change, 1 to destroy.

Changes to Outputs:
  ~ model_id                   = "us.amazon.nova-lite-v1:0" -> "gemini-3.5-flash-lite"

Terraform used the selected providers to generate the following execution plan. Resource actions are
indicated with the following symbols:
  + create
  ~ update in-place
  - destroy

Terraform will perform the following actions:

  # aws_iam_role_policy.chat_lambda_bedrock will be destroyed
  # (because aws_iam_role_policy.chat_lambda_bedrock is not in configuration)
  - resource "aws_iam_role_policy" "chat_lambda_bedrock" {
      - id          = "simplechat-chat-lambda-role:bedrock-invoke" -> null
      - name        = "bedrock-invoke" -> null
      - policy      = jsonencode(
            {
              - Statement = [
                  - {
                      - Action   = [
                          - "bedrock:InvokeModelWithResponseStream",
                          - "bedrock:InvokeModel",
                        ]
                      - Effect   = "Allow"
                      - Resource = "*"
                    },
                  - {
                      - Action   = "sts:AssumeRole"
                      - Effect   = "Allow"
                      - Resource = "arn:aws:iam::801829805030:role/simplechat-shared-bedrock"
                    },
                ]
              - Version   = "2012-10-17"
            }
        ) -> null
      - role        = "simplechat-chat-lambda-role" -> null
        # (1 unchanged attribute hidden)
    }

  # aws_iam_role_policy.chat_lambda_external_api will be created
  + resource "aws_iam_role_policy" "chat_lambda_external_api" {
      + id          = (known after apply)
      + name        = "gemini-api-key"
      + name_prefix = (known after apply)
      + policy      = jsonencode(
            {
              + Statement = [
                  + {
                      + Action   = "secretsmanager:GetSecretValue"
                      + Effect   = "Allow"
                      + Resource = "arn:aws:secretsmanager:us-east-1:629956889682:secret:simplechat/gemini-api-key-fkdub4"
                    },
                ]
              + Version   = "2012-10-17"
            }
        )
      + role        = "simplechat-chat-lambda-role"
    }

  # aws_lambda_function.chat will be updated in-place
  ~ resource "aws_lambda_function" "chat" {
        id                             = "simplechat-chat"
      ~ last_modified                  = "2026-12-06T10:04:14.000+0000" -> (known after apply)
      ~ source_code_hash               = "97za2F2JQ5p2DkQFhVZZKgsRebHPG5rElraaqnXIPoM=" -> "7t0+FUbEhn2F1m6TjXHfVc8Cvc6KSXqmMz+w003NZTM="
        tags                           = {}
        # (30 unchanged attributes hidden)

      ~ environment {
          ~ variables = {
              + "GEMINI_API_KEY_SECRET_ARN" = "arn:aws:secretsmanager:us-east-1:629956889682:secret:simplechat/gemini-api-key-fkdub4"
              ~ "MODEL_ID"                  = "us.amazon.nova-lite-v1:0" -> "gemini-3.5-flash-lite"
              - "SHARED_BEDROCK_ROLE_ARN"   = "arn:aws:iam::801829805030:role/simplechat-shared-bedrock" -> null
            }
        }

        # (3 unchanged blocks hidden)
    }

Plan: 1 to add, 1 to change, 1 to destroy.

Changes to Outputs:
  ~ model_id                   = "us.amazon.nova-lite-v1:0" -> "gemini-3.5-flash-lite"

# 演習: chatbot(Gemini API)
桃から生まれた桃太郎が、犬・猿・キジを仲間にして鬼ヶ島へ行き、見事に鬼を退治しました。

道中で出会った動物たちにきびだんごをあげて家来にするのが有名です。

宝物を持って村へ帰り、おじいさんとおばあさんと幸せに暮らしました。