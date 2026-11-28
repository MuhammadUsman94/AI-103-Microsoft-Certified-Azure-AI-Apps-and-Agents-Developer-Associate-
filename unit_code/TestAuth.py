
from azure.identity import AzureCliCredential, get_bearer_token_provider
from openai import OpenAI, APIStatusError

credential = AzureCliCredential()

token_provider = get_bearer_token_provider(
    credential,
    "https://cognitiveservices.azure.com/.default"
)

client = OpenAI(
    base_url="https://courseunit12185.openai.azure.com/openai/v1/",
    api_key=token_provider
)

try:
    response = client.chat.completions.create(
        model="courseunit12185-llm-deploy",
        messages=[
            {"role": "user", "content": "Say hello"}
        ]
    )
    print("SUCCESS:", response.choices[0].message.content)

except APIStatusError as e:
    print("HTTP STATUS:", e.status_code)
    print("ERROR:", e.response.text)
