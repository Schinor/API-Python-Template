# FastAPI CSR Template (PostgreSQL + Docker)

Este é um **template profissional** para desenvolvimento de APIs RESTful utilizando **FastAPI**, **PostgreSQL** e **SQLAlchemy**.

A arquitetura segue o padrão **CSR (Controller-Service-Repository)**, focado em desacoplar a regra de negócios da camada de banco de dados e da camada HTTP, facilitando manutenção, testes e escalabilidade.

---

### O Arquivo `README.md`

*(Copie o conteúdo abaixo e salve na raiz do seu projeto)*

```markdown
# FastAPI CSR Template (PostgreSQL)

Este repositório é um template base para desenvolvimento de APIs RESTful utilizando **FastAPI**, **PostgreSQL** e **SQLAlchemy**.

A arquitetura segue o padrão **CSR (Controller-Service-Repository)**, focado em desacoplar a regra de negócios da camada de banco de dados e da camada HTTP, facilitando a manutenção, testes e escalabilidade.

## 🏗 Arquitetura

O projeto é organizado em camadas com responsabilidades estritas:

```mermaid
graph LR
    A[Client] -->|HTTP Request| B(Controller / API)
    B -->|DTOs| C{Service / Business Logic}
    C -->|Domain Models| D[Repository / Data Access]
    D -->|SQL| E[(PostgreSQL)]

```

1. **Controller (`api/`)**: Recebe a requisição HTTP, valida os dados de entrada (Pydantic) e chama o Service. **Não contém regra de negócio.**
2. **Service (`services/`)**: Contém toda a lógica de negócio (cálculos, validações lógicas, integrações). **Não sabe que o HTTP existe.**
3. **Repository (`repositories/`)**: Executa as queries no banco de dados. **Não contém regra de negócio.**
4. **Model (`models/`)**: Representação das tabelas do banco (SQLAlchemy).
5. **Schema (`schemas/`)**: Representação dos dados trafegados (Pydantic).

---

## 🚀 Como Rodar

### Opção 1: Com Docker Compose (Recomendado ⭐)

**Pré-requisitos:**
- Docker e Docker Compose instalados

**Passos:**

```bash
# 1. Clonar o repositório
git clone https://github.com/generic-user/API-Python-Template.git
cd API-Python-Template

# 2. Copiar arquivo de configuração
cp .env.example .env

# 3. Subir containers
docker-compose up -d

# 4. Verificar se está rodando
docker-compose ps

# 5. Acessar a API
# Abrir no navegador: http://localhost:8000/docs
```

**Parar os containers:**
```bash
docker-compose down
```

---

### Opção 2: Localmente (Desenvolvimento sem Docker)

**Pré-requisitos:**
- Python 3.11+
- PostgreSQL rodando localmente

**Passos:**

```bash
# 1. Clonar repositório
git clone https://github.com/generic-user/API-Python-Template.git
cd API-Python-Template

# 2. Criar ambiente virtual
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Copiar configuração
cp .env.example .env
# Editar .env e mudar para: DATABASE_URL=postgresql://user:password@localhost:5432/dbname

# 4. Instalar dependências
pip install -r requirements.txt

# 5. Rodar a API
uvicorn app.main:app --reload

# 6. Acessar http://localhost:8000/docs
```

---

## 🛠 Guia de Desenvolvimento (Como adicionar uma nova feature)

Para adicionar uma nova entidade (ex: `Product`), siga este fluxo:

### 1. Model (Tabela)

Crie `app/models/product_model.py`. Defina as colunas do banco.

```python
class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    price = Column(Float)

```

### 2. Schema (Validação)

Crie `app/schemas/product_schema.py`. Defina o que entra e sai da API.

```python
class ProductCreate(BaseModel):
    name: str
    price: float

```

### 3. Repository (Banco)

Crie `app/repositories/product_repository.py`. Adicione os métodos de acesso (CRUD).

```python
def create(self, product: ProductCreate):
    # Apenas insere no banco, sem validações de negócio
    db_product = Product(**product.dict())
    self.db.add(db_product)
    ...

```

### 4. Service (Lógica)

Crie `app/services/product_service.py`. Adicione as regras.

```python
def create_product(self, product_data):
    if product_data.price < 0:
        raise ValueError("Preço não pode ser negativo")
    return self.repo.create(product_data)

```

### 5. Controller (Rota)

Crie `app/api/v1/endpoints/products.py`. Conecte tudo.

```python
@router.post("/")
def create(item: ProductCreate, db=Depends(get_db)):
    try:
        return service.create_product(item)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

```

### 6. Registrar a Rota

No arquivo `app/main.py` (ou `app/api/v1/router.py`), inclua o novo router:

```python
api_router.include_router(products.router, prefix="/products", tags=["products"])

```

---

## 📂 Estrutura de Pastas

```text
app/
├── api/            # Controllers (Rotas)
├── core/           # Configurações (DB, Env vars)
├── models/         # Tabelas (SQLAlchemy)
├── repositories/   # Acesso ao Banco (CRUD puro)
├── schemas/        # Serializers (Pydantic)
├── services/       # Regras de Negócio
└── main.py         # App Entrypoint

```

```

---

### Análise Estratégica do Template

Aqui está a explicação "por trás das câmeras" sobre onde essa estrutura vai te ajudar e onde ela pode te atrapalhar.

#### ✅ Onde esse template é EXCELENTE (Sweet Spot)

1.  **Aplicações de Médio Porte:** Projetos que têm regras de negócio claras (ex: E-commerces, Sistemas de Gestão, Dashboards). A separação impede que o código vire uma "macarronada".
2.  **Trabalho em Equipe:** Como as responsabilidades são separadas, é difícil um desenvolvedor quebra a query do banco enquanto mexe na validação do HTTP. O código fica previsível.
3.  **Testabilidade:**
    * Quer testar a regra de imposto? Teste apenas o `Service` (sem precisar subir o banco de dados, usando Mocks para o Repository).
    * Quer testar a query complexa? Teste apenas o `Repository`.
4.  **Manutenção a Longo Prazo:** Se amanhã você quiser trocar o FastAPI pelo Flask ou Django Ninja, você só joga fora a pasta `api/`. Toda a sua lógica (`services/`) e acesso a dados (`repositories/`) permanecem intactos.

#### ❌ Onde esse template NÃO SUPRE as necessidades

1.  **Microsserviços Extremamente Simples (CRUDs burros):**
    * Se a API só serve para salvar e ler dados sem nenhuma validação (ex: um serviço de log), criar 4 arquivos (Model, Schema, Repo, Service) para cada tabela é *Overengineering* (complexidade desnecessária). Nesses casos, fazer a query direto na rota é mais produtivo.
2.  **Sistemas Monolíticos Gigantescos (Enterprise):**
    * Se o sistema crescer a ponto de ter 200 tabelas, essa estrutura pode ficar bagunçada. Nesse nível, você precisaria evoluir para **Clean Architecture** (Inversão de Dependência completa) ou **DDD (Domain-Driven Design)**, onde o sistema é dividido por Contextos (ex: pasta `Billing`, pasta `Inventory`) e não por camadas técnicas.
3.  **Alta Performance Extrema (Low Latency):**
    * A camada de abstração do ORM (SQLAlchemy) e a passagem de dados entre Controller -> Service -> Repository adiciona um overhead (milissegundos) de processamento. Para sistemas de trading de alta frequência ou processamento de tempo real massivo, SQL puro direto na rota (ou Go/Rust) seria melhor.
4.  **GraphQL:**
    * Este template é desenhado para REST. O GraphQL tem uma arquitetura própria (Resolvers) que, embora possa usar Services, muda drasticamente a forma como o Controller e os Schemas funcionam.

```