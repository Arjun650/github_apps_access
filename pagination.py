import requests


def paginate(url, headers):
    results = []
    page = 1

    while True:
        paginated_url = f"{url}?per_page=100&page={page}"
        response = requests.get(paginated_url, headers=headers)
        response.raise_for_status()

        data = response.json()

        if not data:
            break

        results.extend(data)
        page += 1

    return results
