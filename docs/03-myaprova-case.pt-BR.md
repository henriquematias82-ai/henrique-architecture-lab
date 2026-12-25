# MyAprova: da fábrica de agentes à engenharia de software

O MyAprova é uma aplicação corporativa de aprovação, construída em Microsoft Power Platform. Foi desenvolvido integralmente com uma fábrica de agentes de IA, sob minha responsabilidade de arquitetura e definição de requisitos. A solução entrou em produção em julho de 2026, conforme meu registro da época, e passou a evoluir de forma incremental.

## Arquitetura e método

A arquitetura utiliza Power Apps Canvas como camada de interação, Power Automate como camada de processamento e integração e SharePoint como persistência. O trabalho foi organizado em torno do processo de negócio, das especificações, das dependências técnicas e dos critérios de aceite. O versionamento, os diffs, os scripts de construção e os testes foram parte do processo de evolução.

A fábrica de agentes não substitui as decisões de arquitetura. Ela executa atividades técnicas dentro de um processo controlado: especificação, implementação, verificação, correção e validação. Em manutenção, o objetivo não é simplesmente introduzir uma mudança, mas demonstrar que o comportamento esperado continua funcionando.

## Evidências de evolução

Em um snapshot do repositório privado de 19 de novembro de 2026, foram identificados 42 pacotes de solução distribuídos por 37 identificadores de versão, além de 21 arquivos de diferenças e 13 scripts de apoio. Os pacotes incluem candidatos, variantes e versões de teste; não representam 37 publicações em produção.

O registro contemporâneo de desenvolvimento aponta uma estimativa de aproximadamente 160 horas para preparar a aplicação e uma ordem de grandeza de 30 mil linhas de código/fórmulas. São estimativas do autor, não medições de produtividade auditadas. Não há uma comparação controlada com uma execução tradicional que permita afirmar um percentual de ganho ou ROI.

A documentação técnica registra testes no DEV com Playwright, inclusive verificações de comportamento positivo e negativo e de restrições de entrada. Também registra lacunas de teste. Esse histórico não é prova de cobertura integral nem de aprovação de todas as versões.

## Uma demonstração que qualquer pessoa pode reproduzir

Como o MyAprova é um projeto corporativo, seu código e seus dados não são publicados aqui. O [Architecture Lab](https://github.com/henriquematias82-ai/henrique-architecture-lab) contém um exercício independente com requisitos fictícios: uma ação comum deve continuar válida, enquanto uma solicitação de alterações exige justificativa. O exemplo demonstra como uma alteração incorreta pode passar pela verificação de escopo, mas falhar na aceitação; e como a adulteração do próprio teste é bloqueada.

O laboratório executou 17 testes automatizados e os três cenários esperados. Trata-se de um exemplo local determinístico, sem chamadas reais a Claude, GPT ou Gemini. Ele ilustra o princípio de qualidade que aplico à engenharia, não reproduz o código ou comprova o comportamento do MyAprova em produção.

**Aprendizado:** o valor da IA em engenharia não está apenas no código que gera. Está na capacidade de entregar alterações rastreáveis, verificáveis e aderentes ao negócio.

## Publicação científica relacionada

Estudo documental retrospectivo de sete aplicações Power Platform, sobre a evolução da engenharia de software assistida por IA para uma fábrica de agentes. Preprint de acesso aberto, ainda não revisado por pares.

Matias, H. (2026). *Da prática individual à fábrica agêntica: evolução de uma metodologia adaptativa de engenharia de software low-code assistida por inteligência artificial*. Preprint, Zenodo. https://doi.org/10.5281/zenodo.25618762
