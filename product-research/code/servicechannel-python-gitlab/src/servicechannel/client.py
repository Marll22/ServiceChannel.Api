import asyncio
import datetime
import logging
import random
import uuid
from enum import Enum
from typing import Any, Callable, Dict, List, Literal, Optional, Set, TypeVar, Union
from urllib.parse import urlencode

import httpx
from httpx import AsyncClient
from pydantic import BaseModel

from .auth import ServiceChannelOAuth2
from .config import ServiceChannelConfig
from .models import User
from .models.check_in import (
    UniversalCheckInAction,
    UniversalCheckInOutResponse,
    UniversalCheckOutAction,
)
from .models.invoice import Invoice
from .models.note import GetNotesResponse
from .models.subscriber import RegisterSubscriberRequest
from .models.work_activity import (
    CreateWorkActivityAction,
    CreateWorkActivityResponse,
    UpdateWorkActivityAction,
    WorkActivity,
)
from .models.work_order import (
    CreateWoResponse,
    CreateWorkOrderAction,
    UpdateWoStatusAction,
    UpdateWoStatusResponse,
    WorkOrder,
)

ISO_FMT = "%Y-%m-%dT%H:%M:%SZ"  # 2025-02-01T00:00:00Z

# Configure loggers
log = logging.getLogger(__name__)  # Business logic logger
transport_log = logging.getLogger("httpx")  # HTTP transport logger
T = TypeVar("T", bound=BaseModel)  # Type variable for the model being fetched


class ServiceChannel:
    PAGE_PARAM_NAME: str = "page"
    PAGE_SIZE_PARAM_NAME: str = "pageSize"
    DEFAULT_MAX_PAGES_TO_FETCH: int = 400
    DEFAULT_PAGE_SIZE: int = 50

    def __init__(self, config: ServiceChannelConfig):
        self._base_url = str(
            config.base_url
        )  # base_url should not have a trailing slash
        self._config = config

        # Generate a unique client ID for logging
        self._client_id = str(uuid.uuid4())[:8]
        log.info(
            f"Initializing ServiceChannel client",
            extra={
                "client_id": self._client_id,
                "base_url": self._base_url,
                "timeout": config.timeout_s,
            }
        )

        # The client instance is created here and passed to the Auth class.
        # The Auth class will use this same client for its token requests.
        self._auth = ServiceChannelOAuth2(config=config)
        self._client = AsyncClient(
            base_url=self._base_url,  # Set base_url on client for convenience
            timeout=config.timeout_s,
            auth=self._auth,
        )

        self._sem = asyncio.Semaphore(self._config.concurrent_requests_limit)

    async def initialize(self):
        """Initialize the client and obtain initial authentication token."""
        log.info(f"Initializing client authentication", extra={"client_id": self._client_id})
        await self._auth._refresh()
        log.info(f"Client initialized successfully", extra={"client_id": self._client_id})
    
    async def close(self):
        """Close the client and cleanup resources."""
        log.info(f"Closing ServiceChannel client", extra={"client_id": self._client_id})
        await self._client.aclose()
        log.info(f"Client closed successfully", extra={"client_id": self._client_id})
    
    async def __aenter__(self):
        """Async context manager entry."""
        await self.initialize()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit."""
        await self.close()
        return False

    async def _request(
        self,
        endpoint: str,  # Should be relative path, e.g., "/workorders"
        method: Literal["GET", "POST", "PUT", "DELETE"] = "GET",
        retries: int = 2,  # Consider config.default_retries
        **kwargs,
    ):
        # Token logic is now handled by self._client.auth (ServiceChannelOAuth2)
        # Headers passed in kwargs will be merged with the Authorization header by httpx

        # Ensure endpoint is relative if base_url is set on client
        url = endpoint  # httpx client with base_url handles joining

        # Timeout can be passed per request, overriding client's default
        request_timeout = kwargs.pop(
            "timeout", self._config.timeout_s
        )  # Use config default if not specified

        attempt = 0
        last_error: Optional[Exception] = None

        while attempt <= retries:
            try:
                # Pass the per-request timeout to the client.request call
                response = await self._client.request(
                    method,
                    url,
                    timeout=request_timeout,
                    **kwargs,  # Auth headers automatically added
                )

                if response.status_code >= 400:
                    error_message = f"Error: {response.status_code} - {response.text}"
                    log.error(
                        f"Request failed",
                        extra={
                            "client_id": self._client_id,
                            "method": method,
                            "url": str(response.url),
                            "status_code": response.status_code,
                            "attempt": attempt + 1,
                            "max_attempts": retries + 1,
                            "response_body": response.text[:1000] if response.text else None,
                        }
                    )

                    # Only retry on rate limits (429) and server errors (5xx)
                    # Don't retry on client errors (4xx) that indicate resource unavailability or permission issues
                    if 400 <= response.status_code < 500:
                        # Only retry on rate limiting
                        if response.status_code == 429:
                            # Rate limit - we should retry with backoff
                            if not (attempt < retries):  # If this was the last attempt
                                response.raise_for_status()
                        else:
                            # All other client errors (401, 403, 404, etc.) should not be retried
                            # as they indicate permission issues or unavailable resources
                            log.warning(
                                f"Non-retryable client error",
                                extra={
                                    "client_id": self._client_id,
                                    "status_code": response.status_code,
                                    "url": str(response.url),
                                }
                            )
                            response.raise_for_status()
                    else:
                        # For 5xx server errors
                        if not (attempt < retries):  # If this was the last attempt
                            response.raise_for_status()  # Raise error if max retries reached

                    # Exponential backoff with jitter for retriable errors
                    delay = min(
                        (2**attempt) + (random.randint(0, 1000) / 1000), 30
                    )  # Max delay 30s
                    log.warning(
                        f"Retrying request",
                        extra={
                            "client_id": self._client_id,
                            "method": method,
                            "url": str(response.url),
                            "status_code": response.status_code,
                            "delay_seconds": round(delay, 2),
                            "attempt": attempt + 1,
                            "max_attempts": retries + 1,
                        }
                    )
                    await asyncio.sleep(delay)
                    attempt += 1
                    continue  # Retry the loop

                # Log successful responses at debug level
                if log.isEnabledFor(logging.DEBUG):
                    log.debug(
                        f"Request successful",
                        extra={
                            "client_id": self._client_id,
                            "method": method,
                            "url": str(response.url),
                            "status_code": response.status_code,
                        }
                    )
                return response  # Success

            except httpx.TimeoutException as e:  # More specific timeout exception
                last_error = e
                log.warning(
                    f"Request timeout",
                    extra={
                        "client_id": self._client_id,
                        "method": method,
                        "url": url,
                        "attempt": attempt + 1,
                        "max_attempts": retries + 1,
                        "timeout": request_timeout,
                    }
                )
            except httpx.RequestError as e:  # Catches other httpx network errors
                last_error = e
                log.warning(
                    f"Request error",
                    extra={
                        "client_id": self._client_id,
                        "method": method,
                        "url": url,
                        "attempt": attempt + 1,
                        "max_attempts": retries + 1,
                        "error": str(e),
                        "error_type": type(e).__name__,
                    }
                )

            if attempt < retries:
                delay = min((2**attempt) + (random.randint(0, 1000) / 1000), 30)
                log.info(
                    f"Scheduling retry",
                    extra={
                        "client_id": self._client_id,
                        "method": method,
                        "url": url,
                        "next_attempt": attempt + 2,
                        "max_attempts": retries + 1,
                        "delay_seconds": round(delay, 2),
                    }
                )
                await asyncio.sleep(delay)
            attempt += 1

        # If loop finishes due to retries exhausted
        if last_error:
            log.error(
                f"Max retries exhausted",
                extra={
                    "client_id": self._client_id,
                    "method": method,
                    "url": url,
                    "last_error": str(last_error),
                    "error_type": type(last_error).__name__,
                }
            )
            raise last_error  # Re-raise the last encountered error
        else:
            # Should not be reached if errors always set last_error or raise
            log.error(
                f"Max retries exhausted with unknown error",
                extra={
                    "client_id": self._client_id,
                    "method": method,
                    "url": url,
                }
            )
            raise httpx.RequestError(
                "Max retries reached with unknown error after API request."
            )

    async def find_users(self) -> list[User]:
        """
        Get a list of users.
        """
        log.info("Finding users", extra={"client_id": self._client_id})
        
        users = await self._fetch_paginated_odata(
            api_path="/odata/users",
            filter_params={},
            model_validator=User.model_validate,
            page_size_value=50,
            fetch_all=True,
            max_pages_to_fetch_if_all=100,
        )
        
        log.info(
            "Users found",
            extra={
                "client_id": self._client_id,
                "count": len(users),
            }
        )
        return users

    async def find_work_order(self, wo_id: str | int) -> WorkOrder:
        """
        Get a work order by its ID.
        """
        log.info(
            "Finding work order",
            extra={
                "client_id": self._client_id,
                "work_order_id": wo_id,
            }
        )
        
        data = await self._request(
            f"/workorders/{wo_id}",
        )
        work_order = WorkOrder.model_validate(data.json())
        
        log.info(
            "Work order found",
            extra={
                "client_id": self._client_id,
                "work_order_id": wo_id,
                "status": work_order.status.primary if work_order.status else None,
            }
        )
        return work_order

    async def _fetch_paginated(
        self,
        api_path: str,
        filter_params: Dict[str, Any],
        model_validator: Callable[[Dict[str, Any]], T],
        initial_page_number: int,
        page_size_value: int,
        fetch_all: bool,
        max_pages_to_fetch_if_all: int,
    ) -> List[T]:
        """
        Generic function to fetch paginated results from an API endpoint.

        Args:
            api_path: The base API path (e.g., "/workorders").
            filter_params: Dictionary of query parameters for filtering (excluding pagination).
            model_validator: A function to validate/transform raw dict items into model instances.
            initial_page_number: The starting page number (1-indexed).
            page_size_value: The number of items per page.
            fetch_all: If True, fetch multiple pages up to `max_pages_to_fetch_if_all`.
                       If False, fetches only the `initial_page_number`.
            max_pages_to_fetch_if_all: Safety limit for the number of pages when `fetch_all` is True.

        Returns:
            A list of validated model instances.
        """
        all_items_raw: List[Dict[str, Any]] = []
        current_page = initial_page_number

        # Determine how many pages to loop through
        # If not fetching all, we loop once for the initial_page_number.
        # If fetching all, we loop up to max_pages_to_fetch_if_all times.
        num_iterations = max_pages_to_fetch_if_all if fetch_all else 1

        for i in range(num_iterations):
            # If not fetching all, current_page is fixed to initial_page_number.
            # If fetching all, current_page increments from initial_page_number.
            page_to_fetch = (
                initial_page_number + i if fetch_all else initial_page_number
            )

            # Prepare query parameters for this specific page request
            request_params = filter_params.copy()
            request_params[self.PAGE_PARAM_NAME] = page_to_fetch
            request_params[self.PAGE_SIZE_PARAM_NAME] = page_size_value

            query_string = urlencode(
                request_params, doseq=True
            )  # doseq=True for list params
            full_url = f"{api_path}?{query_string}"

            log.info(
                f"Fetching page {page_to_fetch} (iteration {i + 1}/{num_iterations}) from {self._base_url}{full_url}"
            )
            response = await self._request(full_url)  # Assumes self.request exists
            data = response.json()

            if not isinstance(data, list):
                log.warning(
                    f"Expected a list from API for page {page_to_fetch}, got {type(data)}. Stopping pagination."
                )
                break
            if not data:
                log.info(
                    f"No data returned for page {page_to_fetch}. Stopping pagination."
                )
                break

            all_items_raw.extend(data)

            # If we are not fetching all pages, or if we got fewer results than page_size,
            # we've fetched what we need or reached the end.
            if not fetch_all or len(data) < page_size_value:
                break

        # Validate all collected raw items
        # This is done outside the loop to potentially optimize (e.g., batch validation if possible)
        # and to keep the loop focused on fetching.
        validated_items = [model_validator(item) for item in all_items_raw]
        return validated_items

    @staticmethod
    def _normalize_param_value(
        value: Union[List[Union[str, Enum]], Union[str, Enum], None],
    ) -> Optional[List[str]]:
        """Converts a single value or list of values (str or Enum) to a list of strings."""
        if value is None:
            return None
        if not isinstance(value, list):
            items = [value]
        else:
            items = value

        return [item.value if isinstance(item, Enum) else str(item) for item in items]

    async def _find_invoices(self) -> list[Invoice]:
        """
        FIXME: proper with paging etc
        Get all invoices.
        """
        data: list = (
            await self._request(
                "/invoices",
            )
        ).json()
        return [Invoice.model_validate(item) for item in data]

    async def _create_work_order(
        self, work_order: CreateWorkOrderAction
    ) -> CreateWoResponse:
        """
        Only for testing purposes
        Create a new work order.
        """
        data = await self._request(
            "/workorders",
            method="POST",
            json=work_order.model_dump(
                mode="json",
                by_alias=True,
                exclude_none=True,
            ),
        )
        return CreateWoResponse.model_validate(data.json())

    async def _register_subscriber(
        self,
        register_request: RegisterSubscriberRequest,
    ):
        """
        Only for testing purposes
        Register a new subscriber.
        """
        data = await self._request(
            "/subscribers",
            method="POST",
            json=register_request.model_dump(
                mode="json",
                by_alias=True,
                exclude_none=True,
            ),
        )
        return data.json()

    async def find_notes(
        self,
        work_order_id: str | int,
    ) -> GetNotesResponse:
        """
        FIXME: implement properly
        /workorders/{workorderId}/notes
        parameters: workorderId, paging pageNumber:pageSize
        :param work_order_id:
        :return:
        """
        # use pageNumber = 1 and pageSize = 999
        data = await self._request(
            f"/workorders/{work_order_id}/notes",
            params={"pageNumber": 1, "pageSize": 999},
        )
        return GetNotesResponse.model_validate(data.json())

    async def create_note(
        self,
        work_order_id: str | int,
        note: str,
        notify_followers: bool = False,
    ):
        """
        Create a new note for a work order.
        """
        log.info(
            "Creating note",
            extra={
                "client_id": self._client_id,
                "work_order_id": work_order_id,
                "note_length": len(note),
                "notify_followers": notify_followers,
            }
        )
        
        data = await self._request(
            f"/workorders/{work_order_id}/notes",
            method="POST",
            json={
                "Note": note,
                "NotifyFollowers": notify_followers,
            },
        )
        result = data.json()
        
        log.info(
            "Note created",
            extra={
                "client_id": self._client_id,
                "work_order_id": work_order_id,
                "note_id": result.get("Id") if isinstance(result, dict) else None,
            }
        )
        return result

    async def check_in(
        self,
        check_in_request: UniversalCheckInAction,
        work_order_id: str | int,
    ) -> UniversalCheckInOutResponse:
        """
        EXAMPLE
              POST /workorders/{workorderId}/universalCheckIn
            {
              "WorkTypeId": 1,
              "UserId": 1544987,
              "TechsCount": 2,
              "CheckInTime": "2018-10-23T08:30:00Z"
            }
        :param check_in_request:
        :param work_order_id:
        :return:
        """
        response = await self._request(
            f"/workorders/{work_order_id}/universalCheckIn",
            method="POST",
            json=check_in_request.model_dump(
                mode="json",
                by_alias=True,
                exclude_none=True,
            ),
        )
        return UniversalCheckInOutResponse.model_validate(response.json())

    async def check_out(
        self,
        check_out_request: UniversalCheckOutAction,
        work_order_id: str | int,
    ) -> UniversalCheckInOutResponse:
        """
        EXAMPLE
            POST /workorders/{workorderId}/universalCheckOut
            {
              "WorkTypeId": 1,
              "PrimaryStatus": "IN PROGRESS",
              "ExtendedStatus": "",
              "ActionStatus": "Complete",
              "Resolution": "We need more time to complete this job.",
              "UserId": 1544987,
              "CheckOutTime": "2018-10-23T09:30:00Z"
            }
        :param check_out_request:
        :param work_order_id:
        :return:
        """
        response = await self._request(
            f"/workorders/{work_order_id}/universalCheckOut",
            method="POST",
            json=check_out_request.model_dump(
                mode="json",
                by_alias=True,
                exclude_none=True,
            ),
        )
        return UniversalCheckInOutResponse.model_validate(response.json())

    async def create_work_acitivity(
        self,
        work_order_id: str | int,
        work_activity: CreateWorkActivityAction,
    ) -> CreateWorkActivityResponse:
        """
        Create a new work activity for a work order.
        """
        data = await self._request(
            f"/workorders/{work_order_id}/workactivities",
            method="POST",
            json=work_activity.model_dump(
                mode="json",
                by_alias=True,
                exclude_none=True,
            ),
        )
        return CreateWorkActivityResponse.model_validate(data.json())

    async def update_work_activity(
        self,
        work_order_id: str | int,
        work_activity_id: str | int,
        update_request: UpdateWorkActivityAction,
    ) -> CreateWorkActivityResponse:
        """
        Update a work activity for a work order.
        """
        data = await self._request(
            f"/workorders/{work_order_id}/workactivities/{work_activity_id}",
            method="PUT",
            json=update_request.model_dump(
                mode="json",
                by_alias=True,
                exclude_none=True,
            ),
        )
        return CreateWorkActivityResponse.model_validate(data.json())

    async def delete_work_activity(
        self, work_order_id: str | int, work_activity_id: str | int
    ):
        params = {"workactivityIds": [work_activity_id]}
        data = await self._request(
            f"/workorders/{work_order_id}/workactivities",
            method="DELETE",
            params=params,
        )
        return data

    async def find_work_activities(
        self,
        work_order_id: str | int,
    ) -> list[WorkActivity]:
        """
        Get all work activities for a work order.
        T
        /odata/workorders({workorderId})/workactivities
        List work activities of the specified work order
        """
        data: list = (
            await self._request(
                f"/odata/workorders({work_order_id})/workactivities",
            )
        ).json()["value"]
        return [WorkActivity.model_validate(item) for item in data]

    async def find_work_orders(
        self,
        *,
        id_in: Optional[List[str | int]] = None,
        primary_status_in: Optional[List[str]] = None,
        extended_status_in: Optional[List[str]] = None,
        primary_status_not_in: Optional[List[str]] = None,
        extended_status_not_in: Optional[List[str]] = None,
        call_date_from: Optional[datetime.datetime] = None,
        call_date_to: Optional[datetime.datetime] = None,
        updated_date_from: Optional[datetime.datetime] = None,
        updated_date_to: Optional[datetime.datetime] = None,
        page_size: int = DEFAULT_PAGE_SIZE,
        fetch_all: bool = True,
        max_pages: int = DEFAULT_MAX_PAGES_TO_FETCH,
    ) -> List[WorkOrder]:
        """
        Fetch work orders with an OData filter.  Combines status inclusion /
        exclusion lists and a CallDate range.

        Raises
        ------
        ValueError
            * date range > 365 days
            * `call_date_from` > `call_date_to`
        """

        # ---------------------------- #
        # 1. Date‑range validation     #
        # ---------------------------- #
        utc = datetime.timezone.utc
        now_utc = datetime.datetime.now(utc)

        # ── helper to normalise the inputs ──────────────────────────────────
        def _to_set(val: Optional[List[str]], *, name: str) -> Optional[set[str]]:
            if val is None:
                return None
            if isinstance(val, str):
                raise ValueError(
                    f'Parameter "{name}" must be a list/tuple/set of status codes, '
                    f'not the bare string "{val}".  Wrap it in [ ] or ( ).'
                )
            if not isinstance(val, List):
                raise TypeError(
                    f'Parameter "{name}" must be a list of str, got {type(val)}'
                )
            return set(val)

        primary_status_in = _to_set(primary_status_in, name="primary_status_in")
        extended_status_in = _to_set(extended_status_in, name="extended_status_in")
        primary_status_not_in = _to_set(
            primary_status_not_in, name="primary_status_not_in"
        )
        extended_status_not_in = _to_set(
            extended_status_not_in, name="extended_status_not_in"
        )

        def to_utc(ts: datetime.datetime | None) -> datetime.datetime | None:
            if ts is None:
                return ts
            if ts.tzinfo is None:
                return ts.replace(tzinfo=utc)
            return ts.astimezone(utc)

        call_date_from = to_utc(call_date_from)  # type: ignore
        call_date_to = to_utc(call_date_to)  # type: ignore
        updated_date_from = to_utc(updated_date_from)  # type: ignore
        updated_date_to = to_utc(updated_date_to)  # type: ignore

        if call_date_to is None:
            # Sometimes they are assigned future call-date
            call_date_to = now_utc + datetime.timedelta(days=30)
        if call_date_from is None:
            # 365‑day safety: server will refuse older, but we clamp anyway
            call_date_from = call_date_to - datetime.timedelta(days=365)

        if call_date_from > call_date_to:
            raise ValueError("call_date_from must be ≤ call_date_to")

        if (call_date_to - call_date_from).days > 365:
            raise ValueError("Date range cannot exceed 365 days")

        # ---------------------------- #
        # 2. Build $filter clauses     #
        # ---------------------------- #
        clauses: List[str] = []

        def _build_in(prop: str, values: Optional[Set[str]], neg: bool = False):
            """Return "(prop eq 'A' or prop eq 'B')"  or  "(prop ne 'A' and …)"""  # noqa: D401
            if not values:
                return None
            op = "ne" if neg else "eq"
            join = " and " if neg else " or "
            inner = join.join(f"{prop} {op} '{v}'" for v in sorted(values))
            return f"({inner})"

        # 2a. status filters
        clauses += list(
            filter(
                None,
                [
                    _build_in("Status/Primary", primary_status_in, neg=False),
                    _build_in("Status/Extended", extended_status_in, neg=False),
                    _build_in("Status/Primary", primary_status_not_in, neg=True),
                    _build_in("Status/Extended", extended_status_not_in, neg=True),
                ],
            )
        )

        if id_in is not None:
            if isinstance(id_in, int):
                raise ValueError("id_in must be an iterable, e.g. [123, 456]")
            id_set: set[int] | None = {int(i) for i in id_in if i is not None}
            if not id_set:
                id_set = None
        else:
            id_set = None

        if id_set:
            id_clause = " or ".join(f"Id eq {i}" for i in sorted(id_set))
            clauses.append(f"({id_clause})")

        # 2b. date filters

        # Otherwise it will return only last 90 days..
        call_date_from = call_date_from or datetime.datetime.now(
            datetime.timezone.utc
        ) - datetime.timedelta(days=360)

        clauses.append(f"(CallDate ge {call_date_from.strftime(ISO_FMT)})")
        if call_date_to is not None:
            clauses.append(f"(CallDate lt {call_date_to.strftime(ISO_FMT)})")
        if updated_date_from is not None:
            clauses.append(f"(UpdatedDate ge {updated_date_from.strftime(ISO_FMT)})")
        if updated_date_to is not None:
            clauses.append(f"(UpdatedDate lt {updated_date_to.strftime(ISO_FMT)})")

        filter_str = " and ".join(clauses) if clauses else None

        # ---------------------------- #
        # 3. Query‑string parameters   #
        # ---------------------------- #
        params: Dict[str, Any] = {
            "$count": "true",
            "$orderby": "CallDate desc",
        }
        if filter_str:
            params["$filter"] = filter_str

        params["$expand"] = "Subscriber"
        # paging handled by _fetch_paginated()
        api_path = "/odata/workorders"

        # ---------------------------- #
        # 4. Call paginated fetcher    #
        # ---------------------------- #
        log.info(
            "Searching work orders",
            extra={
                "client_id": self._client_id,
                "filters": {
                    "id_in": list(id_set) if id_set else None,
                    "primary_status_in": list(primary_status_in) if primary_status_in else None,
                    "extended_status_in": list(extended_status_in) if extended_status_in else None,
                    "primary_status_not_in": list(primary_status_not_in) if primary_status_not_in else None,
                    "extended_status_not_in": list(extended_status_not_in) if extended_status_not_in else None,
                    "call_date_from": call_date_from.isoformat() if call_date_from else None,
                    "call_date_to": call_date_to.isoformat() if call_date_to else None,
                    "updated_date_from": updated_date_from.isoformat() if updated_date_from else None,
                    "updated_date_to": updated_date_to.isoformat() if updated_date_to else None,
                },
                "page_size": page_size,
                "fetch_all": fetch_all,
                "max_pages": max_pages,
            }
        )
        
        def _model_validator(item: Dict[str, Any]) -> WorkOrder:
            return WorkOrder.model_validate(item, strict=False)

        work_orders: List[WorkOrder] = await self._fetch_paginated_odata(
            api_path=api_path,
            filter_params=params,
            model_validator=_model_validator,
            page_size_value=page_size,
            fetch_all=fetch_all,
            max_pages_to_fetch_if_all=max_pages,
        )
        
        log.info(
            "Work orders found",
            extra={
                "client_id": self._client_id,
                "count": len(work_orders),
                "unique_ids": len(set(wo.id for wo in work_orders)),
            }
        )

        return work_orders

    async def _fetch_paginated_odata(
        self,
        *,
        api_path: str,
        filter_params: Dict[str, Any],
        model_validator: Callable[[Dict[str, Any]], T],
        page_size_value: int,
        fetch_all: bool,
        max_pages_to_fetch_if_all: int,
    ) -> List[T]:
        params = filter_params.copy()
        params["$top"] = page_size_value
        params["$skip"] = 0
        params["$count"] = "true"
        query0 = urlencode(params, doseq=True, safe="(),' ")  # ← NO back‑slashes
        first_url = f"{api_path}?{query0}"
        log.info("Fetching first OData page → %s", first_url)

        first_resp = await self._request(first_url)
        first_data: Dict[str, Any] = first_resp.json()

        if not (
            isinstance(first_data, dict) and isinstance(first_data.get("value"), list)
        ):
            log.warning(
                "Unexpected OData payload on first page; aborting.  Type=%s, keys=%s",
                type(first_data),
                list(first_data)[:5],
            )
            return []

        first_items = first_data["value"]
        all_items_raw: list[list[Dict[str, Any]]] = [first_items]

        if not fetch_all or len(first_items) < page_size_value:
            return [model_validator(i) for i in first_items]

        if isinstance(first_data.get("@odata.count"), int):
            pages_total = min(
                (first_data["@odata.count"] + page_size_value - 1) // page_size_value,
                1 + max_pages_to_fetch_if_all,
            )
        else:
            pages_total = 1 + max_pages_to_fetch_if_all

        all_items_raw.extend([None] * (pages_total - 1))  # type: ignore[arg-type]

        async def _fetch_one(skip: int, slot: int):
            async with self._sem:  # ≤5 concurrent calls
                p = filter_params.copy()
                p["$top"] = page_size_value
                p["$skip"] = skip
                query = urlencode(p, doseq=True, safe="(),' ")  # ← same here
                url = f"{api_path}?{query}"
                log.info("Fetching OData page skip=%s → %s", skip, url)
                resp = await self._request(url)

            data = resp.json()
            if not (isinstance(data, dict) and isinstance(data.get("value"), list)):
                log.warning("Unexpected OData payload; page at $skip=%s dropped.", skip)
                return
            all_items_raw[slot] = data["value"]  # store the page

        tasks = [
            asyncio.create_task(_fetch_one(page_no * page_size_value, page_no))
            for page_no in range(1, pages_total)
        ]
        await asyncio.gather(*tasks)

        flattened = [item for page in all_items_raw if page for item in page]
        validated = [model_validator(obj) for obj in flattened]
        map_to_avoid_duplicates = {obj.id: obj for obj in validated}
        return list(map_to_avoid_duplicates.values())

    async def find_statuses(
        self,
        wo_id: str | int | None = None,
        subscriber_id: str | int | None = 2014916893,
    ):
        subscriber_id_part = f"?subscriberId={subscriber_id}" if subscriber_id else ""
        path = (
            f"/workorders/{wo_id}/statuses{subscriber_id_part}"
            if wo_id
            else f"/workorders/statuses{subscriber_id_part}"
        )

        data = await self._request(path)
        return data.json()

    async def update_work_order_status(
        self,
        work_order_id: str | int,
        status: UpdateWoStatusAction,
    ) -> UpdateWoStatusResponse:
        """
        Update the status of a work order.
        """

        data = await self._request(
            f"/workorders/{work_order_id}/status",
            method="PUT",
            json=status.model_dump(
                mode="json",
                by_alias=True,
                exclude_none=True,
            ),
        )
        print(data.json())
        return UpdateWoStatusResponse.model_validate(data.json())
