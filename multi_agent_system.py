import asyncio
import random
from datetime import datetime

# 定义基础任务类
class Task:
    def __init__(self, task_id, data):
        self.task_id = task_id
        self.data = data
        self.status = "pending"

# 定义基础Agent类
class Agent:
    def __init__(self, name):
        self.name = name

    async def work(self, task):
        raise NotImplementedError

# 数据采集Agent
class DataCollectorAgent(Agent):
    async def work(self, task):
        await asyncio.sleep(random.uniform(0.1, 0.5))  # 模拟抓取延迟
        task.data['collected'] = f"data_from_{self.name}"
        task.status = "collected"
        print(f"[{datetime.now().strftime('%H:%M:%S')}] {self.name} collected task {task.task_id}")
        return task

# 分析决策Agent
class DecisionAgent(Agent):
    async def work(self, task):
        if task.status != "collected":
            return task
        await asyncio.sleep(random.uniform(0.1, 0.3))  # 模拟分析时间
        task.data['decision'] = f"decision_based_on_{task.data['collected']}"
        task.status = "analyzed"
        print(f"[{datetime.now().strftime('%H:%M:%S')}] {self.name} analyzed task {task.task_id}")
        return task

# 执行Agent
class ExecutionAgent(Agent):
    async def work(self, task):
        if task.status != "analyzed":
            return task
        await asyncio.sleep(random.uniform(0.1, 0.4))  # 模拟执行时间
        task.status = "completed"
        print(f"[{datetime.now().strftime('%H:%M:%S')}] {self.name} executed task {task.task_id}")
        return task

# 多Agent协同调度器
class MultiAgentSystem:
    def __init__(self):
        self.collectors = [DataCollectorAgent(f"Collector-{i}") for i in range(2)]
        self.deciders = [DecisionAgent(f"Decider-{i}") for i in range(2)]
        self.executors = [ExecutionAgent(f"Executor-{i}") for i in range(2)]

    async def run_task(self, task):
        # 数据采集阶段
        for collector in self.collectors:
            task = await collector.work(task)
        # 分析决策阶段
        for decider in self.deciders:
            task = await decider.work(task)
        # 执行阶段
        for executor in self.executors:
            task = await executor.work(task)
        return task

    async def run(self, tasks):
        results = await asyncio.gather(*(self.run_task(task) for task in tasks))
        return results

# 模拟任务列表
tasks = [Task(i, {}) for i in range(5)]

# 运行系统
async def main():
    system = MultiAgentSystem()
    results = await system.run(tasks)
    print("\n任务最终状态：")
    for task in results:
        print(f"Task {task.task_id}: {task.status}, data: {task.data}")

asyncio.run(main())