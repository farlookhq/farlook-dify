from urllib.parse import urlsplit

import httpx


def request(credentials, path, body=None):
    key = credentials.get("api_key", "").strip()
    if not key:
        raise ValueError("A Farlook API key is required.")
    try:
        response = httpx.request(
            "GET" if body is None else "POST",
            f"https://farlook.dev/v1/{path}",
            headers={"Authorization": f"Bearer {key}"},
            json=body,
            timeout=60,
            follow_redirects=False,
        )
        response.raise_for_status()
        return response.json()
    except httpx.HTTPStatusError as exc:
        raise RuntimeError(
            f"Farlook returned HTTP {exc.response.status_code}. Check permissions and quota."
        ) from None
    except (httpx.HTTPError, ValueError):
        raise RuntimeError("Could not read the Farlook response.") from None


def public_url(value):
    url = value.strip()
    parts = urlsplit(url)
    if (
        parts.scheme not in ("http", "https")
        or not parts.hostname
        or parts.username is not None
    ):
        raise ValueError("Enter a public HTTP(S) URL without credentials.")
    return url
