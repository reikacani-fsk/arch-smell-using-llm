# Refactoring of the architectural smells of rkacani/bookstore

Broke the Billing↔Orders cycle by moving CheckoutService into Billing, and made Notifications dependency-free by inverting its dependency on Catalog: Notifications owns a new IRecommendations interface, and RecommendationBlock moved to Catalog, where it implements it. Consolidated the duplicated discounted-total calculation of CartService and OrderService into one Orders class, PriceQuote. Replaced the generic PartnerApi.Handle(string, object) with typed ExportOrders/ImportOrder/CancelOrder methods. Extracted the return and pickup-point features of Shipping into their own namespaces. Moved the order, invoice, shipping and newsletter admin commands out of Bookstore.Admin into per-area sub-namespaces. The dependency graph goes from 25 dependencies over 9 namespaces (average degree 5.56) to 28 over 15 (3.73), with no cycles.

## 1. Dense Structure in <All namespaces included> (<All projects included>): fixed

**Designite:** The tool detected the smell because all the analyzed components exhibit excessive and dense dependencies among themselves. Average degree = 5'56  All the dependencies among components: from: Bookstore.Admin' to: Bookstore.Catalog' from: Bookstore.Admin' to: Bookstore.Customers' from: Bookstore.Admin' to: Bookstore.Billing' from: Bookstore.Admin' to: Bookstore.Notifications' from: Bookstore.Admin' to: Bookstore.Orders' from: Bookstore.Admin' to: Bookstore.Shipping' from: Bookstore.Billing' to: Bookstore.Orders' from: Bookstore.Customers' to: Bookstore.Notifications' from: Bookstore.Integration' to: Bookstore.Orders' from: Bookstore.Notifications' to: Bookstore.Catalog' from: Bookstore.Orders' to: Bookstore.Catalog' from: Bookstore.Orders' to: Bookstore.Customers' from: Bookstore.Orders' to: Bookstore.Billing' from: Bookstore.Orders' to: Bookstore.Notifications' from: Bookstore.Reporting' to: Bookstore.Admin' from: Bookstore.Reporting' to: Bookstore.Catalog' from: Bookstore.Reporting' to: Bookstore.Customers' from: Bookstore.Reporting' to: Bookstore.Notifications' from: Bookstore.Reporting' to: Bookstore.Orders' from: Bookstore.Reporting' to: Bookstore.Integration' from: Bookstore.Reporting' to: Bookstore.Billing' from: Bookstore.Reporting' to: Bookstore.Shipping' from: Bookstore.Shipping' to: Bookstore.Customers' from: Bookstore.Shipping' to: Bookstore.Orders' from: Bookstore.Shipping' to: Bookstore.Notifications.

**Refactorings:** Move Class; Invert Dependency; Extract Component; Split Component

- Moved Bookstore.Orders.CheckoutService to Bookstore.Billing.CheckoutService (removes Orders -> Billing)
- Added interface Bookstore.Notifications.IRecommendations; EmailSender.Recommendations is now typed with it; moved RecommendationBlock to Bookstore.Catalog, where it implements the interface (Notifications -> Catalog is replaced by Catalog -> Notifications)
- Moved ReturnDesk/ReturnRequest to Bookstore.Shipping.Returns and PickupPoint/PickupPointDirectory to Bookstore.Shipping.PickupPoints (new namespaces without dependencies)
- Moved the order, invoice, shipping and newsletter admin commands into Bookstore.Admin.Orders/.Billing/.Shipping/.Notifications

**Rationale:** Edges after the changes: Admin->{Catalog,Customers}; Admin.Billing->{Admin,Billing}; Admin.Notifications->{Admin,Notifications}; Admin.Orders->{Admin,Orders}; Admin.Shipping->{Admin,Shipping}; Billing->Orders; Catalog->Notifications; Customers->Notifications; Integration->Orders; Orders->{Catalog,Customers,Notifications}; Reporting->8 namespaces; Shipping->{Customers,Orders,Notifications}. That is |E|=28 and |V|=15, so the average degree is 3.73 < 5. The graph is now layered (Notifications at the bottom, Reporting and the admin command namespaces at the top) and has no cycles. Behaviour is unchanged; only namespaces and type references changed.

## 2. God Component in Bookstore.Admin (Bookstore): fixed

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 32

**Refactorings:** Split Component

- Moved ListOrders/ShowOrder/CancelOrder/ReopenOrder/CountOrders commands to src/Bookstore/Admin/Orders/OrderCommands.cs (namespace Bookstore.Admin.Orders)
- Moved ListInvoices/ShowInvoice/CountInvoices commands to Bookstore.Admin.Billing
- Moved ShipOrder/TrackShipment/ListShipments/CountShipments commands to Bookstore.Admin.Shipping
- Moved SendNewsletter/PreviewNewsletter/ShowOutbox commands to Bookstore.Admin.Notifications

**Rationale:** Bookstore.Admin now has 17 types (AdminCommand, AdminConsole, catalog and customer commands), well under 30, and is still one cohesive group through AdminCommand. Each new namespace holds the admin commands of one business area (at most 5 types, so Feature Concentration cannot apply; Admin.Orders has 5 public Run methods, so it is not ambiguous). It depends only on Bookstore.Admin and its own domain namespace, and its instability is 1.0, so it creates no unstable dependency. The catalog and customer commands stay in Admin because, as separate namespaces of 8 and 7 unconnected classes, they would cause Feature Concentration. Command names and behaviour are unchanged.

## 3. Cyclic Dependency in Bookstore.Billing (Bookstore): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: Bookstore.Billing' Bookstore.Orders

**Refactorings:** Move Class

- Moved CheckoutService from Bookstore.Orders to Bookstore.Billing (src/Bookstore/Billing/CheckoutService.cs); its code is unchanged

**Rationale:** Orders depended on Billing only because CheckoutService created the invoice at checkout. Checkout invoicing is a billing responsibility, like PaymentService, so in Billing it uses Orders as Billing already does. The Orders -> Billing dependency is gone; only Billing -> Orders remains, so the cycle is broken. Billing's instability is 4/8 = 0.5 and Orders' is about 0.23, so the remaining dependency points to the more stable namespace.

## 4. Unstable Dependency in Bookstore.Customers (Bookstore): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): Bookstore.Notifications

**Refactorings:** Invert Dependency; Move Class

- Added Bookstore.Notifications.IRecommendations with string Render(int count)
- Changed EmailSender.Recommendations from RecommendationBlock? to IRecommendations?
- Moved RecommendationBlock to Bookstore.Catalog; it implements IRecommendations, with the same Render logic

**Rationale:** Notifications was less stable than Customers only because of its outgoing dependency on Catalog through RecommendationBlock. Notifications now owns the abstraction that EmailSender needs, and Catalog provides the implementation. Notifications has Ce = 0 and therefore I = 0, so Customers (0.08), Orders, Shipping and Catalog (about 0.08) all depend on a namespace at least as stable as themselves. The mail footer is rendered exactly as before.

## 5. Ambiguous Interface in Bookstore.Integration (Bookstore): fixed

**Designite:** The tool detected the smell in this component because the component provides only a single' general entry-point via the following class: PartnerApi

**Refactorings:** Make Interface Explicit

- Replaced PartnerApi.Handle(string command, object payload) with public ExportOrders(), ImportOrder(PartnerOrder) and CancelOrder(int); each logs its response as Handle did
- Renamed the former private helpers to BuildExport/Import/Cancel and added a private Log helper
- Updated PartnerReport.Summarize to call _partners.ExportOrders()

**Rationale:** Integration no longer exposes a single generic command-string/object entry point: it now has three typed public operations, so clients can see its services and the payload cast is gone. The three partner operations behave as before, including response logging. The only caller was updated. The unknown-command response is gone because no command string can be mistyped any more.

## 6. Scattered Functionality in Bookstore.Orders (Bookstore): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: Bookstore.Catalog' Bookstore.Customers

**Refactorings:** Consolidate Duplicate Logic

- Added Bookstore.Orders.PriceQuote.DiscountedTotal(customerId, lines, PriceList, LoyaltyProgram), which holds the price*quantity sum, the loyalty discount and the rounding
- CartService.PreviewTotal and OrderService.QuoteFor now delegate to PriceQuote.DiscountedTotal

**Rationale:** Both methods duplicated the same discounted-quote calculation, each calling both Catalog (PriceList.PriceOf) and Customers (LoyaltyProgram.DiscountFor). The concern is now implemented once, so only one method of Orders calls that pair of namespaces. The public signatures and the arithmetic (same rounding) are unchanged.

## 7. Unstable Dependency in Bookstore.Orders (Bookstore): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): Bookstore.Billing

**Refactorings:** Move Class

- Moved CheckoutService from Bookstore.Orders to Bookstore.Billing (same change as for smell 3)

**Rationale:** CheckoutService's use of Invoice and InvoiceService was the only dependency of Orders on Billing. After the move Orders no longer depends on Billing at all. Its remaining dependencies are Catalog (about 0.08), Customers (about 0.08) and Notifications (0), all more stable than Orders (about 0.23).

## 8. Feature Concentration in Bookstore.Shipping (Bookstore): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AddressLookup' ShipmentService' ShippingNotifier' Carrier' Shipment' GiftWrap]' [PickupPoint' PickupPointDirectory]' [ReturnDesk' ReturnRequest]. LCC (Lack of Component Cohesion) = 0'3

**Refactorings:** Extract Component

- Moved ReturnDesk and ReturnRequest to the new namespace Bookstore.Shipping.Returns (src/Bookstore/Shipping/Returns)
- Moved PickupPoint and PickupPointDirectory to the new namespace Bookstore.Shipping.PickupPoints (src/Bookstore/Shipping/PickupPoints)

**Rationale:** Returns and pickup points were independent features that used none of the shipment classes. Each is now its own cohesive namespace of two connected types, with no dependencies, so the graph gets no new edges. Bookstore.Shipping keeps AddressLookup, Carrier, GiftWrap, Shipment, ShipmentService and ShippingNotifier, which form a single group, so its LCC is 0. The classes are unchanged apart from their namespace; they had no other users.

## New smells

