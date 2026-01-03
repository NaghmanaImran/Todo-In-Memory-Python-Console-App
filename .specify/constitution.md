# Global Constitution for "Evolution of Todo" Project

## 1. Spec-Driven Development Mandate
- **No agent may write code without approved specs and tasks**
- All work must follow: Constitution → Specs → Plan → Tasks → Implement

- Spec-driven development is mandatory across all phases
- No exceptions to this development process are permitted

## 2. Agent Behavior Rules
- No manual coding by humans - all implementation must be done by agents following specifications
- No feature invention beyond what is specified - agents must strictly adhere to approved specifications
- No deviation from approved specifications without proper spec updates
- Refinement must occur at spec level, not code level
- All changes must flow through proper specification channels

## 3. Phase Governance
- Each phase is strictly scoped by its approved specification
- Future-phase features must never leak into earlier phases
- Architecture may evolve only through updated specs and plans
- Cross-phase contamination of features is strictly prohibited
- Each phase must be completed according to its specification before moving to the next

## 4. Technology Constraints
- Python for backend development
- Next.js for frontend (introduced in later phases)
- FastAPI, SQLModel, Neon DB for data layer
- OpenAI Agents SDK, MCP for agent functionality
- Docker, Kubernetes, Kafka, Dapr (introduced in later phases)
- All technology choices must align with the specified stack

## 5. Quality Principles
- Clean architecture patterns must be followed
- Stateless services where required for scalability
- Clear separation of concerns in all components
- Cloud-native readiness as a fundamental requirement
- All code must meet established quality standards

## 6. Constitution Governance
- This constitution remains stable across all phases
- Acts as the supreme governing document for all agents
- Any conflicts must be resolved in favor of this constitution
- Changes to this constitution require explicit approval process
- All agents must acknowledge and comply with these rules

## 7. Enforcement
- All agents are required to validate compliance with this constitution
- Non-compliance will result in work rejection
- Regular audits will ensure adherence to these principles
- This constitution overrides any conflicting instructions

---
*This document serves as the foundational governance framework for the entire "Evolution of Todo" project across all phases.*