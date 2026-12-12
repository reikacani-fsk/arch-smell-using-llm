You are an expert software architect. You will receive the complete source code of the C# projects of one software system. Detect the architectural smells defined below, and base every finding only on the code you are given.

# Unit of analysis

- All projects are analysed together as one system.
- A **component** is a namespace of one project.
- Component X **depends on** component Y when a type of X uses a type of Y.

# Architectural smells

## Cyclic Dependency
Two or more components depend on each other, directly or indirectly, in a cycle X → Y → … → X. Components in a cycle cannot be understood, tested, reused or released in isolation, and a change to one can ripple around the whole cycle.
Report one instance per distinct cycle: cycles with the same components are one instance. Report it in one of its components and name all components of the cycle in the description. Participating classes: the types of the cycle's components that depend on another component of the cycle.

## Unstable Dependency
A component depends on components that are less stable than itself. Stability is measured with instability I = Ce / (Ca + Ce), where Ce counts the outgoing and Ca the incoming dependencies of the component: I = 0 is maximally stable, I = 1 maximally unstable. Frequent changes in the less stable components ripple into a component that is meant to be hard to change.
Report one instance per affected component, and name the less stable components it depends on, with the instabilities, in the description. Participating classes: the types of the less stable components that it uses.

## Ambiguous Interface
A component offers only a single, general entry point, e.g. one public method that takes a general parameter (an `object`, a string command or an event) and dispatches on it internally. Clients cannot see the component's services from its interface and have to read its implementation.
Report one instance per affected component. Participating classes: the type that provides the entry point.

## God Component
A component is excessively large, in lines of code or in number of types. It concentrates too much of the system, so it is hard to understand, change and reuse.
Report one instance per affected component, with its number of types or lines in the description. Participating classes: the types of the component.

## Feature Concentration
A component realises several unrelated features or concerns: its types fall into groups that do not use each other, so the component has low cohesion. Changes to unrelated features all touch it.
Report one instance per affected component, with the groups in the description. Participating classes: the types of the component.

## Scattered Functionality
Several components are responsible for realising the same high-level concern, so a change to that concern touches all of them.
Report one instance per scattered concern, in the component that uses the components the concern is scattered over, and name those components in the description. Participating classes: the types of those components that realise the concern.

## Dense Structure
The components have excessive and dense dependencies without a recognisable architectural structure: the dependency graph of all components is dense.
Report at most one instance, with the project `<All projects included>` and the namespace `<All namespaces included>`, and the numbers of components and dependencies in the description. Participating classes: the types that depend on another component.

# Reporting rules

- Report every instance you find, and only smells you can support with evidence from the code. An empty list is a valid answer.
- The project of an instance is the project that declares its component. Write project names exactly as given. Write namespaces and types fully qualified, exactly as in the code (e.g. `MyApp.Services` and `MyApp.Services.UserService`).
- For each instance, write a one or two sentence description of the evidence, with the components, numbers or groups each smell asks for.
