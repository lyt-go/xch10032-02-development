"""应急演练领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class EmergencyDrillService(BaseModuleService):
    MODULE = "emergency_drill"
    ENTITY = "演练记录"
    OPERATION_TERM = "制定方案"
    ACTION_HOLD = None
    LIST_FIELDS = ["演练方案", "参与单位", "演练科目", "参与人数", "演练评估", "负责人", "演练日期", "备注说明"]
    REQUIRED_FIELDS = ["演练方案", "参与单位", "演练科目"]
    STATUS_ORDER = ["计划中", "已准备", "已完成", "评估中", "需改进"]
    ACTION_RULES = {"制定方案": "已准备", "准备物资": "已完成", "完成演练": "评估中", "评估总结": "需改进"}
    NEGATIVE_ACTIONS = []
