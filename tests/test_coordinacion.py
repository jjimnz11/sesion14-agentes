"""Compruebo las fronteras entre agentes sin consumir llamadas al modelo."""
from types import SimpleNamespace
import pytest
from comun import Registro, evaluar, comprobar_notas
from equipo_langgraph import construir

class ModeloPrueba:
    def __init__(self, notas='Las listas cambian [1]. Las tuplas son inmutables [2].'):
        self.entradas = []
        self.notas = notas

    def invoke(self, mensajes):
        self.entradas.append(mensajes)
        return SimpleNamespace(content=self.notas if len(self.entradas) == 1 else '## Diferencias\n[1] [2] ' + 'palabra ' * 90 + '\n## Mi elección\nEjemplo.')


def test_langgraph_transfiere_notas_sin_alterarlas():
    modelo = ModeloPrueba()
    registro = Registro()
    final = construir(modelo, registro).invoke({'tarea': 'Comparo listas y tuplas'})
    assert len(modelo.entradas) == 2
    assert final['notas'] == modelo.notas
    assert registro.eventos[1]['notas'] == registro.eventos[2]['notas_recibidas']
    assert modelo.notas in modelo.entradas[1][1][1]
    assert final['fuentes'] not in modelo.entradas[1][1][1]
    assert [e['agente'] for e in registro.eventos] == ['investigador', 'investigador', 'redactor', 'redactor']


def test_langgraph_no_redacta_si_falla_investigacion():
    modelo = ModeloPrueba(notas='')
    with pytest.raises(ValueError):
        construir(modelo, Registro()).invoke({'tarea': 'Comparo listas y tuplas'})
    assert len(modelo.entradas) == 1


def test_crewai_declara_dependencia_y_roles():
    from crewai import LLM, Process
    from equipo_crewai import construir as construir_crew
    crew, investigar, redactar = construir_crew(LLM(model='ollama_chat/llama3.1'), Registro())
    assert crew.process == Process.sequential
    assert len(crew.agents) == 2
    assert redactar.context == [investigar]
    assert len(investigar.agent.tools) == 1
    assert not redactar.agent.tools
    assert all(not agente.allow_delegation for agente in crew.agents)


def test_notas_sin_fuentes_no_pasan():
    with pytest.raises(ValueError):
        comprobar_notas('Una afirmación sin citas')


def test_cita_desconocida_no_pasa():
    resultado = evaluar('## Diferencias\nDato [1] [2] [9]\n## Mi elección\n' + 'palabra ' * 90)
    assert not resultado['citas_validas']


def test_resumen_largo_no_pasa():
    assert not evaluar('palabra ' * 321)['extension_correcta']


def test_indices_de_python_no_se_confunden_con_citas():
    texto = '## Diferencias\n[1] [2] Uso `mi_lista[0]`.\n## Mi elección\n' + 'palabra ' * 90
    assert evaluar(texto)['citas_validas']


def test_redactor_corrige_una_cita_ausente():
    class ModeloConCorreccion(ModeloPrueba):
        def invoke(self, mensajes):
            respuesta = super().invoke(mensajes)
            if len(self.entradas) == 2:
                respuesta.content = 'Borrador sin citas'
            return respuesta
    modelo = ModeloConCorreccion()
    registro = Registro()
    construir(modelo, registro).invoke({'tarea': 'Comparo listas y tuplas'})
    assert registro.llamadas == 3
    assert any(e['accion'] == 'corrijo el formato del borrador' for e in registro.eventos)


def test_correcciones_tienen_un_limite():
    class ModeloIncorrecto(ModeloPrueba):
        def invoke(self, mensajes):
            respuesta = super().invoke(mensajes)
            if len(self.entradas) > 1:
                respuesta.content = 'Siempre incorrecto'
            return respuesta
    modelo = ModeloIncorrecto()
    with pytest.raises(ValueError, match='dos correcciones'):
        construir(modelo, Registro()).invoke({'tarea': 'Comparo listas y tuplas'})
    assert len(modelo.entradas) == 4


def test_crewai_conserva_notas_al_pedir_correccion():
    from crewai import LLM
    from crewai.tasks.task_output import TaskOutput
    from equipo_crewai import construir as construir_crew
    _, investigar, redactar = construir_crew(LLM(model='ollama_chat/llama3.2:3b'), Registro())
    notas = 'Listas mutables [1]. Tuplas inmutables [2].'
    investigar.output = TaskOutput(description='Investigación', raw=notas, agent='Investigador')
    correcto, comentario = redactar.guardrail(TaskOutput(description='Resumen', raw='Sin citas', agent='Redactor'))
    assert not correcto
    assert notas in comentario
