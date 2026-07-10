import sys
from pathlib import Path
import os

try:
    # .py 脚本
    current_dir = Path(__file__).resolve().parent
except NameError:
    # .ipynb
    current_dir = Path.cwd()

project_root = current_dir.parent
sys.path.append(str(project_root))

import logging
from config.log_config import setup_logging

setup_logging()
logger = logging.getLogger(__name__)

# 检查 api key

api_configs = {
    "deepseek_api_key": "DEEPSEEK_API_KEY",
    "bigmodel_api_key": "BIGMODEL_API_KEY",
    "moonshot_api_key": "MOONSHOT_API_KEY",
    "gemini_api_key": "GEMINI_API_KEY",
    "qianfan_api_key": "QIANFAN_API_KEY",
    "dashscope_api_key": "DASHSCOPE_API_KEY",
    "openai_api_key": "OPENAI_API_KEY",
}

for name, env in api_configs.items():
    key = os.getenv(env)
    if key:
        logger.info(f"{name}: {key[:10]}")
    else:
        raise RuntimeError(f"{env} is not set")

from crewai import Agent, Task, Crew, Process
from crewai.project import CrewBase, agent, task, crew


@CrewBase
class Debate:
    agents_config = "config/agents.yaml"
    tasks_config = "config/taska.yaml"

    # 自动调用 agent 函数, 将 Agent 对象放入隐式的 self.agents 列表中
    @agent
    def debater(self):
        return Agent(self.agents_config["debater"], verbose=True)  # type: ignore

    @agent
    def judger(self):
        return Agent(self.agents_config["judge"], verbose=True)  # type: ignore

    # 自动调用 task 函数, 将 Task 对象放入隐式的 self.tasks 列表中
    @task
    def propose(self):
        return Task(self.tasks_config["propose"])  # type: ignore

    @task
    def oppose(self):
        return Task(self.tasks_config["oppose"])  # type: ignore

    @task
    def decide(self):
        return Task(self.tasks_config["decide"])  # type: ignore

    @crew
    def crew(self):
        return Crew(
            agents=self.agents,  # type: ignore
            tasks=self.tasks,  # type: ignore
            verbose=True,
            process=Process.sequential,  # type: ignore
        )
