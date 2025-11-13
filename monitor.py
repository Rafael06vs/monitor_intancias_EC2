import boto3
ec2 = boto3.client("ec2")
resp = ec2.describe_instances()
for r in resp["Reservations"]:
    for i in r["Instances"]:
        print(i["InstanceId"], i["State"]["Name"])
