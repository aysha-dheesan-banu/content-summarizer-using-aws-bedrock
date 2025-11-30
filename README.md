# Text Summarization with AWS Bedrock

A Python application that uses AWS Bedrock's Claude 3.7 Sonnet model to summarize text content.

## Features

- Text summarization using Claude 3.7 Sonnet model
- Configurable temperature and token limits
- Simple function-based interface

## Prerequisites

- Python 3.7+
- AWS account with Bedrock access
- AWS credentials configured

## Installation

1. Install required dependencies:
```bash
pip install boto3
```

2. Configure AWS credentials using one of these methods:
   - AWS CLI: `aws configure`
   - Environment variables: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`
   - IAM roles (for EC2/Lambda)

## Usage

```python
from index import summarize_text

# Summarize text
result = summarize_text("Your long text content here...")
print(result)
```

## Configuration

The function uses these default settings:
- Model: `us.anthropic.claude-3-7-sonnet-20250219-v1:0`
- Max tokens: 1000
- Temperature: 0.2

## AWS Permissions

Ensure your AWS credentials have the following permissions:
- `bedrock:InvokeModel`
- Access to the Claude 3.7 Sonnet model in your region

## Files

- `index.py` - Main summarization function