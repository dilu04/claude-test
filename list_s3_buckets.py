import boto3


def get_all_buckets():
    client = boto3.client("s3")
    response = client.list_buckets()
    return response.get("Buckets", [])


def main():
    buckets = get_all_buckets()

    if not buckets:
        print("No S3 buckets found.")
        return

    print(f"Found {len(buckets)} bucket(s):\n")
    for bucket in buckets:
        name = bucket["Name"]
        created = bucket["CreationDate"]
        print(f"  Name:          {name}")
        print(f"  Creation date: {created}")
        print()


if __name__ == "__main__":
    main()
