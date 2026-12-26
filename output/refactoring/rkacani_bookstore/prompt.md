<smells>
<smell id="1">
Smell: Dense Structure
Project: <All projects included>
Component: <All namespaces included>
Designite's finding: The tool detected the smell because all the analyzed components exhibit excessive and dense dependencies among themselves. Average degree = 5'56  All the dependencies among components: from: Bookstore.Admin' to: Bookstore.Catalog' from: Bookstore.Admin' to: Bookstore.Customers' from: Bookstore.Admin' to: Bookstore.Billing' from: Bookstore.Admin' to: Bookstore.Notifications' from: Bookstore.Admin' to: Bookstore.Orders' from: Bookstore.Admin' to: Bookstore.Shipping' from: Bookstore.Billing' to: Bookstore.Orders' from: Bookstore.Customers' to: Bookstore.Notifications' from: Bookstore.Integration' to: Bookstore.Orders' from: Bookstore.Notifications' to: Bookstore.Catalog' from: Bookstore.Orders' to: Bookstore.Catalog' from: Bookstore.Orders' to: Bookstore.Customers' from: Bookstore.Orders' to: Bookstore.Billing' from: Bookstore.Orders' to: Bookstore.Notifications' from: Bookstore.Reporting' to: Bookstore.Admin' from: Bookstore.Reporting' to: Bookstore.Catalog' from: Bookstore.Reporting' to: Bookstore.Customers' from: Bookstore.Reporting' to: Bookstore.Notifications' from: Bookstore.Reporting' to: Bookstore.Orders' from: Bookstore.Reporting' to: Bookstore.Integration' from: Bookstore.Reporting' to: Bookstore.Billing' from: Bookstore.Reporting' to: Bookstore.Shipping' from: Bookstore.Shipping' to: Bookstore.Customers' from: Bookstore.Shipping' to: Bookstore.Orders' from: Bookstore.Shipping' to: Bookstore.Notifications.
Participating classes: Bookstore.Admin.AddBookCommand; Bookstore.Admin.RemoveBookCommand; Bookstore.Admin.RenameBookCommand; Bookstore.Admin.ChangeAuthorCommand; Bookstore.Admin.ChangePriceCommand; Bookstore.Admin.ShowBookCommand; Bookstore.Admin.ListBooksCommand; Bookstore.Admin.CountBooksCommand; Bookstore.Admin.AddCustomerCommand; Bookstore.Admin.RemoveCustomerCommand; Bookstore.Admin.ChangeEmailCommand; Bookstore.Admin.ChangeAddressCommand; Bookstore.Admin.AddLoyaltyPointsCommand; Bookstore.Admin.ShowCustomerCommand; Bookstore.Admin.ListCustomersCommand; Bookstore.Admin.ListInvoicesCommand; Bookstore.Admin.ShowInvoiceCommand; Bookstore.Admin.CountInvoicesCommand; Bookstore.Admin.SendNewsletterCommand; Bookstore.Admin.PreviewNewsletterCommand; Bookstore.Admin.ShowOutboxCommand; Bookstore.Admin.ListOrdersCommand; Bookstore.Admin.ShowOrderCommand; Bookstore.Admin.CancelOrderCommand; Bookstore.Admin.ReopenOrderCommand; Bookstore.Admin.CountOrdersCommand; Bookstore.Admin.ShipOrderCommand; Bookstore.Admin.TrackShipmentCommand; Bookstore.Admin.ListShipmentsCommand; Bookstore.Admin.CountShipmentsCommand; Bookstore.Billing.PaymentService; Bookstore.Customers.CustomerService; Bookstore.Integration.PartnerApi; Bookstore.Notifications.RecommendationBlock; Bookstore.Orders.CartService; Bookstore.Orders.CheckoutService; Bookstore.Orders.OrderConfirmation; Bookstore.Orders.OrderService; Bookstore.Reporting.AdminReport; Bookstore.Reporting.CatalogReport; Bookstore.Reporting.CustomerReport; Bookstore.Reporting.EmailReport; Bookstore.Reporting.OrderReport; Bookstore.Reporting.PartnerReport; Bookstore.Reporting.RevenueReport; Bookstore.Reporting.ShipmentReport; Bookstore.Shipping.AddressLookup; Bookstore.Shipping.ShipmentService; Bookstore.Shipping.ShippingNotifier
Files: src/Bookstore/Admin/CatalogCommands.cs, src/Bookstore/Admin/CustomerCommands.cs, src/Bookstore/Admin/InvoiceCommands.cs, src/Bookstore/Admin/NewsletterCommands.cs, src/Bookstore/Admin/OrderCommands.cs, src/Bookstore/Admin/ShippingCommands.cs, src/Bookstore/Billing/PaymentService.cs, src/Bookstore/Customers/CustomerService.cs, src/Bookstore/Integration/PartnerApi.cs, src/Bookstore/Notifications/RecommendationBlock.cs, src/Bookstore/Orders/CartService.cs, src/Bookstore/Orders/CheckoutService.cs, src/Bookstore/Orders/OrderConfirmation.cs, src/Bookstore/Orders/OrderService.cs, src/Bookstore/Reporting/AdminReport.cs, src/Bookstore/Reporting/CatalogReport.cs, src/Bookstore/Reporting/CustomerReport.cs, src/Bookstore/Reporting/EmailReport.cs, src/Bookstore/Reporting/OrderReport.cs, src/Bookstore/Reporting/PartnerReport.cs, src/Bookstore/Reporting/RevenueReport.cs, src/Bookstore/Reporting/ShipmentReport.cs, src/Bookstore/Shipping/AddressLookup.cs, src/Bookstore/Shipping/ShipmentService.cs, src/Bookstore/Shipping/ShippingNotifier.cs
</smell>
<smell id="2">
Smell: God Component
Project: Bookstore
Component: Bookstore.Admin
Designite's finding: The tool detected the smell in this component because the component contains high number of classes. Number of classes in the component are: 32
Participating classes: Bookstore.Admin.AdminCommand; Bookstore.Admin.AdminConsole; Bookstore.Admin.AddBookCommand; Bookstore.Admin.RemoveBookCommand; Bookstore.Admin.RenameBookCommand; Bookstore.Admin.ChangeAuthorCommand; Bookstore.Admin.ChangePriceCommand; Bookstore.Admin.ShowBookCommand; Bookstore.Admin.ListBooksCommand; Bookstore.Admin.CountBooksCommand; Bookstore.Admin.AddCustomerCommand; Bookstore.Admin.RemoveCustomerCommand; Bookstore.Admin.ChangeEmailCommand; Bookstore.Admin.ChangeAddressCommand; Bookstore.Admin.AddLoyaltyPointsCommand; Bookstore.Admin.ShowCustomerCommand; Bookstore.Admin.ListCustomersCommand; Bookstore.Admin.ListInvoicesCommand; Bookstore.Admin.ShowInvoiceCommand; Bookstore.Admin.CountInvoicesCommand; Bookstore.Admin.SendNewsletterCommand; Bookstore.Admin.PreviewNewsletterCommand; Bookstore.Admin.ShowOutboxCommand; Bookstore.Admin.ListOrdersCommand; Bookstore.Admin.ShowOrderCommand; Bookstore.Admin.CancelOrderCommand; Bookstore.Admin.ReopenOrderCommand; Bookstore.Admin.CountOrdersCommand; Bookstore.Admin.ShipOrderCommand; Bookstore.Admin.TrackShipmentCommand; Bookstore.Admin.ListShipmentsCommand; Bookstore.Admin.CountShipmentsCommand
Files: src/Bookstore/Admin/AdminCommand.cs, src/Bookstore/Admin/AdminConsole.cs, src/Bookstore/Admin/CatalogCommands.cs, src/Bookstore/Admin/CustomerCommands.cs, src/Bookstore/Admin/InvoiceCommands.cs, src/Bookstore/Admin/NewsletterCommands.cs, src/Bookstore/Admin/OrderCommands.cs, src/Bookstore/Admin/ShippingCommands.cs
</smell>
<smell id="3">
Smell: Cyclic Dependency
Project: Bookstore
Component: Bookstore.Billing
Designite's finding: The tool detected the smell in this component because this component participates in a cyclic dependency. The participating components in the cycle are: Bookstore.Billing' Bookstore.Orders
Participating classes: Bookstore.Billing.PaymentService; Bookstore.Orders.CartService; Bookstore.Orders.CheckoutService; Bookstore.Orders.OrderConfirmation
Files: src/Bookstore/Billing/PaymentService.cs, src/Bookstore/Orders/CartService.cs, src/Bookstore/Orders/CheckoutService.cs, src/Bookstore/Orders/OrderConfirmation.cs
</smell>
<smell id="4">
Smell: Unstable Dependency
Project: Bookstore
Component: Bookstore.Customers
Designite's finding: The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): Bookstore.Notifications
Participating classes: Bookstore.Customers.EmailSender
Files: src/Bookstore/Notifications/EmailSender.cs
</smell>
<smell id="5">
Smell: Ambiguous Interface
Project: Bookstore
Component: Bookstore.Integration
Designite's finding: The tool detected the smell in this component because the component provides only a single' general entry-point via the following class: PartnerApi
Participating classes: Bookstore.Integration.PartnerApi
Files: src/Bookstore/Integration/PartnerApi.cs
</smell>
<smell id="6">
Smell: Scattered Functionality
Project: Bookstore
Component: Bookstore.Orders
Designite's finding: The tool detected the smell in this component because a set of two or more components realizes the same high-level architectural concern. Following components realize the same concern: Bookstore.Catalog' Bookstore.Customers
Participating classes: Bookstore.Catalog.PriceList; Bookstore.Customers.LoyaltyProgram
Files: src/Bookstore/Catalog/PriceList.cs, src/Bookstore/Customers/LoyaltyProgram.cs
</smell>
<smell id="7">
Smell: Unstable Dependency
Project: Bookstore
Component: Bookstore.Orders
Designite's finding: The tool detected the smell in this component because this component depends on other components that are less stable than itself. This component depends on following less stable component(s): Bookstore.Billing
Participating classes: Bookstore.Orders.Invoice; Bookstore.Orders.InvoiceService
Files: src/Bookstore/Billing/Invoice.cs, src/Bookstore/Billing/InvoiceService.cs
</smell>
<smell id="8">
Smell: Feature Concentration
Project: Bookstore
Component: Bookstore.Shipping
Designite's finding: The tool detected the smell in this component because the component realizes more than one architectural concern/feature. Independent sets of related classes within this component are: [AddressLookup' ShipmentService' ShippingNotifier' Carrier' Shipment' GiftWrap]' [PickupPoint' PickupPointDirectory]' [ReturnDesk' ReturnRequest]. LCC (Lack of Component Cohesion) = 0'3
Participating classes: Bookstore.Shipping.AddressLookup; Bookstore.Shipping.Carrier; Bookstore.Shipping.GiftWrap; Bookstore.Shipping.PickupPoint; Bookstore.Shipping.PickupPointDirectory; Bookstore.Shipping.ReturnDesk; Bookstore.Shipping.ReturnRequest; Bookstore.Shipping.Shipment; Bookstore.Shipping.ShipmentService; Bookstore.Shipping.ShippingNotifier
Files: src/Bookstore/Shipping/AddressLookup.cs, src/Bookstore/Shipping/Carrier.cs, src/Bookstore/Shipping/GiftWrap.cs, src/Bookstore/Shipping/PickupPoint.cs, src/Bookstore/Shipping/PickupPointDirectory.cs, src/Bookstore/Shipping/ReturnDesk.cs, src/Bookstore/Shipping/ReturnRequest.cs, src/Bookstore/Shipping/Shipment.cs, src/Bookstore/Shipping/ShipmentService.cs, src/Bookstore/Shipping/ShippingNotifier.cs
</smell>
</smells>
<dependency_graph>
Bookstore.Admin (project Bookstore): Ca 1, Ce 15, I 0.94
  -> Bookstore.Billing: CountInvoicesCommand, ListInvoicesCommand, ShowInvoiceCommand use Invoice, InvoiceRepository
  -> Bookstore.Catalog: AddBookCommand, ChangeAuthorCommand, ChangePriceCommand, CountBooksCommand, ListBooksCommand, RemoveBookCommand, RenameBookCommand, ShowBookCommand use Book, BookRepository
  -> Bookstore.Customers: AddCustomerCommand, AddLoyaltyPointsCommand, ChangeAddressCommand, ChangeEmailCommand, ListCustomersCommand, RemoveCustomerCommand, ShowCustomerCommand use Customer, CustomerRepository, LoyaltyProgram
  -> Bookstore.Notifications: PreviewNewsletterCommand, SendNewsletterCommand, ShowOutboxCommand use EmailSender, EmailTemplate
  -> Bookstore.Orders: CancelOrderCommand, CountOrdersCommand, ListOrdersCommand, ReopenOrderCommand, ShowOrderCommand use Order, OrderRepository, OrderStatus
  -> Bookstore.Shipping: CountShipmentsCommand, ListShipmentsCommand, ShipOrderCommand, TrackShipmentCommand use Carrier, Shipment, ShipmentService
Bookstore.Billing (project Bookstore): Ca 5, Ce 4, I 0.44
  -> Bookstore.Orders: PaymentService use Order, OrderLine, OrderRepository, OrderStatus
Bookstore.Catalog (project Bookstore): Ca 12, Ce 0, I 0.00
Bookstore.Customers (project Bookstore): Ca 11, Ce 1, I 0.08
  -> Bookstore.Notifications: CustomerService use EmailSender
Bookstore.Integration (project Bookstore): Ca 1, Ce 4, I 0.80
  -> Bookstore.Orders: PartnerApi use Order, OrderLine, OrderRepository, OrderStatus
Bookstore.Notifications (project Bookstore): Ca 7, Ce 2, I 0.22
  -> Bookstore.Catalog: RecommendationBlock use Book, BookRepository
Bookstore.Orders (project Bookstore): Ca 9, Ce 5, I 0.36
  -> Bookstore.Billing: CheckoutService use Invoice, InvoiceService
  -> Bookstore.Catalog: CartService, OrderService use PriceList
  -> Bookstore.Customers: CartService, OrderService use LoyaltyProgram
  -> Bookstore.Notifications: OrderConfirmation use EmailSender
Bookstore.Reporting (project Bookstore): Ca 0, Ce 15, I 1.00
  -> Bookstore.Admin: AdminReport use AdminConsole
  -> Bookstore.Billing: RevenueReport use Invoice, InvoiceRepository
  -> Bookstore.Catalog: CatalogReport use Book, BookRepository
  -> Bookstore.Customers: CustomerReport use Customer, CustomerRepository
  -> Bookstore.Integration: PartnerReport use PartnerApi, PartnerResponse
  -> Bookstore.Notifications: EmailReport use EmailSender
  -> Bookstore.Orders: OrderReport use Order, OrderRepository, OrderStatus
  -> Bookstore.Shipping: ShipmentReport use Shipment, ShipmentService
Bookstore.Shipping (project Bookstore): Ca 5, Ce 6, I 0.55
  -> Bookstore.Customers: AddressLookup use Customer, CustomerRepository
  -> Bookstore.Notifications: ShippingNotifier use EmailSender
  -> Bookstore.Orders: ShipmentService use Order, OrderRepository, OrderStatus
9 namespaces, 25 dependencies: average degree 5.56
</dependency_graph>
The solution is Bookstore.sln. It has no test projects.
Refactor the code so that the smells above are removed.
