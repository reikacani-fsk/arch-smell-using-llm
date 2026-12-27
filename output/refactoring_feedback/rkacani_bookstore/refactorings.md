# Refactoring of the architectural smells of rkacani/bookstore

Broke the Billing↔Orders cycle by inverting CheckoutService's dependency through a new Orders-owned IInvoiceIssuer interface that InvoiceService implements. Made Notifications dependency-free by moving RecommendationBlock into Catalog behind a Notifications-owned IRecommendations interface, so Customers now depends on a more stable component. Replaced PartnerApi's generic Handle(string, object) with typed ExportOrders/ImportOrder/CancelOrder methods, and consolidated the duplicated discounted-total calculation of CartService and OrderService into an internal Orders.OrderQuote. Extracted the independent pickup-point and returns features of Shipping into Bookstore.Shipping.PickupPoints and Bookstore.Shipping.Returns, and moved the invoice, newsletter, order and shipping admin commands into per-area sub-namespaces of Bookstore.Admin (17 types left). The resulting graph has 15 components and 28 dependencies (average degree 3.73), no cycles, and no new unstable dependencies, incohesive or ambiguous components.

## 1. Dense Structure in <All namespaces included> (<All projects included>): fixed

**Designite:** The tool detected the smell because all the analyzed components exhibit excessive and dense dependencies among themselves. Average degree = 5'56  All the dependencies among components: from: Bookstore.Admin' to: Bookstore.Catalog' from: Bookstore.Admin' to: Bookstore.Customers' from: Bookstore.Admin' to: Bookstore.Billing' from: Bookstore.Admin' to: Bookstore.Notifications' from: Bookstore.Admin' to: Bookstore.Orders' from: Bookstore.Admin' to: Bookstore.Shipping' from: Bookstore.Billing' to: Bookstore.Orders' from: Bookstore.Customers' to: Bookstore.Notifications' from: Bookstore.Integration' to: Bookstore.Orders' from: Bookstore.Notifications' to: Bookstore.Catalog' from: Bookstore.Orders' to: Bookstore.Catalog' from: Bookstore.Orders' to: Bookstore.Customers' from: Bookstore.Orders' to: Bookstore.Billing' from: Bookstore.Orders' to: Bookstore.Notifications' from: Bookstore.Reporting' to: Bookstore.Admin' from: Bookstore.Reporting' to: Bookstore.Catalog' from: Bookstore.Reporting' to: Bookstore.Customers' from: Bookstore.Reporting' to: Bookstore.Notifications' from: Bookstore.Reporting' to: Bookstore.Orders' from: Bookstore.Reporting' to: Bookstore.Integration' from: Bookstore.Reporting' to: Bookstore.Billing' from: Bookstore.Reporting' to: Bookstore.Shipping' from: Bookstore.Shipping' to: Bookstore.Customers' from: Bookstore.Shipping' to: Bookstore.Orders' from: Bookstore.Shipping' to: Bookstore.Notifications.

**Refactorings:** Invert Dependency; Extract Component; Split Component

- Removed Orders→Billing by making CheckoutService depend on the new Bookstore.Orders.IInvoiceIssuer, implemented explicitly by Bookstore.Billing.InvoiceService
- Moved RecommendationBlock from Notifications to Catalog behind the new Bookstore.Notifications.IRecommendations (edge Notifications→Catalog replaced by Catalog→Notifications)
- Extracted PickupPoint/PickupPointDirectory into Bookstore.Shipping.PickupPoints and ReturnDesk/ReturnRequest into Bookstore.Shipping.Returns (components without dependencies)
- Split Admin: invoice, newsletter, order and shipping commands moved to Bookstore.Admin.Billing/.Newsletter/.Orders/.Shipping

**Rationale:** Before: 9 components, 25 edges, degree 5.56. After: 15 components (Admin, Admin.Billing, Admin.Newsletter, Admin.Orders, Admin.Shipping, Billing, Catalog, Customers, Integration, Notifications, Orders, Reporting, Shipping, Shipping.PickupPoints, Shipping.Returns) and 28 edges: Admin→Catalog,Customers; each Admin sub-namespace→Admin plus its domain (8); Billing→Orders; Catalog→Notifications; Customers→Notifications; Integration→Orders; Orders→Catalog,Customers,Notifications; Reporting→8; Shipping→Customers,Orders,Notifications. Average degree 2·28/15 = 3.73 ≤ 5. The structure is now layered (Notifications at the bottom, then Catalog/Customers, Orders, Billing/Shipping/Integration, Admin, Reporting) with no cycle.

## 2. God Component in Bookstore.Admin (Bookstore): fixed

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 32

**Refactorings:** Split Component

- Moved ListInvoicesCommand, ShowInvoiceCommand, CountInvoicesCommand to Bookstore.Admin.Billing (Admin/Billing/InvoiceCommands.cs)
- Moved SendNewsletterCommand, PreviewNewsletterCommand, ShowOutboxCommand to Bookstore.Admin.Newsletter (Admin/Newsletter/NewsletterCommands.cs)
- Moved ListOrdersCommand, ShowOrderCommand, CancelOrderCommand, ReopenOrderCommand, CountOrdersCommand to Bookstore.Admin.Orders (Admin/Orders/OrderCommands.cs)
- Moved ShipOrderCommand, TrackShipmentCommand, ListShipmentsCommand, CountShipmentsCommand to Bookstore.Admin.Shipping (Admin/Shipping/ShippingCommands.cs)

**Rationale:** Bookstore.Admin goes from 32 to 17 types: AdminCommand, AdminConsole, and the catalog and customer commands. All of them still form one group through AdminCommand. Each new sub-namespace administers one domain component, depends only on Admin (I=0.24) and that domain, and has 3–5 types, so it is not checked for Feature Concentration. It also declares one public Run per type, so it is not an Ambiguous Interface. The catalog commands (8) and customer commands (7) stay in Admin on purpose: in a namespace of their own those commands share no type, so each would be flagged for Feature Concentration. Command classes, names and behaviour are unchanged; only their namespaces changed.

## 3. Cyclic Dependency in Bookstore.Billing (Bookstore): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: Bookstore.Billing' Bookstore.Orders

**Refactorings:** Invert Dependency

- Added interface Bookstore.Orders.IInvoiceIssuer { string Issue(int orderId, decimal amount, IReadOnlyList<string> lines); }
- Bookstore.Billing.InvoiceService implements IInvoiceIssuer explicitly, delegating to CreateFor(...).Number
- Bookstore.Orders.CheckoutService takes and uses IInvoiceIssuer instead of InvoiceService/Invoice; removed its using Bookstore.Billing

**Rationale:** The cycle was closed by CheckoutService (Orders) using InvoiceService and Invoice (Billing). Now Orders owns the abstraction it needs and Billing implements it, so the only dependency left between the two is Billing→Orders. Checkout still creates the same invoice and returns its number. Callers that pass an InvoiceService still compile, because it implements the interface.

## 4. Unstable Dependency in Bookstore.Customers (Bookstore): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): Bookstore.Notifications

**Refactorings:** Move Class; Invert Dependency

- Added interface Bookstore.Notifications.IRecommendations { string Render(int count); }
- Changed EmailSender.Recommendations to type IRecommendations?
- Moved RecommendationBlock from Bookstore.Notifications to Bookstore.Catalog (Catalog/RecommendationBlock.cs), implementing IRecommendations

**Rationale:** Notifications was less stable (I=0.22) than Customers (0.08) only because of its dependency on Catalog through RecommendationBlock. RecommendationBlock queries the catalog, so it now lives in Catalog, and EmailSender sees it through an interface that Notifications owns. Notifications now depends on nothing (Ce=0, I=0), so Customers→Notifications points to a more stable component. Catalog becomes I=1/13≈0.08 and depends only on Notifications (0). Orders (≈0.23) still depends only on more stable components. The email footer is rendered exactly as before.

## 5. Ambiguous Interface in Bookstore.Integration (Bookstore): fixed

**Designite:** The tool detected the smell in this component because the component provides only a single' general entry-point via the following class: PartnerApi

**Refactorings:** Make Interface Explicit

- Replaced PartnerApi.Handle(string command, object payload) with public ExportOrders(), ImportOrder(PartnerOrder) and CancelOrder(int), each logging its response through a private Log method
- Renamed the former private implementations to BuildExport/Import/Cancel
- Updated the only caller, Reporting.PartnerReport, to call ExportOrders()

**Rationale:** The command-string/object-payload entry point is replaced by one typed public method per operation. Integration now declares three public methods, so its services are visible from its interface. Each operation behaves and logs as before; the 'unknown-command' failure can no longer occur because callers cannot name a non-existent operation.

## 6. Scattered Functionality in Bookstore.Orders (Bookstore): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: Bookstore.Catalog' Bookstore.Customers

**Refactorings:** Consolidate Duplicate Logic

- Added internal static class Bookstore.Orders.OrderQuote with DiscountedTotal(customerId, lines, PriceList, LoyaltyProgram)
- CartService.PreviewTotal and OrderService.QuoteFor now delegate to OrderQuote.DiscountedTotal (public signatures unchanged)

**Rationale:** Both methods repeated the same 'sum catalog prices, apply loyalty discount, round' logic, calling PriceList (Catalog) and LoyaltyProgram (Customers). This logic is now implemented once in OrderQuote, the only method in Orders that calls both components. PreviewTotal and QuoteFor call only into their own component. The calculation and the order of calls are identical, so results and exceptions are unchanged.

## 7. Unstable Dependency in Bookstore.Orders (Bookstore): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): Bookstore.Billing

**Refactorings:** Invert Dependency

- Same change as for smell 3: CheckoutService depends on the Orders-owned IInvoiceIssuer, implemented by Billing.InvoiceService

**Rationale:** Orders no longer depends on Billing at all. Its remaining dependencies are Catalog (≈0.08), Customers (≈0.08) and Notifications (0), all more stable than Orders (Ce 3, Ca 10, I≈0.23). Billing (I≈0.56) depends on the more stable Orders.

## 8. Feature Concentration in Bookstore.Shipping (Bookstore): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AddressLookup' ShipmentService' ShippingNotifier' Carrier' Shipment' GiftWrap]' [PickupPoint' PickupPointDirectory]' [ReturnDesk' ReturnRequest]. LCC (Lack of Component Cohesion) = 0'3

**Refactorings:** Extract Component

- Moved PickupPoint and PickupPointDirectory to the new namespace Bookstore.Shipping.PickupPoints (Shipping/PickupPoints/)
- Moved ReturnDesk and ReturnRequest to the new namespace Bookstore.Shipping.Returns (Shipping/Returns/)

**Rationale:** The two independent groups were separate features with no link to shipment handling. Each now forms a small cohesive component: the directory uses its pickup point, the desk uses its request. Neither depends on any other component, so no edges are added. Shipping keeps AddressLookup, Carrier, GiftWrap, Shipment, ShipmentService and ShippingNotifier, which form a single group (LCC 0). No code referenced the moved classes, so behaviour is unchanged.

## New smells

