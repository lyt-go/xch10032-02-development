"""公众服务领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class PublicServiceService(BaseModuleService):
    MODULE = "public_service"
    ENTITY = "服务记录"
    OPERATION_TERM = "受理请求"
    ACTION_HOLD = None
    LIST_FIELDS = ["服务内容", "服务对象", "服务方式", "服务效果", "反馈评价", "服务人", "服务日期", "备注说明"]
    REQUIRED_FIELDS = ["服务内容", "服务对象", "服务方式"]
    STATUS_ORDER = ["待受理", "已受理", "已办结", "需跟进", "已评价"]
    ACTION_RULES = {"受理请求": "已受理", "提供答复": "已办结", "办结处理": "需跟进", "收集反馈": "已评价"}
    NEGATIVE_ACTIONS = []
