# 🩺 Previsão de Diabetes com Machine Learning

Este projeto utiliza técnicas de Machine Learning para prever a probabilidade de um paciente ter diabetes, com base no famoso dataset público **Pima Indians Diabetes**.

O objetivo é treinar um modelo supervisionado, gerar previsões e exportar os resultados completos em Excel.

---

## 📁 Estrutura do Projeto

exercicioML_github/
│
├── README.md
├── requirements.txt
│
├── data/
│ ├── diabetes.xlsx
│ └── resultados_diabetes.xlsx # arquivo gerado automaticamente
│
└── src/
├── init.py
└── pipeline_diabetes.py # código principal


## 🔍 Descrição do Projeto

O pipeline realiza:

1. **Carregamento dos dados**
2. **Pré-processamento**
3. **Divisão entre treino e teste**
4. **Treinamento do modelo**
5. **Avaliação do modelo**
6. **Geração de arquivo Excel com:**
   - Valores reais  
   - Valores previstos  
   - Probabilidades  
   - Acerto ou erro do modelo  

Esse arquivo é salvo automaticamente em:

/data/resultados_diabetes.xlsx

---

## 🧠 Algoritmo Utilizado

- **Random Forest Classifier**

Escolhido por ser rápido, robusto e funcionar bem mesmo sem muito pré-processamento.

---

## 📦 Como Executar o Projeto

### 1. Clone este repositório
```bash
git clone https://github.com/Guilhermeeduardo/machine-learning-projects.git
2. Instale as dependências
bash
Copiar código
pip install -r requirements.txt
3. Execute o pipeline
bash
Copiar código
python src/pipeline_diabetes.py