"""Ejecuto ambos equipos por orden y compruebo las evidencias finales."""
import subprocess
import sys
from comun import ROOT

if __name__ == '__main__':
    for script in ('equipo_langgraph.py', 'equipo_crewai.py', 'verificar_resultados.py'):
        print(f'\nEjecuto {script}', flush=True)
        subprocess.run([sys.executable, str(ROOT / script)], cwd=ROOT, check=True)
