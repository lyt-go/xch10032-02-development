"""资料整编领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class HydrologyArchiveService(BaseModuleService):
    MODULE = "hydrology_archive"
    ENTITY = "整编档案"
    OPERATION_TERM = "开始整编"
    ACTION_HOLD = None
    LIST_FIELDS = ["整编年度", "整编项目", "原始数据", "整编成果", "整编规范", "整编人", "完成日期", "备注说明"]
    REQUIRED_FIELDS = ["整编年度", "整编项目", "原始数据"]
    STATUS_ORDER = ["待整编", "整编中", "已审查", "已刊印", "已归档"]
    ACTION_RULES = {"开始整编": "整编中", "完成整编": "已审查", "审查确认": "已刊印", "刊印发文": "已归档"}
    NEGATIVE_ACTIONS = []
