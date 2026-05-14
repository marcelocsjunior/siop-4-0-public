# Deploy local

## Linux/macOS

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

## Deploy em servidor Linux

Exemplo genérico:

```bash
sudo mkdir -p /opt/siop-public
sudo chown -R $USER:$USER /opt/siop-public

cd /opt/siop-public
git clone https://github.com/marcelocsjunior/siop-4-0-public.git .
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

streamlit run app.py --server.address 0.0.0.0 --server.port 8501 --server.headless true
```

Este documento não inclui IPs, domínios, usuários ou caminhos de produção reais.
