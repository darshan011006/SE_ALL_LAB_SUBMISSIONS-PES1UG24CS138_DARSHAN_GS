# Use-Case Flow Specification

## Use Case: Process Emergency Blood Request

**Use Case ID:** UC-001
**Primary Actor:** Emergency Requester
**Supporting Actors:** Blood Bank Manager, Donor, SMS Service

### Description

This use case describes how the system processes an emergency blood request by checking the real-time inventory, allocating compatible blood units when available, and matching and notifying eligible nearby donors when sufficient inventory is unavailable.

---

## Preconditions

1. The Emergency Requester has access to the system.
2. The blood bank inventory is available and contains updated information about blood units.
3. Donor information, including blood group and location, is available in the system.
4. The SMS notification service is available.

---

## Postconditions

### Success Postcondition

* Compatible blood units are allocated to the emergency request, or eligible nearby donors are notified when sufficient inventory is unavailable.
* The emergency request status is updated in the system.

### Failure Postcondition

* The request is recorded, but no blood allocation or donor notification is completed if required information or system services are unavailable.

---

## Main Success Scenario

1. The Emergency Requester submits an emergency blood request.
2. The system validates the request details, including the required blood group, component, quantity, and location.
3. The system creates the emergency request and assigns a unique request ID.
4. The system checks the real-time blood bank inventory for compatible blood units.
5. The system confirms that sufficient compatible blood units are available.
6. The system allocates the required compatible blood units to the emergency request.
7. The system updates the inventory to reflect the allocated blood units.
8. The system updates the emergency request status as fulfilled.
9. The system confirms successful processing of the emergency blood request to the Emergency Requester.

---

## Alternate Flow: Insufficient Blood Inventory

**Condition:** At Step 5, sufficient compatible blood units are not available in the inventory.

1. The system identifies eligible donors with compatible blood groups.
2. The system filters donors located within a 10 km radius of the emergency request.
3. The system sends emergency SMS alerts to the matched eligible donors.
4. The system records the donor notifications.
5. The emergency request status is updated as **Donor Notification Sent**.
6. The system informs the Emergency Requester that compatible donors have been notified.
