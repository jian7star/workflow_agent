from src.state import WorkflowState

class SimplePlanner:
    def plan(self, state:WorkflowState)-> WorkflowState:
        goal = state.goal

        if "求职" in goal or "AI Agent" in goal:
            state.steps = [
                "分析AI Agent 工程师岗位要求",
                "拆解需要学习的技术栈",
                "制定学习计划",
                "设计一个可展示的workflow-agent项目",
                "整理GitHub项目和简历"
            ]
        else:
            state.steps = [
                "分析目标",
                "拆解需要完成的任务",
                "制定计划",
                "执行计划",
                "总结经验"
            ]
        state.status = "planned"
        return state