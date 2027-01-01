from typing import Any, Optional, Union
from ..services.utils.validator import Validator
from ..services.utils.base_service import BaseService
from ..types.utils.sentinel import SENTINEL
from ..types.utils.cast_models import cast_models
from ..types.utils.base_model import construct_lenient
from ..types.operation import Operation_adapter
from ..types import (
    BadGatewayEncoded,
    BadRequestEncoded,
    ForbiddenEncoded,
    GatewayTimeoutEncoded,
    InternalServerErrorEncoded,
    NotFoundEncoded,
    Operation,
    OperationPage,
    ServiceUnavailableEncoded,
    TooManyRequestsEncoded,
    UnauthorizedEncoded,
)
from ..net.transport.serializer import Serializer
from ..net.transport.http_response import HttpResponse
from ..net.sdk_config import should_validate_response
from ..net.sdk_config import SdkConfig
from ..net.environment.environment import HarborApiClientEnvironment
from ..core.request_options import RequestOptions
from ..services.async_.utils.to_async import to_async
from typing import Awaitable


class OperationsClient(BaseService):
    """
    Fern-style resource client for OperationsClient.
    Exposes this resource's endpoints and, when the resource has sub-resources, lazy
    accessors to its child clients (`client.<parent>.<child>.method(...)`).
    Inherits authentication, base-url and request handling from BaseService.
    """

    def __init__(self, *args, **kwargs):
        """Initialize the resource client, its child clients and method-level configs."""
        super().__init__(*args, **kwargs)
        self._raw_client = self.with_raw_response
        self._get_config: SdkConfig = {}
        self._delete_config: SdkConfig = {}
        self._list_config: SdkConfig = {}
        self._cancel_config: SdkConfig = {}

    def set_get_config(self, config: SdkConfig):
        """
        Sets method-level configuration for get.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._get_config = config
        return self

    def set_delete_config(self, config: SdkConfig):
        """
        Sets method-level configuration for delete.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._delete_config = config
        return self

    def set_list_config(self, config: SdkConfig):
        """
        Sets method-level configuration for list.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._list_config = config
        return self

    def set_cancel_config(self, config: SdkConfig):
        """
        Sets method-level configuration for cancel.

        :param SdkConfig config: Configuration dictionary to override service-level defaults.
        :return: The service instance for method chaining.
        """
        self._cancel_config = config
        return self

    @property
    def with_raw_response(self) -> "RawOperationsClient":
        """
        Returns a raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers) instead of
        the bare deserialized body.
        """
        return RawOperationsClient(self)

    @cast_models
    def get(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Operation:
        """get

        :param id: id
        :type id: str
        :param organization_id: organization_id
        :type organization_id: str
        ...
        :raises RequestError: Raised when a request fails, with optional HTTP status code and details.
        ...
        :return: The parsed response data.
        :rtype: Operation
        """

        Validator(str).validate(id, "id")
        Validator(str).validate(organization_id, "organization_id")

        resolved_config = self._get_resolved_config(self._get_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or HarborApiClientEnvironment.DEFAULT.url}/v1/operations/{{id}}",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "Harbor-API-Version", self._global_headers.get("Harbor-API-Version")
            )
            .add_path("id", id)
            .add_query("organization_id", organization_id)
            .add_error(401, UnauthorizedEncoded)
            .add_error(403, ForbiddenEncoded)
            .add_error(404, NotFoundEncoded)
            .add_error(429, TooManyRequestsEncoded)
            .add_error(500, InternalServerErrorEncoded)
            .add_error(502, BadGatewayEncoded)
            .add_error(503, ServiceUnavailableEncoded)
            .add_error(504, GatewayTimeoutEncoded)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return (
            None
            if response in (b"", "")
            else (
                Operation_adapter.validate_python(response)
                if should_validate_response(resolved_config)
                else construct_lenient(Operation, response)
            )
        )

    @cast_models
    def delete(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Any:
        """Forget the operation without cancelling the work.

        :param id: id
        :type id: str
        :param organization_id: organization_id
        :type organization_id: str
        ...
        :raises RequestError: Raised when a request fails, with optional HTTP status code and details.
        ...
        :return: The parsed response data.
        :rtype: Any
        """

        Validator(str).validate(id, "id")
        Validator(str).validate(organization_id, "organization_id")

        resolved_config = self._get_resolved_config(
            self._delete_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or HarborApiClientEnvironment.DEFAULT.url}/v1/operations/{{id}}",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "Harbor-API-Version", self._global_headers.get("Harbor-API-Version")
            )
            .add_path("id", id)
            .add_query("organization_id", organization_id)
            .add_error(401, UnauthorizedEncoded)
            .add_error(403, ForbiddenEncoded)
            .add_error(404, NotFoundEncoded)
            .add_error(429, TooManyRequestsEncoded)
            .add_error(500, InternalServerErrorEncoded)
            .add_error(502, BadGatewayEncoded)
            .add_error(503, ServiceUnavailableEncoded)
            .add_error(504, GatewayTimeoutEncoded)
            .serialize()
            .set_method("DELETE")
        )

        response, status, content = self.send_request(serialized_request)
        return response

    @cast_models
    def list(
        self,
        *,
        organization_id: str,
        page_size: str = SENTINEL,
        page_token: str = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> OperationPage:
        """list

        :param organization_id: organization_id
        :type organization_id: str
        :param page_size: page_size, defaults to None
        :type page_size: str, optional
        :param page_token: page_token, defaults to None
        :type page_token: str, optional
        ...
        :raises RequestError: Raised when a request fails, with optional HTTP status code and details.
        ...
        :return: The parsed response data.
        :rtype: OperationPage
        """

        Validator(str).validate(organization_id, "organization_id")
        Validator(str).is_optional().validate(page_size, "page_size")
        Validator(str).is_optional().validate(page_token, "page_token")

        resolved_config = self._get_resolved_config(self._list_config, request_options)

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or HarborApiClientEnvironment.DEFAULT.url}/v1/operations",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "Harbor-API-Version", self._global_headers.get("Harbor-API-Version")
            )
            .add_query("organization_id", organization_id)
            .add_query("page_size", page_size)
            .add_query("page_token", page_token)
            .add_error(401, UnauthorizedEncoded)
            .add_error(403, ForbiddenEncoded)
            .add_error(404, NotFoundEncoded)
            .add_error(429, TooManyRequestsEncoded)
            .add_error(500, InternalServerErrorEncoded)
            .add_error(502, BadGatewayEncoded)
            .add_error(503, ServiceUnavailableEncoded)
            .add_error(504, GatewayTimeoutEncoded)
            .serialize()
            .set_method("GET")
        )

        response, status, content = self.send_request(serialized_request)
        return (
            None
            if response in (b"", "")
            else (
                OperationPage.model_validate(response)
                if should_validate_response(resolved_config)
                else construct_lenient(OperationPage, response)
            )
        )

    @cast_models
    def cancel(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Any:
        """Request cancellation. Once finalization begins the operation may still succeed.

        :param id: id
        :type id: str
        :param organization_id: organization_id
        :type organization_id: str
        ...
        :raises RequestError: Raised when a request fails, with optional HTTP status code and details.
        ...
        :return: The parsed response data.
        :rtype: Any
        """

        Validator(str).validate(id, "id")
        Validator(str).validate(organization_id, "organization_id")

        resolved_config = self._get_resolved_config(
            self._cancel_config, request_options
        )

        serialized_request = (
            Serializer(
                f"{self._resolve_base_url(resolved_config) or HarborApiClientEnvironment.DEFAULT.url}/v1/operations/{{id}}/cancel",
                [self.get_access_token(resolved_config)],
                resolved_config,
            )
            .add_header(
                "Harbor-API-Version", self._global_headers.get("Harbor-API-Version")
            )
            .add_path("id", id)
            .add_query("organization_id", organization_id)
            .add_error(401, UnauthorizedEncoded)
            .add_error(403, ForbiddenEncoded)
            .add_error(404, NotFoundEncoded)
            .add_error(429, TooManyRequestsEncoded)
            .add_error(500, InternalServerErrorEncoded)
            .add_error(502, BadGatewayEncoded)
            .add_error(503, ServiceUnavailableEncoded)
            .add_error(504, GatewayTimeoutEncoded)
            .serialize()
            .set_method("POST")
        )

        response, status, content = self.send_request(serialized_request)
        return response


class RawOperationsClient:
    """
    Raw-response client for OperationsClient.

    Each method delegates to the matching :class:`OperationsClient` method and wraps the result in
    an ``HttpResponse[T]`` so callers can read ``.data`` alongside ``.status_code`` and
    ``.headers``.
    """

    def __init__(self, client: OperationsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    def get(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Operation]:
        data = OperationsClient.get(
            self._client,
            id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def delete(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Any]:
        data = OperationsClient.delete(
            self._client,
            id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def list(
        self,
        *,
        organization_id: str,
        page_size: str = SENTINEL,
        page_token: str = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[OperationPage]:
        data = OperationsClient.list(
            self._client,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "page_token": page_token,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    def cancel(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Any]:
        data = OperationsClient.cancel(
            self._client,
            id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)


class AsyncOperationsClient(OperationsClient):
    """
    Async wrapper for OperationsClient. Mirrors the sync client's endpoints (awaitable) and, for a
    resource with sub-resources, its lazy child accessors (returning the async child clients).
    """

    @property
    def with_raw_response(self) -> "AsyncRawOperationsClient":  # type: ignore[override]
        """
        Returns an async raw-response client whose methods mirror this resource but return
        ``HttpResponse[T]`` (parsed body plus the raw status code and headers).
        """
        return AsyncRawOperationsClient(self)

    def get(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Operation]:  # type: ignore[override]
        return to_async(super().get)(
            id, organization_id=organization_id, request_options=request_options
        )

    def delete(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Any]:  # type: ignore[override]
        return to_async(super().delete)(
            id, organization_id=organization_id, request_options=request_options
        )

    def list(
        self,
        *,
        organization_id: str,
        page_size: str = SENTINEL,
        page_token: str = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[OperationPage]:  # type: ignore[override]
        return to_async(super().list)(
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "page_token": page_token,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )

    def cancel(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> Awaitable[Any]:  # type: ignore[override]
        return to_async(super().cancel)(
            id, organization_id=organization_id, request_options=request_options
        )


class AsyncRawOperationsClient:
    """
    Async raw-response client for AsyncOperationsClient.
    """

    def __init__(self, client: AsyncOperationsClient):
        self._client = client
        self._client_wrapper = client._client_wrapper

    async def get(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Operation]:
        data = await AsyncOperationsClient.get(
            self._client,
            id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def delete(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Any]:
        data = await AsyncOperationsClient.delete(
            self._client,
            id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def list(
        self,
        *,
        organization_id: str,
        page_size: str = SENTINEL,
        page_token: str = SENTINEL,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[OperationPage]:
        data = await AsyncOperationsClient.list(
            self._client,
            organization_id=organization_id,
            **dict[str, Any](
                {
                    k: v
                    for k, v in {
                        "page_size": page_size,
                        "page_token": page_token,
                    }.items()
                    if v is not SENTINEL
                }
            ),
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)

    async def cancel(
        self,
        id: str,
        *,
        organization_id: str,
        request_options: Optional[RequestOptions] = None,
    ) -> HttpResponse[Any]:
        data = await AsyncOperationsClient.cancel(
            self._client,
            id,
            organization_id=organization_id,
            request_options=request_options,
        )
        return HttpResponse(data=data, response=self._client._last_response)
