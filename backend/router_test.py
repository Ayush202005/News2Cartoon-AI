import requests

try:

    r = requests.get(

        "https://router.huggingface.co",

        timeout=20

    )

    print(

        r.status_code

    )

except Exception as e:

    print(

        e

    )