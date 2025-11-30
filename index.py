import boto3 # type: ignore

def summarize_text(input_text):

    # Create user prompt for summarization
    message = {
        "role": "user",
        "content": [
            {
                "text": f"Summarize the following content clearly and concisely:\n\n{input_text}"
            }
        ]
    }

    session = boto3.Session()
    bedrock = session.client(service_name='bedrock-runtime')

    response = bedrock.converse(
        modelId="us.anthropic.claude-3-7-sonnet-20250219-v1:0",
        messages=[message],
        inferenceConfig={
            "maxTokens": 1000,
            "temperature": 0.2
        }
    )

    # Extract model output
    return response["output"]["message"]["content"][0]["text"]
