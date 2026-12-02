# Lab 3: Component Modelling and Architectural Pattern Selection

**System:** Self-Service Coffee Kiosk  
**Chosen architecture:** Layered

## Layers and components

The system is divided into Presentation, Business, and Data/Hardware layers, with these components:

- User Interface
- Order Manager
- Payment Service
- Database
- Receipt Printer

## Why layered

- **Separation of concerns:** touchscreen interaction, ordering logic, storage and hardware access are kept apart.
- **Fits the scope:** a small kiosk does not need the operational complexity of microservices.
- **Security:** payment processing is isolated in the Payment Service.
- **Performance:** components communicate directly through defined interfaces, without unnecessary network calls.

## Files

- [Component diagram](Lab3_Component_Diagram.pdf)
- [Architectural justification](Lab3_Architectural_Justification.pdf)
- [Student handout](Lab_3_Architecture.pdf)
