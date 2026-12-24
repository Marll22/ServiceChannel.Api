import datetime

import pytest

from servicechannel import ServiceChannel
from servicechannel.models import (
    CreateWoResponse,
    CreateWorkActivityAction,
    CreateWorkOrderAction,
    CreateWoStatus,
    RegisterSubscriberRequest,
    UniversalCheckInAction,
    UniversalCheckOutAction,
    UpdateWoStatusAction,
    PrimaryPascalCaseStatus
)
from servicechannel.models.types import ExtendedStatus, PrimaryStatus


@pytest.fixture
def work_order_request() -> CreateWorkOrderAction:
    call_date_utc = datetime.datetime.now(
        tz=datetime.timezone.utc
    ) - datetime.timedelta(days=1)
    example_data = {
        "ContractInfo": {
            "SubscriberId": 2014917243,
            "StoreId": "100",
            "TradeName": "HVAC",
            "ProviderId": 2000090505,
        },
        "Category": "CAPEX",
        "Priority": "P2 - 8 Hours",
        "Nte": 999,
        "CallDate": call_date_utc.isoformat(),
        "Description": "Test Work Order!",
    }
    return CreateWorkOrderAction.model_validate(example_data)


@pytest.fixture
def subscriber() -> RegisterSubscriberRequest:
    example_data = {
        "Name": "Test Subscriber",
        "Address1": "123 Main St",
        "Country": "USA",
        "State": "NY",
        "City": "New York",
        "Zip": "10001",
        "Email": "testsub@gmail.com",
        "Phone": "1234567890",
        "TaxId": "123456789",
    }
    return RegisterSubscriberRequest.model_validate(example_data)


@pytest.mark.asyncio
async def test_statuses(
    service_channel_sandbox_provider: ServiceChannel,
):
    sub_id = 2014917243
    statuses_available = await service_channel_sandbox_provider.find_statuses(
        subscriber_id=sub_id,
    )
    assert statuses_available


@pytest.mark.asyncio
async def test_create_find_work_order(
    work_order_request,
    service_channel_sandbox_subscriber,
):
    work_order_data = work_order_request.model_copy(deep=True)
    work_order_data.call_date = work_order_data.call_date - datetime.timedelta(days=66)
    work_order_data.status = CreateWoStatus(
        Primary=PrimaryPascalCaseStatus.IN_PROGRESS,
    )

    # Create a work order
    resp: CreateWoResponse = (
        await service_channel_sandbox_subscriber._create_work_order(
            work_order=work_order_data
        )
    )
    assert resp, "Failed to create work order"
    assert resp.id, "Work order ID is missing"

    # Find the created work order by ID
    created_work_order = await service_channel_sandbox_subscriber.find_work_order(
        wo_id=resp.id
    )
    assert created_work_order
    assert created_work_order.id == resp.id
    assert created_work_order.status.primary == PrimaryStatus.IN_PROGRESS


@pytest.mark.skip(
    reason="ServiceChannel Sandbox is bugged and running this twice in a row results in overlapping "
    "exception on their end, despite that its the completely new WorkOrder created.."
)
@pytest.mark.asyncio
async def test_create_update_work_activity(
    work_order_request,
    service_channel_sandbox_subscriber,
    service_channel_sandbox_provider,
):
    work_order_data = work_order_request.model_copy(deep=True)
    work_order_data.call_date = work_order_data.call_date - datetime.timedelta(days=3)

    # use utc-4 tz
    work_order_data.call_date = work_order_data.call_date.astimezone(
        tz=datetime.timezone(datetime.timedelta(hours=-4))
    )

    work_order_data.status = CreateWoStatus(
        Primary=PrimaryPascalCaseStatus.IN_PROGRESS,
    )

    # Create a work order
    resp: CreateWoResponse = (
        await service_channel_sandbox_subscriber._create_work_order(
            work_order=work_order_data
        )
    )
    assert resp, "Failed to create work order"
    assert resp.id, "Work order ID is missing"

    # Find the created work order by ID
    created_work_order = await service_channel_sandbox_provider.find_work_order(
        wo_id=resp.id
    )
    assert created_work_order
    assert created_work_order.id == resp.id
    assert created_work_order.status.primary == PrimaryStatus.IN_PROGRESS
    assert created_work_order.has_work_activity is False

    start_work = (
        created_work_order.call_date_dto + datetime.timedelta(hours=8)
    ).astimezone(tz=datetime.timezone.utc)
    end_work = (
        created_work_order.call_date_dto + datetime.timedelta(hours=10)
    ).astimezone(tz=datetime.timezone.utc)

    start_work = start_work.astimezone(
        tz=datetime.timezone(datetime.timedelta(hours=-4))
    )
    end_work = end_work.astimezone(tz=datetime.timezone(datetime.timedelta(hours=-4)))

    work_activity = CreateWorkActivityAction.create(
        check_in_date=start_work,
        check_out_date=end_work,
    )
    work_activity_response = (
        await service_channel_sandbox_provider.create_work_acitivity(
            work_order_id=created_work_order.id, work_activity=work_activity
        )
    )

    assert work_activity_response

    # Check if the work activity was created successfully
    found_work_activities = await service_channel_sandbox_provider.find_work_activities(
        work_order_id=created_work_order.id,
    )
    assert found_work_activities
    assert len(found_work_activities) == 1

    activity = found_work_activities[0]
    assert activity.work_order_id == created_work_order.id
    assert activity.id == work_activity_response.id

    # NOTE: ServiceChannel sandbox is bugged and returns the wrong time zone
    # assert activity.time_in == start_work, f"Check-in time does not match {activity.time_in} != {start_work}"
    # assert activity.time_out == end_work, f"Check-out time does not match {activity.time_out} != {end_work}"


@pytest.mark.asyncio
async def test_universal_check_in(
    work_order_request,
    service_channel_sandbox_subscriber,
    service_channel_sandbox_provider,
):
    wo = work_order_request.model_copy(deep=True)
    wo.call_date = datetime.datetime.now(tz=datetime.timezone.utc) - datetime.timedelta(
        days=2
    )
    resp: CreateWoResponse = (
        await service_channel_sandbox_subscriber._create_work_order(work_order=wo)
    )
    assert resp

    created_work_order = await service_channel_sandbox_provider.find_work_order(
        wo_id=resp.id
    )
    assert created_work_order
    assert created_work_order.id == resp.id

    # Create a check-in
    check_in_time = wo.call_date + datetime.timedelta(hours=4)
    check_in_data = {
        "WorkTypeId": 1,
        "UserId": 1544987,
        "TechsCount": 1,
        "CheckInTime": check_in_time.isoformat(),
    }
    check_in_req = UniversalCheckInAction.model_validate(check_in_data)
    check_in_response = await service_channel_sandbox_provider.check_in(
        check_in_request=check_in_req,
        work_order_id=resp.id,
    )
    assert check_in_response
    mechanic_id = check_in_response.mechanic_id

    # Re-fetch the work order id to check if work activity got created
    # and status has changed from 'OPEN'
    updated_work_order = await service_channel_sandbox_provider.find_work_order(
        wo_id=resp.id
    )
    assert updated_work_order
    assert updated_work_order.id == resp.id
    assert updated_work_order.status.status.lower() != "open"
    assert updated_work_order.has_work_activity

    work_activities = await service_channel_sandbox_provider.find_work_activities(
        work_order_id=resp.id,
    )
    assert len(work_activities) == 1
    activity = work_activities[0]
    assert activity.work_order_id == resp.id
    assert activity.resolution_code == "ON SITE"
    assert activity.techs_count == 1
    assert activity.user.id == 1544987

    # Create check-out request
    check_out_time = wo.call_date + datetime.timedelta(hours=6)
    check_out_data = {
        "WorkTypeId": 1,
        "UserId": 1544987,
        "PrimaryStatus": "NoStatusChange",
        "ExtendedStatus": "",
        "ActionStatus": "Complete",
        "Resolution": "Job Done",
        "CheckOutTime": check_out_time.isoformat(),
    }
    check_out_req: UniversalCheckOutAction = UniversalCheckOutAction.model_validate(
        check_out_data
    )

    check_out_response = await service_channel_sandbox_provider.check_out(
        check_out_request=check_out_req, work_order_id=resp.id
    )
    assert check_out_response
    assert check_out_response.mechanic_id == mechanic_id

    work_activities = await service_channel_sandbox_provider.find_work_activities(
        work_order_id=resp.id,
    )
    assert len(work_activities) == 1
    activity = work_activities[0]
    assert activity.work_order_id == resp.id
    assert activity.time_out is not None

    # This is commented out because of the bug in the ServiceChannel sandbox - they process the dates incorrectly..
    # assert activity.time_out == check_out_time
    # assert activity.time_in == check_in_time

    # Now update the WorkOrderStatus
    primary = PrimaryStatus.IN_PROGRESS
    update_resp = await service_channel_sandbox_provider.update_work_order_status(
        work_order_id=resp.id,
        status=UpdateWoStatusAction.of(
            primary=primary,
            extended=ExtendedStatus.DISPATCH_CONFIRMED,
        ),
    )
    assert update_resp.id

    # Re-fetch and check status
    updated_work_order = await service_channel_sandbox_provider.find_work_order(
        wo_id=resp.id
    )

    assert updated_work_order.status.primary == primary
