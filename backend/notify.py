import os

import boto3

TOPIC_ARN = os.environ.get("TOPIC_ARN")
sns = boto3.client("sns")


def alert_volunteers(case):
    if not TOPIC_ARN:
        return
    sns.publish(
        TopicArn=TOPIC_ARN,
        Subject="Raat Rahat: help needed",
        Message=f"{case['people']} person(s) need {case['need']} at {case['location']}",
    )
