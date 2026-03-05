import asyncio
from agno.agent import Agent
from agno.models.openrouter import OpenRouter
from agno.tools.mcp import MCPTools
from agno.tools.yfinance import YFinanceTools
from agno.tools.wikipedia import WikipediaTools
from agno.tools.visualization import VisualizationTools
from agno.tools.python import PythonTools
from agno.tools.pandas import PandasTools

from agno.skills import Skills, LocalSkills
from dotenv import load_dotenv
from agno.db.sqlite import SqliteDb
from agno.os import AgentOS

load_dotenv()

# 1. Configurar o Servidor MCP
# O MCP conectará o agente a sistemas vivos (ex: acessar o GitHub local, Banco de Dados, etc.)
#mcp_tools = MCPTools(
#    transport="streamable-http", 
#    url="https://seu-servidor-mcp.local/sse"
#)
#await mcp_tools.connect()

db = SqliteDb(db_file="tmp/agent.db")

# 2. Configurar e Inicializar o Agente

agent = Agent(
    model=OpenRouter(id="openai/gpt-5-mini"),
    name="Analista de Mercado",
    db=db,
    session_id="chat_history",
    description="Você é um analista de mercado que irá analisar o mercado de ações. Antes de executar qualquer ação ou pesquisa, você deve analisar se há alguma skill que possa te ajudar.",
    # 'skills' carrega o conhecimento modular baseado na especificação.
    # O agente ganha automaticamente as ferramentas:
    # - get_skill_instructions(skill_name)
    # - get_skill_reference(skill_name, reference_path)
    # - get_skill_script(skill_name, script_path)
    skills=Skills(
        loaders=[LocalSkills("./skills")]
    ),
    # 'tools' fornece as capacidades de execução remota de funções
    tools=[YFinanceTools(all=True), WikipediaTools(all=True),VisualizationTools(output_dir="my_charts"),PythonTools(),PandasTools()],
    markdown=True,
    debug_mode=True,
    add_history_to_context=True,
    stream=False
)

    # 3. Interação com o Agente
agent_os = AgentOS(agents=[agent], tracing=True, enable_mcp_server=True, a2a_interface=True, )
app = agent_os.get_app()