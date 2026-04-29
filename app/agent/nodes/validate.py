import asyncio
from langgraph.runtime import Runtime

from app.agent.context import DataAgentContext
from app.agent.state import DataAgentState
from app.repositories.mysql.dw.dw_mysql_repository import DWMySQLRepository
from app.core.log import logger


async def validate(state: DataAgentState, runtime: Runtime[DataAgentContext]):
    """校验SQL"""
    writer = runtime.stream_writer
    writer({"type": "progress", "step": "校验SQL", "status": "running"})

    try:
        sql = state["sql"]
        dw_mysql_repository: DWMySQLRepository = runtime.context["dw_mysql_repository"]
        await dw_mysql_repository.validate_sql(sql)

        writer({"type": "progress", "step": "校验SQL", "status": "success"})
        logger.info(f"SQL语法正确")
        return {'error': None}
    except Exception as e:
        logger.error(f"SQL语法错误: {e}")
        writer({"type": "progress", "step": "校验SQL", "status": "error"})
        return {'error': str(e)}
