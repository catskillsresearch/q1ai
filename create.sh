#github token
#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

sudo apt update
sudo add-apt-repository ppa:deadsnakes/ppa
sudo apt update
sudo apt install python3.11
sudo apt install python3.11-venv python3.11-dev python3.11-distutils python3.11-gdbm python3.11-tk python3.11-lib2to3
python3.11 -m venv q1ai
. q1ai/bin/activate
pip install --upgrade pip
pip install poetry pandas matplotlib graphviz sphinx sphinxcontrib-bibtex sphinxcontrib-fulltoc pybtex-apa-style scipy seaborn scikit-learn omegaconf ipykernel
pip install --upgrade pip
python -m ipykernel install --user --name=q1ai
pip install --upgrade jupyter ipywidgets
pip install jupyter_nbextensions_configurator
pip install jupyterlab graphcat pygraphviz pickleshare
cd metac-bot-template
poetry install
pip install fireducks

