"""泥沙测验领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class SedimentTestService(BaseModuleService):
    MODULE = "sediment_test"
    ENTITY = "泥沙数据"
    OPERATION_TERM = "施测登记"
    ACTION_HOLD = None
    LIST_FIELDS = ["关联测站", "含沙量", "输沙率", "颗粒级配", "测验方法", "测验人", "测验日期", "备注说明"]
    REQUIRED_FIELDS = ["关联测站", "含沙量", "输沙率"]
    STATUS_ORDER = ["待测验", "已测验", "已分析", "需复核"]
    ACTION_RULES = {"施测登记": "已测验", "数据录入": "已分析", "分析计算": "需复核", "复核确认": "待测验"}
    NEGATIVE_ACTIONS = []
