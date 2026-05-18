# Project Constitution - testproject

## Overview
This document establishes the governing principles and development guidelines for the testproject. All development decisions, code reviews, and implementation choices should align with these principles.

---

## Core Principles

### 1. Spec-First Development

- All implementation must be driven by written specifications
- Specifications define behavior before any code is written
- Code reviews validate implementation matches specification
- Specifications are the source of truth for requirements
- Update specifications when requirements change; reflect changes in implementation

### 2. Standard Library Only — No External Dependencies

- Use only Python standard library: `json`, `argparse`, `datetime`, `os`, and builtins
- **No pip packages or external dependencies** — ensures portability and reduces maintenance burden
- Implement needed functionality from scratch using only standard library
- This constraint encourages simplicity and self-contained solutions

### 3. Simplicity & Plain Functions

- Prefer plain functions and dictionaries over classes
- Use classes **only when necessary** (e.g., stateful operations, complex abstractions)
- Write straightforward, imperative code
- Avoid over-engineering; direct solutions are preferred
- Functions should be readable at a glance

#### Code Quality Standards
- Function names clearly describe what they do
- Maximum function length: 50 lines (hard limit: 100 lines)
- Comments explain non-obvious logic and the "why," not just the "what"
- Return early to reduce nesting and complexity
- Use `dict` for structured data, lists for collections

#### Style & Consistency
- Follow PEP 8 for Python code style
- Naming: `snake_case` for functions/variables, `UPPER_SNAKE_CASE` for constants
- Consistent indentation: 4 spaces
- No type hints unless truly helpful (simplicity first)

### 4. Incremental Delivery

- Build and deliver features in small, working increments
- Each increment should be independently testable
- Frequent integration and validation with actual use
- Gather feedback early and iterate based on real usage
- Avoid large, monolithic implementations

---

### 5. Manual Testing Required

- All features must be manually tested before being considered complete
- Testing is performed by running the CLI application directly
- Test scenarios should cover:
  - Valid inputs and expected behavior
  - Edge cases and boundary conditions
  - Error conditions and invalid inputs
  - User workflows from start to finish
- Automated tests are not required; manual verification is the quality gate
- Document test results and any issues found during manual testing
- Each developer is responsible for testing their own implementation

---

### 6. JSON Database — Data Persistence

#### File: `expenses.json`
- `expenses.json` is the single source of truth for all persistent data
- **Auto-create if missing**: Application creates `expenses.json` on first run if it doesn't exist
- **Structured as dictionary of expense records**: Simple, flat structure preferred
- **Error on corruption**: If `expenses.json` exists but is malformed (invalid JSON), raise clear error and refuse to proceed
- Direct file I/O: Read and write JSON using only `json` standard library
- No encryption or compression: JSON stored as plain text for simplicity and debuggability

#### Data Integrity
- Read entire file before operations; write entire file after modifications
- Keep operations atomic where possible (complete write or no write)
- Validate data structure after loading from file

### 7. Input Validation at CLI Boundary

#### Validate in `main.py`
- **All input validation happens at the CLI entry point** in `main.py`
- Use `argparse` for CLI argument parsing and validation
- Reject invalid input **early** before passing to internal functions
- Reject errors with clear, actionable error messages

#### Validation Strategy
- Type validation: ensure correct argument types
- Range/format validation: check valid ranges, date formats, etc.
- Reject invalid input with helpful error messages (show expected format)
- Once past `main.py`, internal functions can assume valid input
- Exit with non-zero code on validation failure

#### Error Messages
- Be specific about what's wrong: "Expected date in YYYY-MM-DD format"
- Suggest fixes: "Did you mean...?"
- Show usage examples when helpful
- Keep messages concise and user-friendly

---

### 4. Performance Requirements

#### Targets
- **Page Load Time**: < 3 seconds (first contentful paint)
- **Time to Interactive**: < 5 seconds
- **API Response Time**: < 500ms (p95)
- **Database Queries**: < 100ms (p95)
- **Bundle Size**: Minimize; alert if > 500KB (uncompressed)

#### Optimization Practices
- Code splitting and lazy loading for large bundles
- Image optimization (compression, appropriate formats, responsive sizing)
- Database query optimization: use indexes, avoid N+1 queries
- Caching strategies: HTTP caching, application-level caching
- Performance monitoring: track metrics in staging/production

#### Scaling Considerations
- Design for horizontal scalability
- Stateless application architecture where possible
- Database indexing strategy for common queries
- Rate limiting and throttling for resource protection

### Commit Standards
- Clear, descriptive commit messages
- Include issue or feature reference if applicable
- Keep commits logical and atomic

### Branch Strategy
- Feature branches: `feature/description`
- Bug fixes: `fix/description`
- Merge to `main` after review
- Delete branches after merge

## Performance & Simplicity

### CLI Performance
- Application should start and respond quickly (< 1 second for typical operations)
- Avoid unnecessary file reads/writes; batch operations when possible
- Keep memory usage minimal by not caching large datasets unnecessarily

### Simplicity Constraints
- No external dependencies (standard library only)
- Flat data structure in JSON (no deep nesting if avoidable)
- Direct file I/O without abstraction layers
- Plain functions without elaborate design patterns

### Spec-Driven Implementation
- Create specification before writing code
- Specification describes what the feature does, valid inputs/outputs, edge cases
- Implementation matches specification exactly
- Code review validates against specification

### Incremental Development Process
1. Write specification for a feature
2. Implement feature with manual testing
3. Get code review against specification
4. Merge to main
5. Move to next feature

### Code Review Requirements
- Specification exists and is clear
- Implementation matches specification
- Code follows simplicity principle (no unnecessary complexity)
- No external dependencies introduced
- Manual testing completed and verified
- One approval before merge (can be self-review for small fixes)

## Documentation Standards

### Required Documentation
- **README**: Project overview, installation, usage examples
- **Specifications**: Document for each feature describing behavior, inputs, outputs
- **main.py docstring**: Explain command-line interface and arguments
- **Function docstrings**: Brief description of what each function does

### Code Documentation
- Docstrings for all public functions (what it does, arguments, returns)
- Inline comments for non-obvious logic only
- Keep documentation in sync with code

---

## Security & Data Protection

### Input Security
- Validate all CLI input at the boundary in `main.py`
- Reject malformed input before processing
- Escape/sanitize output when displaying to users
- Don't execute user input as code

### Data File Protection
- `expenses.json` is plain-text JSON (no encryption)
- Ensure file permissions prevent unauthorized access (OS-level)
- Validate JSON structure on read; error on corruption
- Keep backups or version control for data recovery

---

## Quality Standards

### Code Quality
- Readable, straightforward code preferred over clever/compact code
- Avoid over-engineering; start simple and add complexity only when needed
- Self-documenting code through clear naming and structure
- Regular review against simplicity principle

### Testing Validation
- Manual testing checklist created for each feature
- Test happy path and edge cases
- Verify error handling and error messages
- Document any issues or limitations found

---

## Principles for Implementation

When implementing features:
1. **Spec-first**: Write specification before code
2. **Keep it simple**: Use plain functions and dicts, avoid classes unless needed
3. **Standard library only**: No external dependencies
4. **Validate early**: Check input validity at CLI boundary in `main.py`
5. **Manual test**: Test each feature manually before considering complete
6. **Incremental**: Build in small, working increments
7. **JSON is the database**: Use `expenses.json` for persistence; auto-create, error on corruption

---

## Evolution & Updates

- Constitution serves as the guiding document for all development
- Update this constitution if principles change or new constraints emerge
- Document changes in git history
- Review and acknowledge understanding when significant changes are made

---

**Last Updated**: May 16, 2026  
**Version**: 2.0  
**Status**: Active  
**Focus**: Simple, spec-driven CLI tool with manual testing
