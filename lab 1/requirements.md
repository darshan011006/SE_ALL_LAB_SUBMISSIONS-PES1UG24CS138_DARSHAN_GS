# Blood Bank Inventory & Emergency Donor Matcher

## Functional Requirements

### FR-001 — Real-Time Inventory Monitoring

**ID:** FR-001
**Type:** Functional Requirement
**Priority:** High

**Description:**
The system shall maintain and display real-time information about available blood units, including blood group, component type, quantity, and expiry date.

**Acceptance Criteria:**

* The Blood Bank Manager can view the current inventory at any time.
* Every blood unit displays its blood group, component type, quantity, and expiry date.
* Inventory information is updated immediately when blood units are added or allocated.

**Rationale:**
Real-time inventory information is required to accurately determine whether an emergency blood request can be fulfilled.

---

### FR-002 — Emergency Blood Request

**ID:** FR-002
**Type:** Functional Requirement
**Priority:** High

**Description:**
The system shall allow an Emergency Requester to submit an emergency blood request by specifying the required blood group, blood component, quantity, location, and emergency status.

**Acceptance Criteria:**

* The system accepts all required request details.
* The request is successfully stored with a unique request ID.
* The request is marked as an emergency when the emergency flag is enabled.

**Rationale:**
A structured emergency request enables the blood bank to respond quickly and accurately.

---

### FR-003 — Blood Inventory Matching and Allocation

**ID:** FR-003
**Type:** Functional Requirement
**Priority:** High

**Description:**
The system shall cross-reference emergency blood requests with the real-time inventory and allocate compatible available blood units when sufficient stock exists.

**Acceptance Criteria:**

* The system checks blood group and component compatibility.
* Available compatible units are allocated to the request.
* The allocated units cannot be allocated to another request simultaneously.

**Rationale:**
This ensures that emergency requests are fulfilled accurately while preventing duplicate allocation of the same blood units.

---

### FR-004 — Emergency Donor Matching

**ID:** FR-004
**Type:** Functional Requirement
**Priority:** High

**Description:**
When sufficient compatible blood inventory is unavailable, the system shall identify eligible and compatible donors located within a 10 km radius of the emergency request.

**Acceptance Criteria:**

* Only compatible blood group donors are selected.
* Only eligible donors within a 10 km radius are selected.
* Donors outside the defined radius are not selected.

**Rationale:**
Nearby compatible donors can provide blood quickly during critical shortages.

---

### FR-005 — Emergency Donor Notification

**ID:** FR-005
**Type:** Functional Requirement
**Priority:** High

**Description:**
The system shall send SMS alerts to matched compatible donors when an emergency blood shortage is detected.

**Acceptance Criteria:**

* Compatible matched donors receive the emergency alert.
* Alerts are sent within 30 seconds of the emergency being triggered.
* Incompatible donors do not receive the alert.

**Rationale:**
Rapid notification of eligible donors increases the possibility of fulfilling critical emergency blood requirements.

---

## Non-Functional Requirements

### NFR-001 — Performance

**ID:** NFR-001
**Type:** Performance
**Priority:** High

**Description:**
The system shall send emergency donor notifications to compatible donors within 30 seconds of an emergency shortage being identified.

**Acceptance Criteria:**

* Under simulated peak load, compatible donors receive notifications within 30 seconds.
* System performance testing confirms that the notification target is consistently achieved.

**Rationale:**
In medical emergencies, delays in notifying donors may directly affect the availability of critical blood.

---

### NFR-002 — Data Consistency and Security

**ID:** NFR-002
**Type:** Security & Reliability
**Priority:** High

**Description:**
The inventory ledger shall maintain strict transactional consistency and prevent simultaneous allocation of the same blood unit to multiple emergency requests.

**Acceptance Criteria:**

* A blood unit cannot be successfully allocated to more than one active request.
* Concurrent allocation attempts are handled without creating duplicate allocations.
* Unauthorized users cannot modify inventory or emergency request data.

**Rationale:**
Maintaining accurate inventory and protecting sensitive information are essential for reliable and safe blood bank operations.
