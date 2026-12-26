# How the architectural smells of rkacani/bookstore emerged

## 1. Dense Structure in <All namespaces included> (<All projects included>)

**Designite:** The tool detected the smell because all the analyzed components exhibit excessive and dense dependencies among themselves. Average degree = 5'56  All the dependencies among components: from: Bookstore.Admin' to: Bookstore.Catalog' from: Bookstore.Admin' to: Bookstore.Customers' from: Bookstore.Admin' to: Bookstore.Billing' from: Bookstore.Admin' to: Bookstore.Notifications' from: Bookstore.Admin' to: Bookstore.Orders' from: Bookstore.Admin' to: Bookstore.Shipping' from: Bookstore.Billing' to: Bookstore.Orders' from: Bookstore.Customers' to: Bookstore.Notifications' from: Bookstore.Integration' to: Bookstore.Orders' from: Bookstore.Notifications' to: Bookstore.Catalog' from: Bookstore.Orders' to: Bookstore.Catalog' from: Bookstore.Orders' to: Bookstore.Customers' from: Bookstore.Orders' to: Bookstore.Billing' from: Bookstore.Orders' to: Bookstore.Notifications' from: Bookstore.Reporting' to: Bookstore.Admin' from: Bookstore.Reporting' to: Bookstore.Catalog' from: Bookstore.Reporting' to: Bookstore.Customers' from: Bookstore.Reporting' to: Bookstore.Notifications' from: Bookstore.Reporting' to: Bookstore.Orders' from: Bookstore.Reporting' to: Bookstore.Integration' from: Bookstore.Reporting' to: Bookstore.Billing' from: Bookstore.Reporting' to: Bookstore.Shipping' from: Bookstore.Shipping' to: Bookstore.Customers' from: Bookstore.Shipping' to: Bookstore.Orders' from: Bookstore.Shipping' to: Bookstore.Notifications.

**Classes:** Bookstore.Admin.AddBookCommand; Bookstore.Admin.RemoveBookCommand; Bookstore.Admin.RenameBookCommand; Bookstore.Admin.ChangeAuthorCommand; Bookstore.Admin.ChangePriceCommand; Bookstore.Admin.ShowBookCommand; Bookstore.Admin.ListBooksCommand; Bookstore.Admin.CountBooksCommand; Bookstore.Admin.AddCustomerCommand; Bookstore.Admin.RemoveCustomerCommand; Bookstore.Admin.ChangeEmailCommand; Bookstore.Admin.ChangeAddressCommand; Bookstore.Admin.AddLoyaltyPointsCommand; Bookstore.Admin.ShowCustomerCommand; Bookstore.Admin.ListCustomersCommand; Bookstore.Admin.ListInvoicesCommand; Bookstore.Admin.ShowInvoiceCommand; Bookstore.Admin.CountInvoicesCommand; Bookstore.Admin.SendNewsletterCommand; Bookstore.Admin.PreviewNewsletterCommand; Bookstore.Admin.ShowOutboxCommand; Bookstore.Admin.ListOrdersCommand; Bookstore.Admin.ShowOrderCommand; Bookstore.Admin.CancelOrderCommand; Bookstore.Admin.ReopenOrderCommand; Bookstore.Admin.CountOrdersCommand; Bookstore.Admin.ShipOrderCommand; Bookstore.Admin.TrackShipmentCommand; Bookstore.Admin.ListShipmentsCommand; Bookstore.Admin.CountShipmentsCommand; Bookstore.Billing.PaymentService; Bookstore.Customers.CustomerService; Bookstore.Integration.PartnerApi; Bookstore.Notifications.RecommendationBlock; Bookstore.Orders.CartService; Bookstore.Orders.CheckoutService; Bookstore.Orders.OrderConfirmation; Bookstore.Orders.OrderService; Bookstore.Reporting.AdminReport; Bookstore.Reporting.CatalogReport; Bookstore.Reporting.CustomerReport; Bookstore.Reporting.EmailReport; Bookstore.Reporting.OrderReport; Bookstore.Reporting.PartnerReport; Bookstore.Reporting.RevenueReport; Bookstore.Reporting.ShipmentReport; Bookstore.Shipping.AddressLookup; Bookstore.Shipping.ShipmentService; Bookstore.Shipping.ShippingNotifier

**Emerged in:** 3c965910f7

**How:** Commit 3c965910f7 ("Add management dashboard") added a new Bookstore.Reporting namespace with eight report classes. Each one uses a different namespace: Admin, Catalog, Customers, Notifications, Orders, Integration, Billing and Shipping. That made 9 components and 25 dependencies, an average degree of 2·25/9 = 5.56. Its parent had 8 components and 17 dependencies (2·17/8 = 4.25, below the threshold of 5), and the only later commit, 9a6634f70f, did not change any dependency.

**Timeline:**

- `6c4dce7b6f`: Added order placement: OrderService uses Bookstore.Catalog (Orders→Catalog).
- `eaa567433e`: Added invoices at checkout: CheckoutService uses Bookstore.Billing (Orders→Billing).
- `c234c7eee4`: Added shipping: AddressLookup uses Customers and ShipmentService uses Orders (Shipping→Customers, Shipping→Orders).
- `a86bbbb882`: Listed order lines on invoices: InvoiceService started using Bookstore.Orders (first Billing→Orders).
- `ca5b8bd971`: Added welcome, order and shipping emails: CustomerService, OrderConfirmation and ShippingNotifier use Notifications (Customers→Notifications, Orders→Notifications, Shipping→Notifications).
- `4143cc872d`: Added the admin console with catalog and customer commands (Admin→Catalog, Admin→Customers).
- `e2f30f57f6`: Added the partner API: PartnerApi uses Orders (Integration→Orders).
- `1839acf54d`: Quoting with the loyalty discount made OrderService use Customers (Orders→Customers).
- `10a633cd5d`: RecommendationBlock in Notifications uses Catalog (Notifications→Catalog), creating a path Orders→Notifications→Catalog.
- `bfc2573685`: Added admin commands for orders and newsletters (Admin→Orders, Admin→Notifications).
- `45ae161a74`: Billing received order data as plain values, so InvoiceService no longer used Orders: the Billing→Orders dependency was temporarily removed.
- `ce7435fa0a`: Added admin commands for invoices and shipments (Admin→Billing, Admin→Shipping).
- `146ae038ea`: Added CartService, which uses Catalog and Customers. These are dependencies Orders already had, so this commit added new uses but no new edge.
- `b117c1ad36`: Added PaymentService, which marks orders as paid and uses Bookstore.Orders. This brought Billing→Orders back, giving 17 dependencies among 8 components (degree 4.25).
- `3c965910f7`: Added the Reporting namespace (AdminReport, CatalogReport, CustomerReport, EmailReport, OrderReport, PartnerReport, RevenueReport, ShipmentReport). Each class depends on a different component, which adds 8 dependencies and 1 component: 25/9, degree 5.56 > 5, and the smell emerges.

## 2. God Component in Bookstore.Admin (Bookstore)

**Designite:** The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 32

**Classes:** Bookstore.Admin.AdminCommand; Bookstore.Admin.AdminConsole; Bookstore.Admin.AddBookCommand; Bookstore.Admin.RemoveBookCommand; Bookstore.Admin.RenameBookCommand; Bookstore.Admin.ChangeAuthorCommand; Bookstore.Admin.ChangePriceCommand; Bookstore.Admin.ShowBookCommand; Bookstore.Admin.ListBooksCommand; Bookstore.Admin.CountBooksCommand; Bookstore.Admin.AddCustomerCommand; Bookstore.Admin.RemoveCustomerCommand; Bookstore.Admin.ChangeEmailCommand; Bookstore.Admin.ChangeAddressCommand; Bookstore.Admin.AddLoyaltyPointsCommand; Bookstore.Admin.ShowCustomerCommand; Bookstore.Admin.ListCustomersCommand; Bookstore.Admin.ListInvoicesCommand; Bookstore.Admin.ShowInvoiceCommand; Bookstore.Admin.CountInvoicesCommand; Bookstore.Admin.SendNewsletterCommand; Bookstore.Admin.PreviewNewsletterCommand; Bookstore.Admin.ShowOutboxCommand; Bookstore.Admin.ListOrdersCommand; Bookstore.Admin.ShowOrderCommand; Bookstore.Admin.CancelOrderCommand; Bookstore.Admin.ReopenOrderCommand; Bookstore.Admin.CountOrdersCommand; Bookstore.Admin.ShipOrderCommand; Bookstore.Admin.TrackShipmentCommand; Bookstore.Admin.ListShipmentsCommand; Bookstore.Admin.CountShipmentsCommand

**Emerged in:** ce7435fa0a

**How:** Commit ce7435fa0a added InvoiceCommands.cs (3 command classes) and ShippingCommands.cs (4 command classes) to Bookstore.Admin. That took the component from 25 to 32 types, over the 30-type threshold. Each new admin feature had been added as more AdminCommand subclasses in the same namespace.

**Timeline:**

- `4143cc872d`: Created Bookstore.Admin with AdminCommand, AdminConsole, 8 catalog commands and 7 customer commands (17 types).
- `bfc2573685`: Added 5 order commands and 3 newsletter commands, bringing it to 25 types.
- `ce7435fa0a`: Added 3 invoice commands and 4 shipping commands, bringing it to 32 types. The smell emerged here.

## 3. Cyclic Dependency in Bookstore.Billing (Bookstore)

**Designite:** The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: Bookstore.Billing' Bookstore.Orders

**Classes:** Bookstore.Billing.PaymentService; Bookstore.Orders.CartService; Bookstore.Orders.CheckoutService; Bookstore.Orders.OrderConfirmation

**Emerged in:** b117c1ad36

**How:** Commit b117c1ad36 added Billing.PaymentService, which uses OrderRepository, Order, OrderLine and OrderStatus to mark orders as paid. That brought back a Billing → Orders dependency while Orders.CheckoutService still depends on Billing.InvoiceService and Invoice, so the cycle returned. An earlier Billing → Orders link (through InvoiceService) had been removed in 45ae161a74. The other listed Orders classes, CartService and OrderConfirmation, do not reference Billing.

**Timeline:**

- `eaa567433e`: Added Billing (Invoice, InvoiceRepository, InvoiceService) and Orders.CheckoutService, which calls InvoiceService.CreateFor: an Orders → Billing dependency.
- `a86bbbb882`: InvoiceService.CreateFor was changed to take an Order and to read OrderStatus and OrderLine (`using Bookstore.Orders`). This was the first time the Billing ↔ Orders cycle appeared.
- `45ae161a74`: 'Pass order data to billing as plain values': InvoiceService now takes orderId, amount and lines and no longer uses Orders, so the cycle was removed.
- `b117c1ad36`: Added PaymentService in Billing, which depends on OrderRepository, Order, OrderLine and OrderStatus. The cycle came back.

## 4. Unstable Dependency in Bookstore.Customers (Bookstore)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): Bookstore.Notifications

**Classes:** Bookstore.Customers.EmailSender

**Emerged in:** 10a633cd5d

**How:** Commit 10a633cd5d added Notifications.RecommendationBlock, which depends on Catalog's BookRepository and Book, and gave EmailSender a RecommendationBlock property. Until then Notifications had no outgoing dependencies (instability 0). Now it became less stable than Bookstore.Customers, whose CustomerService depends on EmailSender.

**Timeline:**

- `ca5b8bd971`: Created Notifications (EmailSender, EmailTemplate) and made Customers.CustomerService depend on EmailSender to send welcome emails. Notifications still had no outgoing dependencies at this point.
- `10a633cd5d`: Added RecommendationBlock (uses Catalog.BookRepository and Book) and wired it into EmailSender. Notifications gained an outgoing dependency and became less stable than Customers. The smell emerged here.

## 5. Ambiguous Interface in Bookstore.Integration (Bookstore)

**Designite:** The tool detected the smell in this component because the component provides only a single' general entry-point via the following class: PartnerApi

**Classes:** Bookstore.Integration.PartnerApi

**Emerged in:** a62b06d0cf

**How:** Commit a62b06d0cf replaced PartnerApi's three public methods (ExportOrders, ImportOrder, CancelOrder) with a single public Handle(string command, object payload) and made the others private. The 5-type Integration component was left with exactly one public method. The commit message says this was done so commands can be added without changing the API partners call.

**Timeline:**

- `e2f30f57f6`: Added Integration with 5 types (PartnerApi, PartnerError, PartnerOrder, PartnerOrderLine, PartnerResponse). PartnerApi had 3 public methods.
- `a62b06d0cf`: Routed all partner calls through one public Handle method and made the other methods private. The smell emerged here.

## 6. Scattered Functionality in Bookstore.Orders (Bookstore)

**Designite:** The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: Bookstore.Catalog' Bookstore.Customers

**Classes:** Bookstore.Catalog.PriceList; Bookstore.Customers.LoyaltyProgram

**Emerged in:** 146ae038ea

**How:** Commit 146ae038ea added CartService.PreviewTotal, which calls Catalog's PriceList.PriceOf and Customers' LoyaltyProgram.DiscountFor. OrderService.QuoteFor already called exactly that same pair, so a second Orders method now realized the same price-plus-discount concern across Catalog and Customers.

**Timeline:**

- `dbccd6ee4a`: Added Catalog.PriceList (PriceOf) and Customers.LoyaltyProgram (DiscountFor).
- `1839acf54d`: Added OrderService.QuoteFor, which calls PriceList.PriceOf and LoyaltyProgram.DiscountFor. It was the first Orders method calling both components.
- `146ae038ea`: Added CartService.PreviewTotal, which calls the same two methods. With a second such method, the smell emerged.

## 7. Unstable Dependency in Bookstore.Orders (Bookstore)

**Designite:** The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): Bookstore.Billing

**Classes:** Bookstore.Orders.Invoice; Bookstore.Orders.InvoiceService

**Emerged in:** b117c1ad36

**How:** Orders depends on Billing through CheckoutService, which uses InvoiceService and Invoice. Billing stays maximally stable as long as it has no outgoing dependencies. Commit b117c1ad36 added PaymentService, which depends on Orders' OrderRepository, Order, OrderLine and OrderStatus, so Billing gained outgoing dependencies and became less stable than Orders. Whether Billing's instability ends up above Orders' depends on how Designite counts dependencies. By package counts it does not, so I could not reproduce the exact comparison. What the history does show is that Billing had no outgoing dependencies before b117c1ad36.

**Timeline:**

- `eaa567433e`: CheckoutService in Orders started using Billing's InvoiceService and Invoice: the Orders → Billing dependency.
- `a86bbbb882`: InvoiceService started depending on Order, OrderStatus and OrderLine, so Billing became unstable (earlier episode).
- `45ae161a74`: InvoiceService stopped using Orders types. Billing again had no outgoing dependencies, and the episode ended.
- `b117c1ad36`: Added PaymentService, which depends on Orders types, so Billing became less stable again. The smell came back here.

## 8. Feature Concentration in Bookstore.Shipping (Bookstore)

**Designite:** The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AddressLookup' ShipmentService' ShippingNotifier' Carrier' Shipment' GiftWrap]' [PickupPoint' PickupPointDirectory]' [ReturnDesk' ReturnRequest]. LCC (Lack of Component Cohesion) = 0'3

**Classes:** Bookstore.Shipping.AddressLookup; Bookstore.Shipping.Carrier; Bookstore.Shipping.GiftWrap; Bookstore.Shipping.PickupPoint; Bookstore.Shipping.PickupPointDirectory; Bookstore.Shipping.ReturnDesk; Bookstore.Shipping.ReturnRequest; Bookstore.Shipping.Shipment; Bookstore.Shipping.ShipmentService; Bookstore.Shipping.ShippingNotifier

**Emerged in:** daf6018e1e

**How:** Commit daf6018e1e added PickupPoint/PickupPointDirectory and ReturnDesk/ReturnRequest to Shipping. Neither pair references the existing shipment classes. Shipping went from one connected group of 6 types to 3 groups of 10 types (LCC 0.3).

**Timeline:**

- `c234c7eee4`: Created the Shipping component with its shipment classes (ShipmentService, Shipment, Carrier, AddressLookup).
- `ca5b8bd971`: Added ShippingNotifier, which ShipmentService uses.
- `a9caeed6c6`: Added GiftWrap, which Shipment and ShipmentService reference: 6 types, still one group (LCC 0).
- `daf6018e1e`: Added the separate pickup-point pair and returns pair: 10 types in 3 groups, LCC 0.3. The smell emerged here.
