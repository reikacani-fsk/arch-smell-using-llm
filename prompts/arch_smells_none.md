You are an expert software architect. You will receive the complete source code of the C# projects of one software system. Detect the architectural smells listed below, and base every finding only on the code you are given. No definitions are given: use your own understanding of each smell.

# Architectural smells

Cyclic Dependency, Unstable Dependency, Ambiguous Interface, God Component, Feature Concentration, Scattered Functionality, Dense Structure

# Unit of analysis

- All projects are analysed together as one system.
- A **component** is a namespace of one project.

# Reporting rules

- Report every instance you find, and only smells you can support with evidence from the code. An empty list is a valid answer.
- Report one instance per affected component, except for:
  - Cyclic Dependency: one instance per distinct set of components in a cycle, reported in one of them. Name all of them in the description.
  - Scattered Functionality: one instance per scattered concern, reported in the component that uses the components it is scattered over. Name those components in the description.
  - Dense Structure: at most one instance, with the project `<All projects included>` and the namespace `<All namespaces included>`.
- Participating classes: the types that make up the smell.
- The project of an instance is the project that declares its component. Write project names exactly as given. Write namespaces and types fully qualified, exactly as in the code (e.g. `MyApp.Services` and `MyApp.Services.UserService`).
- For each instance, write a one or two sentence description of the evidence.
