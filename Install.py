#Create Virtual Environment: py -m venv .venv
#Activate Virtual Environment: .venv\Scripts\activate
#Deactivate Virtual Environment:  deactivate


import subprocess
import sys

#def env(env_name):
#    subprocess.call({sys.executable, '-m', 'venv', env_name})

#env('.venv')

#def act(act_name):
#    subprocess.call({sys.executable, '.venv\\Scripts\\', act_name})

#act('activate')

def install(name):
    subprocess.call([sys.executable, '-m', 'pip', 'install', '-r', name])

install('requirements.txt')

from pip import _internal
_internal.main(['list'])