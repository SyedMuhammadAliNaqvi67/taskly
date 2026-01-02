# Tasks: CLI Todo CRUD App

**Input**: Design documents from `/specs/001-cli-todo-crud/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The feature specification requests TDD approach with pytest, so test tasks are included.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan with src/ and tests/ directories
- [x] T002 Initialize Python project with basic configuration files
- [x] T003 [P] Configure linting and formatting tools (pylint, black, flake8)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create base TodoItem model in src/models/todo_item.py
- [x] T005 Create TodoService in src/services/todo_service.py with in-memory storage
- [x] T006 [P] Create CLI interface in src/cli/todo_cli.py with main loop structure
- [x] T007 Create utility functions in src/lib/utils.py for validation
- [x] T008 Configure pytest with basic configuration in pyproject.toml
- [x] T009 Create basic test structure in tests/ with unit, integration directories

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Todo Item (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todo items to their list via CLI commands

**Independent Test**: Can be fully tested by running the CLI app, entering the add command with a todo description, and verifying the item appears in the list without the app terminating.

### Tests for User Story 1

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T010 [P] [US1] Unit test for TodoItem model validation in tests/unit/test_todo_item.py
- [x] T011 [P] [US1] Unit test for TodoService add functionality in tests/unit/test_todo_service.py
- [x] T012 [US1] Integration test for add command in tests/integration/test_cli_integration.py

### Implementation for User Story 1

- [x] T013 [P] [US1] Implement TodoItem model with validation in src/models/todo_item.py
- [x] T014 [US1] Implement add_todo method in src/services/todo_service.py
- [x] T015 [US1] Implement add command handler in src/cli/todo_cli.py
- [x] T016 [US1] Add validation for description length (max 500 chars) in src/lib/utils.py
- [x] T017 [US1] Add error handling for empty descriptions in src/cli/todo_cli.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Todo List (Priority: P1)

**Goal**: Enable users to view all their current todo items via CLI commands

**Independent Test**: Can be fully tested by running the CLI app, adding some todo items, entering the view command, and verifying the list displays correctly while the app continues running.

### Tests for User Story 2

- [x] T018 [P] [US2] Unit test for TodoService list functionality in tests/unit/test_todo_service.py
- [x] T019 [US2] Integration test for list command in tests/integration/test_cli_integration.py

### Implementation for User Story 2

- [x] T020 [US2] Implement get_all_todos method in src/services/todo_service.py
- [x] T021 [US2] Implement list command handler in src/cli/todo_cli.py
- [x] T022 [US2] Format output to show todos with status and index in src/cli/todo_cli.py
- [x] T023 [US2] Handle empty list case with appropriate message in src/cli/todo_cli.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Todo Status (Priority: P2)

**Goal**: Enable users to mark todo items as completed or uncompleted via CLI commands

**Independent Test**: Can be fully tested by running the CLI app, viewing the list of items, entering an update command for a specific item, and verifying the status changes while the app continues running.

### Tests for User Story 3

- [x] T024 [P] [US3] Unit test for TodoService update functionality in tests/unit/test_todo_service.py
- [x] T025 [US3] Integration test for complete/incomplete commands in tests/integration/test_cli_integration.py

### Implementation for User Story 3

- [x] T026 [US3] Implement update_todo_status method in src/services/todo_service.py
- [x] T027 [US3] Implement complete command handler in src/cli/todo_cli.py
- [x] T028 [US3] Implement incomplete command handler in src/cli/todo_cli.py
- [x] T029 [US3] Add validation for valid indices in src/lib/utils.py

**Checkpoint**: All user stories 1, 2, and 3 should now be independently functional

---

## Phase 6: User Story 4 - Delete Todo Item (Priority: P3)

**Goal**: Enable users to remove todo items from their list via CLI commands

**Independent Test**: Can be fully tested by running the CLI app, viewing the list of items, entering a delete command for a specific item, and verifying the item is removed while the app continues running.

### Tests for User Story 4

- [x] T030 [P] [US4] Unit test for TodoService delete functionality in tests/unit/test_todo_service.py
- [x] T031 [US4] Integration test for delete command in tests/integration/test_cli_integration.py

### Implementation for User Story 4

- [x] T032 [US4] Implement delete_todo method in src/services/todo_service.py
- [x] T033 [US4] Implement delete command handler in src/cli/todo_cli.py
- [x] T034 [US4] Add validation for valid indices in src/lib/utils.py
- [x] T035 [US4] Add error handling for invalid indices in src/cli/todo_cli.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T036 [P] Documentation updates in README.md
- [x] T037 Code cleanup and refactoring
- [x] T038 Performance optimization across all stories
- [x] T039 [P] Additional unit tests (if requested) in tests/unit/
- [x] T040 Security hardening - input validation for command parameters
- [x] T041 Validate CRUD operations work as expected
- [x] T042 Run quickstart.md validation
- [x] T043 Add exit command implementation in src/cli/todo_cli.py
- [x] T044 Add comprehensive error handling for all edge cases
- [x] T045 Final integration testing

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Unit test for TodoItem model validation in tests/unit/test_todo_item.py"
Task: "Unit test for TodoService add functionality in tests/unit/test_todo_service.py"
Task: "Integration test for add command in tests/integration/test_cli_integration.py"

# Launch all implementation for User Story 1 together:
Task: "Implement TodoItem model with validation in src/models/todo_item.py"
Task: "Implement add_todo method in src/services/todo_service.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence