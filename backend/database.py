import boto3
from botocore.exceptions import ClientError

table = boto3.resource("dynamodb").Table("RaatRahatCases")


def list_cases():
    return table.scan()["Items"]


def add_case(item):
    table.put_item(Item=item)


def change_status(case_id, old, new):
    """Returns False if the case is no longer in the old status."""
    try:
        table.update_item(
            Key={"id": case_id},
            UpdateExpression="SET #s = :new",
            ConditionExpression="#s = :old",
            ExpressionAttributeNames={"#s": "status"},
            ExpressionAttributeValues={":new": new, ":old": old},
        )
        return True
    except ClientError as e:
        if e.response["Error"]["Code"] == "ConditionalCheckFailedException":
            return False
        raise
