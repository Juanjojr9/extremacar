from langchain_tavily import TavilySearch
from langchain_core.tools import tool
import json
import os

@tool("tavily_search")
def TavilyDirectSearch(
    query: str,
    max_results: int = 5,
) -> str:
    """
    Realiza una búsqueda web con Tavily sobre la consulta dada.
    
    - query: texto de búsqueda (obligatorio)
    - max_results: número máximo de resultados (1-10)
    
    Usa esta herramienta cuando necesites:
    - información de actualidad
    - datos que no estén en la base RAG local
    - verificar hechos en la web
    """
    if not query or not str(query).strip():
        return "Error: 'query' no puede estar vacío."
    if not isinstance(max_results, int) or max_results < 1 or max_results > 10:
        return "Error: 'max_results' debe ser un entero entre 1 y 10."
    if not os.getenv("TAVILY_API_KEY"):
        return "Error: TAVILY_API_KEY no está configurada en el entorno."

    try:
        search = TavilySearch(max_results=max_results)
        result = search.invoke(str(query).strip())
        # Normaliza a texto para el mensaje de herramienta
        try:
            return json.dumps(result, ensure_ascii=False)
        except Exception:
            return str(result)
    except Exception as e:
        return f"Error en Tavily: {str(e)}"