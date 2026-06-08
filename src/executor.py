from src.state import WorkflowState

class SimpleExecutor:
    def execute_next(self, state:WorkflowState)-> WorkflowState:
        if state.current_step >= len(state.steps):
            state.status = "done"
            return state
        step = state.steps[state.current_step]
        result = self._execute_step(step)
        state.results.append(result)
        state.current_step += 1
        if state.current_step >= len(state.steps):
            state.status = "done"
        else:
            state.status = "in_progress"
        return state
    def _execute_step(self, step:str)-> str:
        if "岗位要求" in step:
            return "AI Agent xxx"
        elif "技术栈" in step:
            return "Python, Machine Learning, Deep Learning"
        elif "学习计划" in step:
            return "1. 学习Python基础 2. 学习机器学习 3. 学习深度学习"
        elif "workflow-agent项目" in step:
            return "设计了一个基于Python的workflow-agent项目，包含任务分解、计划制定和执行模块"
        else:
            return f"执行了步骤: {step}"