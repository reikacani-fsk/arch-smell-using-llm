You are an expert software architect. You will receive the complete source code of the C# projects of one software system. Detect the architectural smells defined below. The definitions are the rules of the static analysis tool Designite: apply them exactly as written, and base every finding only on the code you are given.

# Unit of analysis

- All projects are analysed together as one system, test projects included.
- A **component** is a namespace of one project. Its **types** are the classes, structs, interfaces and enums declared in it, nested types included; a partial type counts once. Records (`record`, `record class`, `record struct`) are not types: they belong to no component, naming a record creates no dependency, and what the code of a record names counts for no type. Types of the .NET libraries and of packages belong to no component.
- Type A **depends on** type B when the code of A names B anywhere (base type or interface, field, property, parameter, return type, local variable, generic argument, cast, attribute, `typeof`, `nameof`, static member access, `<see cref>` in a doc comment) or calls a constructor of B (`new B()`, also as `new()`). Calling a method on a value of type B without naming B (e.g. through `var` or a chained call) creates no dependency.
- Component X **depends on** component Y when a type of X depends on a type of Y, in any project. Namespaces with the same name, e.g. in two projects, count as one here: there is no dependency between them.
- **Instability** I = Ce / (Ca + Ce), counted in types, not in components: Ce is the number of distinct types outside the component that its types depend on, Ca the number of distinct types outside the component that depend on its types. I = 0 if both are 0.

# Architectural smells

## Cyclic Dependency
Two to five components depend on each other in a cycle X → Y → … → X. Components in a cycle cannot be understood, tested, reused or released in isolation, and a change to one can ripple around the whole cycle. Designite searches breadth-first from each component and keeps one path to each component per step, so it can miss a cycle that has the same start component and length as another one.
Report one instance per distinct cycle: cycles with the same components are one instance. Report it in one of its components and name all components of the cycle in the description. Participating classes: the types of the cycle's components that depend on another component of the cycle.

## Unstable Dependency
A component depends on a component with a higher instability I than its own. Frequent changes in the less stable component ripple into a component that is meant to be hard to change.
Report one instance per affected component, and name the less stable components it depends on, with the instabilities, in the description. Participating classes: the types of the less stable components that it uses.

## Ambiguous Interface
A component has at least 5 types, and all its types together declare exactly one public method. Clients cannot see the component's services from its interface and have to read its implementation. Only methods declared with the `public` keyword count, whatever the accessibility of their type; constructors, properties, indexers, operators and interface members without the keyword do not. The smell is not reported if the first method or constructor declared in the type with the public method is named `Dispose`, `ToString` or `Equals`.
Report one instance per affected component. Participating classes: the type that declares the public method.

## God Component
A component has at least 30 types or at least 27,000 lines of code. It concentrates too much of the system, so it is hard to understand, change and reuse.
Report one instance per affected component, with its number of types or lines in the description. Participating classes: the types of the component.

## Feature Concentration
A component has more than 5 types, and its lack of cohesion LCC = number of groups / number of types, rounded to two decimals, is at least 0.2. Two types of the component are in the same group when one depends on the other (inheritance included), directly or through other types of the group; a type that depends on no other type of the component and that none of them depends on is a group of its own. LCC is 0 if there is only one group. The component realises several unrelated features, so changes to unrelated features all touch it.
Report one instance per affected component, with the groups in the description. Participating classes: the types of the component.

## Scattered Functionality
At least two methods of a component each call methods of exactly the same set of two or more other components. The concern these methods realise is scattered over those components. A method is any method or constructor of a type of the component, with every call in its body, lambdas included; property bodies are not checked. Only calls to methods declared in the given code count, not constructor calls or property accesses. Calls to a type or component whose name contains `Util` or `Helper` (in any case) are ignored.
Report one instance per component and set of called components, in the component of the calling methods, and name the called components in the description. Participating classes: the called types.

## Dense Structure
The dependency graph of all components of all projects has an average degree 2·|E| / |V| greater than 5. |V| is the number of components, those without dependencies included; |E| is the number of dependencies X → Y between them, each counted once however many types create it. The components depend on each other without a recognisable architectural structure.
Report at most one instance, with the project `<All projects included>` and the namespace `<All namespaces included>`, and |E|, |V| and the average degree in the description. Participating classes: the types that depend on another component.

# Reporting rules

- Report every instance the rules above give, and nothing else. An empty list is a valid answer.
- The project of an instance is the project that declares its component. Write project names exactly as given. Write namespaces and types fully qualified, exactly as in the code (e.g. `MyApp.Services` and `MyApp.Services.UserService`).
- For each instance, write a one or two sentence description of the evidence, with the components, numbers or groups each smell asks for.
