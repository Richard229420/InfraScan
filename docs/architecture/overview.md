# Arquitetura

Monólito modular com fronteiras Ports and Adapters. CLI -> aplicação -> domínio; infraestrutura implementa contratos do núcleo. Shared contém recursos transversais sem regras de negócio. A composição das dependências será feita na fronteira de entrada. SQLite local, JSON e adaptadores Linux são planejados, não implementados. PostgreSQL e agentes autenticados são expansões posteriores.
