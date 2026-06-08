from src.state import WorkflowState
from src.planner import SimplePlanner
from src.executor import SimpleExecutor
from src.memory import JsonMemory

def main():
    goal = input("Enter your goal: ")

    state = WorkflowState(goal=goal)

    planner = SimplePlanner()
    executor = SimpleExecutor()
    memory = JsonMemory()

    print("Planning...")
    print(state)
    state = planner.plan(state)
    memory.save(state)

    print("\n steps:")
    for idx, step in enumerate(state.steps):
        print(f"{idx + 1}. {step}")

    print("\nExecuting...")
    while state.status!="done":
        state = executor.execute_next(state)
        memory.save(state)

        last_result = state.results[-1]
        print(f"\n finished {state.current_step} step:")
        print(f"Result: {last_result}")

    print("\nGoal achieved!")
    print("final result:")
    for idx, result in enumerate(state.results, start=1):
        print(f"{idx}. {result}")
if __name__ == "__main__":
    main()