# Refactoring of the architectural smells of rkacani/bookstore

Split the 32-type Bookstore.Admin into a core (AdminCommand, AdminConsole) and seven per-feature command namespaces; the duplicated repository fields and constructors of the 8 book and 6 customer commands now live in the new base classes BookCommand and CustomerCommand. Moved CheckoutService from Orders to Billing to break the Billing↔Orders cycle and the unstable Orders→Billing dependency. Inverted Notifications→Catalog: Notifications now owns an IRecommendations interface, and RecommendationBlock moved to Catalog and implements it, so Notifications becomes the most stable component. Moved the repeated price-plus-loyalty-discount calculation into one place, Orders.OrderPricing.DiscountedTotal. Replaced PartnerApi.Handle(string, object) with typed public methods. Extracted the pickup-point and returns features out of Shipping. By my count from the using directives, the namespace graph goes from 25 dependencies over 9 namespaces (5.56) to 32 over 18 (3.56) and has no cycles; Designite was not re-run.

## 1. Dense Structure in <All namespaces included> (<All projects included>): fixed

**Designite:** The tool detected the smell because all the analyzed components exhibit excessive and dense dependencies among themselves. Average degree = 5'56  All the dependencies among components: from: Bookstore.Admin' to: Bookstore.Catalog' from: Bookstore.Admin' to: Bookstore.Customers' from: Bookstore.Admin' to: Bookstore.Billing' from: Bookstore.Admin' to: Bookstore.Notifications' from: Bookstore.Admin' to: Bookstore.Orders' from: Bookstore.Admin' to: Bookstore.Shipping' from: Bookstore.Billing' to: Bookstore.Orders' from: Bookstore.Customers' to: Bookstore.Notifications' from: Bookstore.Integration' to: Bookstore.Orders' from: Bookstore.Notifications' to: Bookstore.Catalog' from: Bookstore.Orders' to: Bookstore.Catalog' from: Bookstore.Orders' to: Bookstore.Customers' from: Bookstore.Orders' to: Bookstore.Billing' from: Bookstore.Orders' to: Bookstore.Notifications' from: Bookstore.Reporting' to: Bookstore.Admin' from: Bookstore.Reporting' to: Bookstore.Catalog' from: Bookstore.Reporting' to: Bookstore.Customers' from: Bookstore.Reporting' to: Bookstore.Notifications' from: Bookstore.Reporting' to: Bookstore.Orders' from: Bookstore.Reporting' to: Bookstore.Integration' from: Bookstore.Reporting' to: Bookstore.Billing' from: Bookstore.Reporting' to: Bookstore.Shipping' from: Bookstore.Shipping' to: Bookstore.Customers' from: Bookstore.Shipping' to: Bookstore.Orders' from: Bookstore.Shipping' to: Bookstore.Notifications.

**Refactorings:** Split Component; Move Class; Invert Dependency

- Removed Orders→Billing by moving CheckoutService to Bookstore.Billing
- Replaced Notifications→Catalog by Catalog→Notifications (IRecommendations interface in Notifications; RecommendationBlock moved to Catalog)
- Split Bookstore.Admin into the core Bookstore.Admin and Bookstore.Admin.{Catalog,Customers,Loyalty,Billing,Notifications,Orders,Shipping}; each depends only on Admin and on its one domain namespace
- Extracted Bookstore.Shipping.PickupPoints and Bookstore.Shipping.Returns (no dependencies)

**Rationale:** The broad Admin namespace that fanned out to 6 domains is now feature namespaces that each depend on 2 others (the core and one domain). The core Admin depends on nothing. One dependency (Orders→Billing) is removed, and one is reversed without adding to the count. By my count from the using directives, the graph now has 32 dependencies over 18 namespaces, an average degree of 3.56 (≤5), and no cycles. Behaviour is unchanged: the classes only changed namespace.

## 2. God Component in Bookstore.Admin (Bookstore): fixed

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 32

**Refactorings:** Split Component; Consolidate Duplicate Logic

- Kept AdminCommand and AdminConsole in Bookstore.Admin
- Moved the catalog commands to Bookstore.Admin.Catalog and introduced the abstract BookCommand base that holds the shared BookRepository (replacing 8 duplicated fields and constructors)
- Moved the 6 repository-based customer commands to Bookstore.Admin.Customers with a new abstract CustomerCommand base holding the CustomerRepository
- Moved AddLoyaltyPointsCommand (uses LoyaltyProgram, not the repository) to Bookstore.Admin.Loyalty
- Moved the invoice, newsletter, order and shipping commands to Bookstore.Admin.Billing, .Notifications, .Orders and .Shipping

**Rationale:** Admin went from 32 types to 2. The largest new namespace has 9 types. Every namespace with more than 5 types holds together through its base class (one group, so no Feature Concentration). The others have at most 5 types. Each new namespace has instability 1 and depends only on the stable core (I=0) and on one domain, so it creates no unstable dependency. Each command's Run method calls only one other namespace, so no Scattered Functionality. Public command classes, constructors, names and outputs are unchanged.

## 3. Cyclic Dependency in Bookstore.Billing (Bookstore): fixed

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: Bookstore.Billing' Bookstore.Orders

**Refactorings:** Move Class

- Moved Bookstore.Orders.CheckoutService to Bookstore.Billing.CheckoutService (same code and public signature)

**Rationale:** CheckoutService was the only Orders type that used Billing (InvoiceService, Invoice). Checkout creates the invoice, which is billing work, and Billing already depended on Orders. Now only Billing→Orders remains, so the cycle is gone.

## 4. Unstable Dependency in Bookstore.Customers (Bookstore): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): Bookstore.Notifications

**Refactorings:** Invert Dependency; Move Class

- Added the interface Bookstore.Notifications.IRecommendations { string Render(int count); }
- Changed the type of EmailSender.Recommendations from RecommendationBlock to IRecommendations
- Moved RecommendationBlock to Bookstore.Catalog; it implements IRecommendations

**Rationale:** Notifications was less stable (0.22) than Customers (0.08) only because of its dependency on Catalog. Notifications now depends on no other namespace (I=0), so Customers (about 0.07) → Notifications is no longer an unstable dependency. Catalog (about 0.07) → Notifications (0) is not one either. Assigning a RecommendationBlock still works, and the e-mail footer is rendered exactly as before.

## 5. Ambiguous Interface in Bookstore.Integration (Bookstore): fixed

**Designite:** The tool detected the smell in this component because the component provides only a single' general entry-point via the following class: PartnerApi

**Refactorings:** Make Interface Explicit

- Replaced PartnerApi.Handle(string command, object payload) with public ExportOrders(), ImportOrder(PartnerOrder) and CancelOrder(int), each still adding its response to the log
- Updated PartnerReport to call ExportOrders()

**Rationale:** The namespace now offers one typed public method per operation instead of a command string plus an object payload, so it has more than one public method and the smell no longer applies. Each operation's logic and logging is the same as before. The unknown-command failure path disappears because a wrong command can no longer be expressed. Code outside the repo that calls Handle must switch to the typed methods.

## 6. Scattered Functionality in Bookstore.Orders (Bookstore): fixed

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: Bookstore.Catalog' Bookstore.Customers

**Refactorings:** Consolidate Duplicate Logic

- Added internal static class Bookstore.Orders.OrderPricing with DiscountedTotal(lines, customerId, PriceList, LoyaltyProgram)
- CartService.PreviewTotal and OrderService.QuoteFor now delegate to OrderPricing.DiscountedTotal

**Rationale:** The two methods duplicated the same concern: pricing the lines from the catalog and applying the loyalty discount. It is now implemented once. Only DiscountedTotal calls both Catalog and Customers. The two original methods call only their own namespace, so no two methods share that set of called namespaces. The arithmetic and rounding are the same, so the results are unchanged.

## 7. Unstable Dependency in Bookstore.Orders (Bookstore): fixed

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): Bookstore.Billing

**Refactorings:** Move Class

- Moved CheckoutService from Bookstore.Orders to Bookstore.Billing

**Rationale:** Orders no longer depends on Billing at all. The remaining dependency is Billing (about 0.5) → Orders (about 0.23), which points to the more stable namespace.

## 8. Feature Concentration in Bookstore.Shipping (Bookstore): fixed

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AddressLookup' ShipmentService' ShippingNotifier' Carrier' Shipment' GiftWrap]' [PickupPoint' PickupPointDirectory]' [ReturnDesk' ReturnRequest]. LCC (Lack of Component Cohesion) = 0'3

**Refactorings:** Extract Component

- Moved PickupPoint and PickupPointDirectory to the new namespace Bookstore.Shipping.PickupPoints
- Moved ReturnDesk and ReturnRequest to the new namespace Bookstore.Shipping.Returns

**Rationale:** Pickup points and returns were separate features with no link to shipment creation. Shipping now holds only the shipment feature (AddressLookup, Carrier, GiftWrap, Shipment, ShipmentService, ShippingNotifier), which forms one group (LCC 0). Each extracted namespace has one responsibility and 2 types, with no dependencies, so it adds no edges to the graph. No code in the repo used these classes, and their code is unchanged.

## New smells

