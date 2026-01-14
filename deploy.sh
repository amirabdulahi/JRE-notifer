#!/bin/bash
set -e

FUNCTION="jre-notifer"
REGION="eu-north-1"

echo "Zipping lambda..."
cd lambda
zip -r ../lambda.zip .
cd ..

echo "Deploying to aws..."

aws lambda update-function-code \
    --function-name "$FUNCTION" \
    --zip-file fileb://lambda.zip \
    --region $REGION \
    --query '{FunctionName:FunctionName,LastModified:LastModified}'

echo "Deployment complete!"