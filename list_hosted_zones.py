import boto3


def get_all_hosted_zones():
    client = boto3.client("route53")
    zones = []
    paginator = client.get_paginator("list_hosted_zones")

    for page in paginator.paginate():
        zones.extend(page["HostedZones"])

    return zones


def main():
    zones = get_all_hosted_zones()

    if not zones:
        print("No hosted zones found.")
        return

    print(f"Found {len(zones)} hosted zone(s):\n")
    for zone in zones:
        zone_id = zone["Id"].split("/")[-1]
        name = zone["Name"]
        private = zone["Config"]["PrivateZone"]
        record_count = zone["ResourceRecordSetCount"]
        print(f"  ID:           {zone_id}")
        print(f"  Name:         {name}")
        print(f"  Type:         {'Private' if private else 'Public'}")
        print(f"  Record count: {record_count}")
        if zone.get("Config", {}).get("Comment"):
            print(f"  Comment:      {zone['Config']['Comment']}")
        print()


if __name__ == "__main__":
    main()
