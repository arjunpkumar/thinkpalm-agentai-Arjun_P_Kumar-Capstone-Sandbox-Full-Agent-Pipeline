# Architecture Decision Record (ADR): FlutterBase Review

**Date:** 2026-04-11  
**Status:** PROPOSED  
**Architect:** Senior Flutter Architect  
**Project:** FlutterBase Codebase Analysis

---

## 1. State Management Pattern
### **Context**
[cite_start]The codebase needs a consistent method for managing application state and business logic flow. [cite: 5, 125]

### **Decision**
[cite_start]The project officially adopts **BLoC** (Business Logic Component) via the `flutter_bloc` package as the primary state-management solution. [cite: 9, 14]

### **Rationale**
* [cite_start]**BLoC** is already the backbone of the project, with custom abstractions like `BaseBloc` implemented. [cite: 14, 132]
* [cite_start]Evidence shows `BlocProvider` is correctly used in `routes.dart` and `home_bloc.dart` to inject logic into UI widgets. [cite: 10, 132]
* [cite_start]**Provider** is currently a redundant dependency; it is listed in `pubspec.yaml` but not utilized in the functional code. [cite: 11, 80]

---

## 2. Architectural Boundaries (Clean Architecture)
### **Context**
[cite_start]To ensure long-term maintainability, the code must separate business rules from UI and data sources. [cite: 104, 126]

### **Decision**
[cite_start]The project will transition from a **Feature-Layered** approach to a **Strict Clean Architecture** model. [cite: 55, 104]

### **Rationale**
* **Current State:** The "Domain" layer is currently missing. [cite_start]Business logic is coupled inside BLoCs, and repositories are accessed directly from the UI. [cite: 44, 45, 47]
* [cite_start]**Requirement:** Introduce a `domain/` layer containing **Entities**, **Use-Cases**, and **Repository Contracts** (interfaces). [cite: 105, 192]
* [cite_start]**Impact:** This isolation ensures that business logic can be unit-tested without dependencies on Flutter or external databases. [cite: 107, 193]

---

## 3. Dependency Injection (DI) Strategy
### **Context**
[cite_start]A scalable method is needed to manage object lifecycles and provide dependencies to BLoCs and Handlers. [cite: 108]

### **Decision**
[cite_start]Replace manual "Provider" functions with a centralized **Service Locator** using `GetIt` and `Injectable`. [cite: 109, 110, 188]

### **Rationale**
* [cite_start]Current manual DI (e.g., `provideAuthRepository()`) creates tight coupling to concrete classes. [cite: 48, 93, 177]
* [cite_start]A formal DI container enables **Inversion of Control**, allowing for easy mocking during testing and better configuration management. [cite: 111, 189]

---

## 4. Technical Debt & Dependency Cleanup
### **Context**
[cite_start]The project contains several legacy or unused configurations that increase bundle size and maintenance overhead. [cite: 83, 112]

### **Decision**
[cite_start]Immediate removal of dead code and redundant packages. [cite: 114, 174]

### **Actions**
* [cite_start]**Remove:** `provider`, `web`, and commented-out packages (e.g., `flutter_native_splash`). [cite: 81, 114, 172]
* [cite_start]**Consolidate:** Review the simultaneous use of **Hive** and **SharedPreferences** to determine if one can be pruned. [cite: 172, 174]
* [cite_start]**Modularize:** Split the monolithic `_init()` function into environment-specific modules (e.g., `firebase_initializer.dart`). [cite: 115, 117]

---

## 5. Summary Verdict
[cite_start]The project demonstrates a high-quality BLoC implementation but requires **formalized domain boundaries** and **centralized DI** to reach professional scalability standards. [cite: 126, 200]