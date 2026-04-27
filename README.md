# 💧 Controle de Níveis de Água  

[![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python)](https://www.python.org/)  
[![GitHub](https://img.shields.io/badge/GitHub-Repo-black?logo=github)](https://github.com/)  
![Monitoramento](https://img.shields.io/badge/Monitoramento-Água-blue?logo=water)

---

## 📋 Sobre o Projeto  

O **Controle de Níveis de Água** é um sistema desenvolvido em Python para monitorar o nível de água de um reservatório.  

O programa é executado no terminal e exibe mensagens de alerta com cores diferentes, facilitando a identificação do estado do reservatório. Para isso, utiliza a biblioteca **colorama**, que permite destacar cada situação com uma cor específica.

---

## ⚙️ Lógica Utilizada  

O sistema classifica o nível da água com base na quantidade informada (em litros), seguindo faixas de valores:

- Até 20 litros → 🔴 Nível muito baixo (CRÍTICO)  
- Até 40 litros → 🟡 Nível baixo  
- Até 70 litros → 🟢 Nível médio  
- Até 90 litros → 🔵 Nível alto  
- Acima de 90 litros → 🟣 Nível muito alto (ALERTA)  

---

## ▶️ Como Executar  

1. Clone o repositório:  
```bash
git clone https://github.com/seu-usuario/controle-nivel-agua.git
cd controle-nivel-agua
