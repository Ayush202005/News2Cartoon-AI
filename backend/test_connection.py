import requests

try:

    r = requests.get(
        "https://api-inference.huggingface.co",
        timeout=20
    )

    print(
        "STATUS:",
        r.status_code
    )

except Exception as e:

    print(
        "ERROR:",
        e
    )