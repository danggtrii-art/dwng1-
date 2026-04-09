import json
from urllib.request import Request, urlopen


def main() -> None:
    url = "https://api.chucknorris.io/jokes/random"
    request = Request(url, headers={"User-Agent": "python-urllib/3"})

    with urlopen(request, timeout=10) as response:
        data = json.load(response)

    joke = data.get("value", "")
    print(joke)


if __name__ == "__main__":
    main()
