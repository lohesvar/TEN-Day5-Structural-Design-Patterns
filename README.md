# TEN-Day5-Structural-Design-Patterns ? Notification System

## Title
Structural design patterns in a modular notification system.

## Internship Assignment/Day
TEN Software Engineering Internship ? Day 5: Structural design patterns.

## Problem Statement
Notification delivery should support multiple channels and subscribers without coupling business logic to concrete transports.

## Objectives
Demonstrate Singleton shared configuration, Factory channel construction, Observer event delivery, modular source, UML, and tests.

## Technologies
Python 3 standard library, Mermaid, unittest.

## Tools Required
Python 3.9+, Git; Mermaid viewer optional; no third-party packages.

## Architecture
`NotificationService` gets a transport from `NotifierFactory`, delivers through it, and publishes results through `EventHub`; `NotificationConfig` is a singleton. Transports are in-memory demonstrations.

## Folder Structure
`src/notification_system/` config, factory, observers, service, demo; `tests/`; `docs/architecture.mmd`.

## Installation
Clone repository and use Python 3.9+; no dependency installation.

## Execution
Run `python -m src.notification_system.demo` from root.

## Testing
Run `python -m unittest discover -s tests -v`; cases cover singleton identity, factory types/errors, and observer delivery/unsubscription.

## Screenshots/Diagrams (if applicable)
UML source is `docs/architecture.mmd`; render with Mermaid.

## Key Concepts
Singleton, Factory, Observer, dependency inversion, loose coupling, deterministic testing.

## Learning Outcomes
Identify where shared configuration, isolated object creation, and event subscriptions reduce coupling.
