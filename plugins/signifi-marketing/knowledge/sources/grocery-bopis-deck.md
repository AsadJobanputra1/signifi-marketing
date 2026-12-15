# Signifi | Grocery BOPIS deck (Parm Dhillon, Dec 2026)

Text and speaker notes extracted from `Signifi _ Grocery BOPIS.pptx`.

## Slide 1

Smart Solutions for BOPIS Automation
One platform integrates hardware, workflows and analytics to shorten pickup times and improve store efficiency.

**Notes:** L-shaped grocery pickup room concept. The larger installation places towers along two walls and leaves the centre open for customers, carts and delivery drivers. Confirm operating requirements for multiple terminals and heated holding.

## Slide 2
_Images: image2.png, image3.png_

01
Who we are
Signifi builds the equipment and software that retailers use to manage customer pickup and shared devices.

**Notes:** Introduce Signifi and its role in grocery pickup and shared device management.

## Slide 3
_Images: image4.png_

Who is Signifi?
03
Signifi designs, manufactures and supports self-service technology for customers worldwide.
Canadian headquarters
Based in Mississauga, Ontario, Signifi has more than 20 years of experience and a predominantly Canadian workforce.
In-house development
Our engineers design the hardware and software. Our manufacturing team builds the equipment.
Automation solutions
We build smart lockers and vending systems for order pickup, automated retail and IT asset management.
Proprietary technology
SignifiVISION gives teams a central place to manage equipment, review activity and integrate business systems.
Global reach
We coordinate international installations and work with service partners who provide access to more than 9,000 technicians.
Canadian service network
Our 54 Canadian service depots support on-site repairs. Service plans can include 24/7 support and remote diagnostics.

**Notes:** Notes Ask which responsibilities the retailer wants Signifi to manage. Sources Signifi Signifi partnership presentation, slide 2.

## Slide 4
_Images: image5.png_

Why Signifi for grocers?
04
In-house software development
Our team develops SignifiVISION in-house. It links each bag to the order so a single pickup code can open doors across multiple temperature zones.
In-house hardware engineering
Our engineers design the locker hardware in-house. They size ambient, chilled and frozen sections for each store and can add rear loading for staff.
Deployment and ongoing support
Signifi manages site planning, logistics and installation. After launch, our support team monitors equipment and coordinates on-site service.
Security and accountability
Role-based access controls who can collect an order or borrow a device. Transaction records let managers trace each pickup and return.

**Notes:** Notes Discuss how store operations and IT share responsibility for the rollout. Sources Signifi Signifi partnership presentation, slide 3.

## Slide 5
_Images: image6.png, image7.png, image8.png, image9.png_

Growing customer base
05
Loblaws

**Notes:** Customer examples from the Signifi portfolio. My-IUD logo from the My-IUD Smart Locker promotional video, closing frame. Operative IQ logo from operativeiq.com.

## Slide 6
_Images: image10.png_

Deployment and support
06
Cloud services
SignifiVISION reports activity and sends real-time alerts.
Teams can group kiosks by location and use heat maps to compare activity.
Merchandisers manage product placement with digital planograms.
Global service network
Our partners provide access to more than 9,000 technicians.
Signifi coordinates logistics, installation and onboarding.
Service plans can include 24/7 monitoring and ticket management.
Remote and on-site support
Multilingual support teams diagnose problems remotely.
Specialists provide Level 2 and Level 3 technical support by phone.
When a repair requires a site visit, Signifi dispatches a technician.

**Notes:** Notes Confirm support hours and response targets for each location. Sources Signifi Signifi partnership presentation, slide 6.

## Slide 7
_Images: image11.png, image12.png_

Signifi locations in 2026
07

**Notes:** Notes Confirm service requirements for the regions under consideration. Sources Signifi Signifi partnership presentation, slide 5.

## Slide 8
_Images: image13.png, image14.png_

Signifi hardware solutions
Our product range covers customer pickup, self-service sales and access to shared equipment.
08
Modular pickup lockers
Combine different door sizes with ambient, refrigerated or frozen compartments. Staff can load from the front or rear, depending on the model.
Automated retail
Smart Companion displays products behind glass. Spark Touch XL lets shoppers browse merchandise on a 42-inch touchscreen.
High-density IT asset management
Powered lockers offer 64, 96 or 128 compartments for issuing, charging and returning shared handheld devices.

**Notes:** Notes Ask which equipment the store needs for shoppers and which it needs for staff. Sources Signifi Signifi Solutions Catalogue, slides 9, 11–12 and 14. Signifi Grocery Multi-Temperature, slides 4–5.

## Slide 9
_Images: image15.png, image16.png_

SignifiVISION software and integrations
Store teams and head office share one view of orders, equipment and activity across locations.
09
Store operations
Track orders across temperature zones, see who has each handheld and alert staff to late pickups or equipment issues.
Reporting across stores
Compare pickup times and locker use by temperature zone. Review scanner availability before planning the next shift.
System integration
APIs and webhooks exchange order and pickup updates. SignifiVISION Connect offers managed integration, including optional ServiceNow support.

**Notes:** Ask which order events should trigger notifications and which team handles exceptions. Confirm required data fields and ServiceNow workflows with IT. Source: Signifi Solutions Catalogue, slides 23–26.

## Slide 10
_Images: image17.png, image18.png_

How the store confirms a grocery order is ready
The grocer’s order system connects store handhelds, SignifiVISION and delivery partners.
1. Match the order
The store receives the order ID and time slot. A picker scans each item and groups bags by temperature.
2. Scan each bag
Staff scan bags into ambient, chilled or frozen compartments from the back. Each scan links a bag to the order.
3. Send the code
Once staff confirm the last bag, SignifiVISION updates the grocer’s system. It sends a code to the shopper or assigned driver.
10
4. Confirm pickup
The recipient scans the code and collects every bag. The system records pickup and releases the compartments for reuse.

**Notes:** Example integration workflow. The customer selects pickup or delivery online. The order system routes the basket to the store. The picker resolves substitutions before confirming the final bag count. For example, link cereal, milk and ice cream to three compartments under one order ID. If only two bags are loaded, hold the ready message and prompt staff to check the missing bag. For pickup, the grocer sends the location and code directly to the shopper. For delivery, the third-party logistics provider passes instructions to the assigned driver. If a code fails, a bag remains or the window expires, route the order to store staff for review. Agree on these rules and status updates during integration design.

## Slide 11
_Images: image19.png, image20.png_

02   Grocery pickup
How store teams can prepare orders early and give shoppers and couriers a faster pickup.

**Notes:** Illustrative store concept based on Signifi product references. The final layout depends on site requirements.

## Slide 12

From online checkout to grocery pickup
Shoppers choose pickup or delivery online. The store has to deliver on that choice during its busiest hours.
The shopper’s choice
The shopper selects a time and pickup location in the grocer’s app or website. For home delivery, the assigned driver needs the right store, order and collection instructions.
The store’s challenge
When a driver arrives, an associate may still need to gather bags from three storage areas. That trip can leave shoppers waiting and interrupt the next order.
One order record
Staff can load bags early from the back. The grocer sends pickup instructions when the full order is ready, then updates the same order record after collection.
12

**Notes:** Ask which channels carry the order status today. Who receives an update if an order is incomplete? Can the service desk see the same collection record as the delivery partner? Agree on which system owns each notification and how staff will resolve exceptions.

## Slide 13
_Images: image21.png, image22.png_

Grocery pickup from online order to collection
1. Customer orders online
The shopper selects groceries and chooses a pickup or delivery window.
2. Store receives the order
A picker opens the order on a handheld and checks the item list and substitution requests.
3. Pick and pack
Scan each item and pack bags by temperature zone.
4. Load the lockers
Scan each bag, load its assigned compartment and close the door.
5. Send the code
Once all bags are ready, send a pickup code to the shopper or assigned driver.
6. Collect the order
The shopper or driver scans the code and collects every bag. The system records pickup.
13

**Notes:** The customer chooses pickup or delivery at checkout. For delivery, the authorized third-party logistics (3PL) driver collects the order on the customer’s behalf. If an item is unavailable or a compartment is full, resolve the exception before sending the ready message. For a missed pickup or failed scan, staff check the order record and follow store policy. Confirm the store’s integration and driver notification process during the pilot. Source: Signifi proposed online order and locker pickup workflow. Illustrative images.

## Slide 14
_Images: image23.png, image24.png_

Grocery pickup by temperature zone
Signifi designs the locker hardware and software in-house. One pickup code links the bags across temperature zones.
Ambient
Pantry staples such as cereal and coffee go into a dry compartment.
Chilled
Staff load milk and fresh produce into a refrigerated compartment.
Frozen
A separate freezer compartment holds ice cream and other frozen items.
Heated option for prepared meals
Signifi and the grocer would validate holding temperatures and time limits before deployment.
14

**Notes:** Signifi Grocery Multi-Temperature, slide 4. Heated holding is an engineered option subject to technical validation. Concept rendering.

## Slide 15
_Images: image25.png, image26.png_

Through-wall grocery pickup
A dual-sided locker separates the staging room from the public pickup area.
Staff load from the back
An associate scans the order and places each bag in the assigned compartment from the staging room.
Customers or couriers collect in front
The shopper or authorized 3PL driver scans a pickup code to open the assigned doors.
Single-sided alternative
Where a wall opening is impractical, staff and shoppers can use the same side.
15

**Notes:** Illustrative pass-through concept. Signifi Grocery Multi-Temperature, slide 5. Confirm wall opening, utility connections and service clearances during site review.

## Slide 16
_Images: image27.png, image28.png_

One grocery order, two pickup options
The grocer sends pickup instructions only after staff confirm every bag is in place.
Customer pickup
The shopper receives the locker location and code in the grocer’s app or by text. One scan opens the compartments for the entire order.
Third-party logistics (3PL)
The delivery partner sends the assigned driver a code and directions. The driver scans, collects all bags and confirms pickup in the delivery app.
Store confirmation
The system updates the order record. If a bag remains or a code fails, staff check the order before closing it.
16

**Notes:** Illustrative customer pickup. Confirm the notification channel and the delivery partner integration for reassigned orders.

## Slide 17
_Images: image29.png_

Early loading makes room for more orders
Staff can prepare the first pickup window before the morning rush, within approved holding times.
Early morning
Group orders by pickup window. Staff can pick and load eligible items in batches while the store is quieter.
Before each pickup
Add time-sensitive items within the store’s food handling limits. Send the ready message only when every bag is in place.
As lockers empty
Assign released compartments to the next pickup window. Track chilled and frozen capacity separately so one full zone does not delay an order.
17

**Notes:** Illustrative staffing plan. Actual capacity depends on the order mix, dwell time and available compartments.

## Slide 18
_Images: image30.png_

What drivers gain from self-service pickup
A Canadian grocer reported that driver wait times fell by nearly half at its first pilot stores. Most orders were ready when drivers arrived.
Skip the counter
Once the order is ready, the driver goes straight to the lockers and scans a code. There’s no need to join the shopper queue or find an associate.
Collect the right bags
The code opens only the compartments for that order. Staff can separate frozen, chilled and ambient groceries and use heated compartments for hot meals.
More time for deliveries
If pickup takes 1 minute instead of 10, the driver saves 9 minutes. That extra time can help drivers stay on schedule or accept another trip when demand allows.
18

**Notes:** Canadian grocer pilot, May 21, 2026. https://www.loblaw.ca/en/pc-express-delivery-smart-lockers/ . The pilot reported nearly half the driver wait and most orders ready on arrival. It did not report an earnings increase or a change in ratings. The 10-minute to 1-minute example illustrates total pickup time, separate from this measured pilot result. A driver who saves 9 minutes on three pickups gets 27 minutes back. Extra paid trips depend on demand, travel time and dispatch. Ask drivers how often they need help finding an order. Track wrong-order complaints and on-time deliveries separately from customer pickup satisfaction. DoorDash merchant guidance recommends under two minutes of avoidable wait after the promised ready time. This is a restaurant benchmark, not a grocery outcome. https://merchants.doordash.com/en-ca/learning-center/avoidable-wait Separate collection queue: https://www.parcelpending.com/en-us/blog/streamlining-same-day-delivery-with-smart-lockers/ Heating and cooling options: https://www.signifi.com/blog/it-asset-management-what-is-smart-locker/ . Heated compartments are an option, not a reported feature of the grocery pilot.

## Slide 19
_Images: image31.png_

How store teams manage pickup capacity
A late order can occupy several compartments. Alerts help staff free up space for the next pickup window.
19
Store associates
Check which orders are overdue and contact the shopper or delivery partner. Follow store procedures for unclaimed items.
Operations leads
Set escalation rules for missed pickups and temperature alerts. Track how often staff need to intervene.
Network managers
Compare occupancy and pickup delays across stores before adding capacity. Identify which temperature zone fills first.

**Notes:** Notes Agree on alert ownership and thresholds with food operations. Temperature alerts depend on configuration. Sources Signifi Grocery Multi-Temperature, slides 4, 6 and 13. Signifi partnership presentation, slide 7.

## Slide 20
_Images: image32.png_

Signifi’s BOPIS track record in Canada
A national retailer reported these results in November 2026 after seven years of service across 800 locations.
1 million+
pickups by November 2026
~19%
year-over-year pickup growth
99%
uptime across the program
A national retail network
The program covers 500 dealer locations and 300 stores across other banners. Integration with Hybris connects online orders to lockers in more than 90 configurations.
Canadian grocery expansion
A Canadian grocer uses ambient, chilled and frozen lockers for a single order. The 2027 plan targets 10+ sites across Canada, with loading access and capacity tailored to each store.
20

**Notes:** Signifi national pickup program, November 2026. Year-over-year growth of 18.7% rounds to 19%. The 2027 Canadian grocery expansion is a plan.

## Slide 21
_Images: image33.png, image34.png_

03   HD ITAM
LOCKER
Charged handhelds for the next shift
Pickers collect a charged scanner before the first order and return it at the end of the shift.
Badge and asset scans link the handheld to the picker, so supervisors can follow up on missing devices.
64, 96 and 128 compartment options with USB-C or AC charging.
21

**Notes:** Source: Signifi partnership presentation, slide 10.

## Slide 22
_Images: image35.png, image36.png, image37.png, image38.png_

HD ITAM – Flexible Configurations
Scalable device management across the store network
64 compartments
96 compartments
128 compartments
USB-C or AC power  •  Asset-tag scanning  •  Standard UI  •  SignifiVISION
22

**Notes:** Source: Signifi partnership presentation, slide 11.

## Slide 23
_Images: image39.png_

Handheld checkout at the start of a shift
A picker can collect a charged handheld without waiting for a supervisor.
1. Sign in
Tap a staff badge at the reader to verify access.
2. Select a device
Choose a handheld for the picking assignment.
3. Collect it
Remove the scanner from its charging cradle and close the door.
4. Confirm checkout
Check the confirmation. The system links the device to the picker.
23

**Notes:** Illustrative workflow. Confirm the store’s authentication and exception procedures during the pilot.

## Slide 24
_Images: image40.png_

Handheld return at the end of a shift
The next shift needs a working scanner with enough charge to start picking.
1. Start the return
Sign in and choose the return option.
2. Scan the tag
Scan the asset barcode on the back of the handheld.
3. Verify the device
Check the match on screen and report any faults.
4. Return and charge
Dock the scanner, close the door and confirm the return.
24

**Notes:** Illustrative workflow. Confirm the store’s authentication and exception procedures during the pilot.

## Slide 25
_Images: image41.png_

How handheld lockers support each shift
Associates can collect a charged scanner while managers and IT track the device through its return.
Store associates
Pickers can start work without waiting for someone to issue a scanner. Measure the time from sign-in to the first pick.
Shift supervisors
Supervisors can see who has an overdue device and follow up before the next shift. Track how often a shift starts short of scanners.
Corporate IT
Compare utilisation and recurring faults across stores. Use downtime and repair records to decide where spare devices are needed.
25

**Notes:** Ask pickers how long they spend finding a scanner, supervisors how they locate overdue units and IT how they decide which devices need service. Source: HD ITAM, Delivering Value Across the Organization.

## Slide 26
_Images: image42.png_

HD ITAM – Proven Results at Scale
LOWE’S | Enterprise device management
500+
Locker deployments
21,758
Devices managed
Under 1%
Device loss rate
Operational benefits
•  Automated device collection and return
•  Secure access to charged handheld devices
•  Individual associate accountability
•  Centralized asset tracking
Benefits for grocery teams
•  Reduce device loss and replacement costs
•  Improve shift readiness
•  Standardize device management
•  Reduce manual administration
Track missing scanners, charged devices and time to first pick at each store.
26

**Notes:** A Canadian retail store piloted handheld collection, returns and charging. The figures on this slide refer to the Lowe’s enterprise program. See the Canadian retail pilot on source slide 8. Source: Signifi partnership presentation, slide 12.

## Slide 27
_Images: image43.png, image44.png_

04
Pilot planning
How would this work in one of your stores?
Choose a location, agree on measures with store operations and IT, and compare similar shifts before and after launch.

**Notes:** Agree on a store sponsor, an IT lead and a decision date before launch.

## Slide 28
_Images: image45.png_

A pilot for one grocery store
Choose a store where online shoppers and delivery drivers share a busy pickup area.
28
Store management
Compare similar shifts before and after launch. Track driver waits, orders ready on arrival, on-time deliveries and orders per labour hour.
Store teams and IT
Test a mixed-temperature order, a late driver and a failed scan. Verify that the shopper, store and delivery partner see the correct order status.
Regional leadership
Compare delivery ratings and complaints about late or missing items with the baseline. Use driver feedback and store results to decide where to expand.
Parm Dhillon, Senior Sales Director     pdhillon@signifi.com

**Notes:** Use the same post-pickup question before and after launch. Ask shoppers to rate ease of collection from 1 to 5. Report the percentage giving a 4 or 5 and the response count. Keep shopper pickup scores separate from delivery ratings. Compare similar days and time windows. For drivers, record arrival, promised ready time and collection where integration permits. Track the share of orders fully loaded before arrival and flag incomplete pickups for review.
