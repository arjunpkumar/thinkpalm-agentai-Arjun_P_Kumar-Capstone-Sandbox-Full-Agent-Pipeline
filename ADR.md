# Architecture Decision Record (ADR): FlutterBase Evolution

**Date:** 2026-04-11  
**Status:** PROPOSED  
**Architect:** Senior Flutter Architect  
**Project:** FlutterBase (Agentic Audit)

---

## 1. State Management: BLOC Standardization
### **Context**
The application requires a predictable state management solution for complex flows.

### **Decision**
[cite_start]Formally adopt **BLOC** (via `flutter_bloc`) as the exclusive state management pattern.

### **Rationale**
* [cite_start]**Observed Usage:** The codebase already utilizes `BlocProvider` in `routes.dart` and `home_bloc.dart`.
* [cite_start]**Optimization:** `provider: ^6.1.5+1` is present in `pubspec.yaml` but has no implementation in the source code. [cite_start]It is classified as dead weight and must be removed.
* [cite_start]**Abstraction:** The project successfully utilizes `BaseBloc` and `BaseUIEvent` abstractions to standardize event handling.

---

## 2. Structural Reform: Domain Layer Integration
### **Context**
[cite_start]Current folder structures follow a feature-based layout but lack clear architectural boundaries.

### **Decision**
Transition to a **Strict Clean Architecture** by introducing a dedicated `domain/` layer.

### **Rationale**
* [cite_start]**Violation:** Currently, business logic resides directly within BLoCs (e.g., `HomeBloc`), and repositories are accessed directly from the UI.
* [cite_start]**Implementation:** Create `lib/src/domain/` to house **Entities**, **Use-Cases**, and **Repository Contracts**[cite: 1].
* [cite_start]**Impact:** This isolates business rules from UI and data source implementation, facilitating easier unit testing and platform independence[cite: 2].

---

## 3. Dependency Injection (DI) & Inversion of Control
### **Context**
[cite_start]The current ad-hoc service locator pattern using `provideX()` functions scales poorly and creates tight coupling.

### **Decision**
Implement a centralized DI container using **GetIt** and **Injectable**.

### **Rationale**
* [cite_start]**Current Gap:** Handlers (Notifications, Deeplinks) and BLoCs are tightly coupled to concrete class implementations[cite: 2].
* [cite_start]**Benefit:** Transitioning to a service locator that registers **Interfaces** (e.g., `IAuthRepository`) will enable compile-time verification and simplified mocking for testing[cite: 2].

---

## 4. Agentic Memory & Persistence (New)
### **Context**
The Architecture Assistant must maintain context between the Navigator (discovery) and Auditor (analysis) phases.

### **Decision**
Implement **LangGraph Checkpointers** using `MemorySaver`.

### **Rationale**
* [cite_start]**Requirement:** The Auditor requires the Navigator's "memory" of the file tree and `pubspec.yaml` to identify unused packages like `provider` or `web`.
* **Continuity:** Thread-based memory ensures that the architectural review remains consistent even if the analysis is interrupted or the UI is refreshed.

---

## 5. Maintenance: Dependency Pruning
### **Context**
[cite_start]The project contains several redundant or commented-out dependencies.

### **Actions**
* [cite_start]**Remove:** `provider`, `web`, and unused splash/icon packages.
* [cite_start]**Consolidate:** Review redundant use of both **Hive** and **SharedPreferences** for local storage[cite: 2].
* [cite_start]**Refactor:** Split the monolithic `_init()` function into modular initializers (Firebase, Local Storage, Notifications) to improve testability[cite: 1].