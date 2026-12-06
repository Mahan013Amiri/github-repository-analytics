
import os
import time

import requests
from dotenv import load_dotenv
import copy
import json

load_dotenv()


class GitHubAPIClient:

    BASE_URL = "https://api.github.com"

    def __init__(
            self,
            timeout=10,
            max_retries=3,
            base_delay=1,
            max_wait=60,
            cache_ttl=300
    ):

        self.timeout = timeout
        self.max_retries = max_retries
        self.base_delay = base_delay
        self.max_wait = max_wait

        self.cache_ttl = cache_ttl
        self._cache = {}

        self.session = requests.Session()

        self.session.headers.update({
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28"
        })

        token = os.getenv("GITHUB_TOKEN")

        if token:
            self.session.headers.update({
                "Authorization": f"Bearer {token}"
            })

    def get(self, endpoint, params=None, headers=None):

        url = f"{self.BASE_URL}/{endpoint.lstrip('/')}"

        cache_key = (
            endpoint.lstrip("/"),
            json.dumps(
                {
                    "params": params or {},
                    "headers": headers or {}
                },
                sort_keys=True,
                default=str
            )
        )

        now = time.monotonic()

        if self.cache_ttl > 0 and cache_key in self._cache:

            expires_at, cached_data = self._cache[cache_key]

            if now < expires_at:
                return copy.deepcopy(cached_data)

            del self._cache[cache_key]


        for attempt in range(self.max_retries + 1):

            try:
                response = self.session.get(
                    url,
                    params=params,
                    headers=headers,
                    timeout=self.timeout
                )

                status_code = response.status_code

                remaining = response.headers.get(
                    "X-RateLimit-Remaining"
                )

                is_rate_limited = (
                    status_code == 429
                    or (
                        status_code == 403
                        and remaining == "0"
                    )
                )

                is_server_error = status_code in (
                    500, 502, 503, 504
                )

                should_retry = (
                    is_rate_limited or is_server_error
                )

                if should_retry:

                    if attempt >= self.max_retries:
                        response.raise_for_status()

                    retry_after = response.headers.get(
                        "Retry-After"
                    )

                    reset = response.headers.get(
                        "X-RateLimit-Reset"
                    )

                    if retry_after is not None:
                        wait_time = float(retry_after)

                    elif is_rate_limited and reset is not None:
                        wait_time = max(
                            0,
                            float(reset) - time.time()
                        )

                    else:
                        wait_time = (
                            self.base_delay * (2 ** attempt)
                        )

                    if wait_time > self.max_wait:
                        raise RuntimeError(
                            f"Retry wait time ({wait_time:.1f}s) "
                            f"exceeds maximum allowed wait "
                            f"({self.max_wait}s)"
                        )

                    print(
                        f"HTTP {status_code}. "
                        f"Retrying in {wait_time:.1f}s "
                        f"(attempt {attempt + 1}/"
                        f"{self.max_retries})"
                    )

                    time.sleep(wait_time)
                    continue

                response.raise_for_status()

                data = response.json()

                if self.cache_ttl > 0:
                    self._cache[cache_key] = (
                        time.monotonic() + self.cache_ttl,
                        copy.deepcopy(data)
                    )

                return data


            except requests.exceptions.Timeout as error:

                if attempt >= self.max_retries:
                    raise RuntimeError(
                        "GitHub API request timed out after "
                        f"{self.max_retries + 1} attempts"
                    ) from error

                wait_time = (
                    self.base_delay * (2 ** attempt)
                )

                if wait_time > self.max_wait:
                    raise RuntimeError(
                        "Retry wait time exceeds maximum allowed wait"
                    ) from error

                print(
                    f"Timeout. Retrying in {wait_time}s..."
                )

                time.sleep(wait_time)

            except requests.exceptions.ConnectionError as error:

                if attempt >= self.max_retries:
                    raise RuntimeError(
                        "GitHub API connection failed after "
                        f"{self.max_retries + 1} attempts"
                    ) from error

                wait_time = (
                    self.base_delay * (2 ** attempt)
                )

                if wait_time > self.max_wait:
                    raise RuntimeError(
                        "Retry wait time exceeds maximum allowed wait"
                    ) from error

                print(
                    f"Connection error. Retrying in "
                    f"{wait_time}s..."
                )

                time.sleep(wait_time)

            except requests.exceptions.HTTPError as error:

                response = error.response
                status_code = response.status_code

                if status_code in (403, 429):

                    remaining = response.headers.get(
                        "X-RateLimit-Remaining"
                    )

                    reset = response.headers.get(
                        "X-RateLimit-Reset"
                    )

                    retry_after = response.headers.get(
                        "Retry-After"
                    )

                    if (
                        status_code == 429
                        or remaining == "0"
                        or retry_after is not None
                    ):
                        raise RuntimeError(
                            "GitHub API Rate Limit exceeded. "
                            f"Remaining: {remaining}, "
                            f"Retry-After: {retry_after}, "
                            f"Reset timestamp: {reset}"
                        ) from error

                    raise RuntimeError(
                        "GitHub API access forbidden (HTTP 403). "
                        "Check your token permissions or API restrictions."
                    ) from error

                raise RuntimeError(
                    f"GitHub API returned HTTP {status_code}"
                ) from error

            except requests.exceptions.RequestException as error:

                raise RuntimeError(
                    f"GitHub API request error: {error}"
                ) from error

        raise RuntimeError("GitHub API request failed")

    def get_paginated(
            self,
            endpoint,
            params=None,
            per_page=100,
            max_pages=None
    ):

        all_data = []
        page = 1
        total_pages = 0
        total_records = 0

        request_params = params.copy() if params else {}
        request_params["per_page"] = per_page

        while True:

            if max_pages is not None and page > max_pages:
                break

            request_params["page"] = page

            page_data = self.get(
                endpoint,
                params=request_params
            )

            if not isinstance(page_data, list):
                raise RuntimeError(
                    "Paginated endpoint must return a list"
                )

            all_data.extend(page_data)
            total_pages += 1
            total_records += len(page_data)

            if len(page_data) < per_page:
                break

            page += 1
        print(
            f"Pagination completed: "
            f"{total_records:,} records across "
            f"{total_pages} pages"
        )
        return all_data
    def get_repository(self, owner, repo):

        endpoint = f"repos/{owner}/{repo}"

        return self.get(endpoint)
