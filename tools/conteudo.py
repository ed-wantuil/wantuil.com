"""Conteúdo do site da Wantuil. Tudo que é texto fica aqui; o build.py só monta as páginas."""

EMPRESA = dict(
    razao="WANTUIL SERVICOS EM TECNOLOGIA LTDA", cnpj="42.250.859/0001-07",
    fundador="Edmar Wantuil Silva Junior",
    email="contato@wantuil.com", fone="+55 34 99214-2011", fone_e164="+5534992142011",
    whatsapp="https://wa.me/5534992142011",
    github="https://github.com/ed-wantuil", linkedin="https://www.linkedin.com/in/ed-wantuil/",
    youtube="https://www.youtube.com/@ed-wantuil", devto="https://dev.to/ed-wantuil",
)
HOME = {"pt": "/", "en": "/en/", "es": "/es/"}

ESTAGIOS = {
    "producao":        dict(pt="Em produção", en="In production", es="En producción",
                            explica="Tem clientes usando no dia a dia."),
    "desenvolvimento": dict(pt="Em desenvolvimento", en="In development", es="En desarrollo",
                            explica="Já funciona em demonstração, com dados fictícios, mas ainda não atende clientes."),
    "inicial":         dict(pt="Em desenvolvimento · fase inicial", en="In development · early stage", es="En desarrollo · fase inicial",
                            explica="Conceito definido e desenvolvimento começando; ainda não há versão para demonstrar."),
    "experimental":    dict(pt="Experimental", en="Experimental", es="Experimental",
                            explica="Primeira versão em uso interno; pode mudar bastante."),
}

V = '<svg class="visto" viewBox="0 0 100 100" aria-hidden="true"><polyline pathLength="1" points="22,52 42,76 80,22" fill="none" stroke="currentColor" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/></svg>'

# ---------------------------------------------------------------------------------- produtos
PRODUTOS = [
 dict(slug="saluslabs", nome="SalusLabs", genero="m", estagio="producao", site="https://saluslabs.tech",
  linha=dict(pt="Conciliação de contas para clínicas.", en="Account reconciliation for medical clinics.", es="Conciliación de cuentas para clínicas."),
  resumo=dict(
   pt="Cruza a produção da clínica com os arquivos TISS das operadoras, aponta as glosas, gera o fechamento de repasse por profissional e ajuda a contestar glosas com redação assistida por IA.",
   en="Matches what the clinic produced against the TISS files sent by health insurers, flags denied claims, closes the monthly payout per professional and helps write appeals with AI-assisted drafting.",
   es="Cruza la producción de la clínica con los archivos TISS de las aseguradoras, señala las glosas, genera el cierre de pagos por profesional y ayuda a impugnarlas con redacción asistida por IA."),
  pontos=dict(
   pt=["Aponta o que foi produzido e não foi pago", "Fecha o repasse de cada profissional", "Ajuda a redigir a contestação da glosa"],
   en=["Shows what was produced but not paid", "Closes each professional's payout", "Helps draft the appeal for denied claims"],
   es=["Muestra lo producido que no fue pagado", "Cierra el pago de cada profesional", "Ayuda a redactar la impugnación de la glosa"]),
  mock=f'''<div aria-hidden="true" class="mock mock-tabela"><div class="mock-topo"><b>Fechamento de março</b><span>conciliação</span></div>
<table><thead><tr><th>Guia</th><th>Produzido</th><th>Pago</th><th></th></tr></thead><tbody>
<tr><td>0001</td><td>R$ 320,00</td><td>R$ 320,00</td><td class="ok">{V}</td></tr>
<tr class="glosa"><td>0002</td><td>R$ 480,00</td><td>R$ 0,00</td><td><span>Glosa</span></td></tr>
<tr><td>0003</td><td>R$ 150,00</td><td>R$ 150,00</td><td class="ok">{V}</td></tr>
<tr><td>0004</td><td>R$ 210,00</td><td>R$ 210,00</td><td class="ok">{V}</td></tr></tbody></table>
<p class="mock-status">{V} Repasse por profissional fechado</p></div>''',
  detalhe=dict(
   problema_titulo="A clínica atende, fatura e nem sempre recebe.",
   problema=["Todo mês a clínica envia a produção às operadoras de saúde e recebe de volta demonstrativos que nem sempre batem com o que foi atendido. Parte do valor é glosada, isto é, recusada pela operadora.",
             "Conferir guia por guia em planilha toma dias, e as glosas que ninguém contesta viram dinheiro perdido. O fechamento do repasse de cada profissional depende dessa conferência."],
   faz_titulo="Da produção ao repasse, conferido.",
   faz=[("Conciliação", "Cruza a produção da clínica com os arquivos TISS devolvidos pelas operadoras e mostra, guia por guia, o que foi pago, o que faltou e o que foi glosado."),
        ("Glosas", "Lista as glosas com motivo e valor, para a clínica decidir o que contestar e acompanhar o que já foi recuperado."),
        ("Repasse", "Gera o fechamento de repasse por profissional, com o detalhe de cada atendimento."),
        ("Contestação", "Ajuda a redigir o recurso de glosa com redação assistida por IA. A pessoa responsável revisa e decide o que enviar.")],
   como_titulo="Um fechamento, passo a passo.",
   como=["A clínica importa a produção do período.", "Os demonstrativos das operadoras entram no formato TISS.", "O SalusLabs cruza as duas pontas e aponta as diferenças.",
         "A equipe revisa as glosas e contesta as indevidas.", "O repasse de cada profissional é fechado."],
   estagio=["O SalusLabs está em produção e é usado por clínicas no fechamento mensal. O acesso é feito em <a href=\"https://saluslabs.tech\" rel=\"noopener\">saluslabs.tech</a>.",
            "Para conhecer ou contratar, fale com a Wantuil pelos canais de contato desta página."])),

 dict(slug="guida", nome="Guida", genero="f", estagio="desenvolvimento",
  linha=dict(pt="Assistente virtual para a secretaria de clínicas e consultórios.", en="A virtual assistant for the front desk of clinics and medical offices.", es="Asistente virtual para la secretaría de clínicas y consultorios."),
  resumo=dict(
   pt="Uma assistente com agentes de IA que cuida de agendamento, autorização de convênio (guias TISS) e solicitação de exames, trabalhando junto com a secretária humana, que continua no comando.",
   en="An assistant powered by AI agents that handles scheduling, insurance pre-authorization (TISS forms) and exam requests, working alongside the human secretary, who stays in charge.",
   es="Una asistente con agentes de IA que se encarga de la agenda, la autorización del seguro (guías TISS) y la solicitud de exámenes, junto a la secretaria humana, que sigue al mando."),
  pontos=dict(
   pt=["Pede a autorização ao convênio e acompanha a resposta", "Agenda, confirma e remarca com o paciente", "Nunca se passa por pessoa nem dá orientação médica"],
   en=["Requests insurance authorization and follows up", "Schedules, confirms and reschedules with patients", "Never pretends to be human or gives medical advice"],
   es=["Pide la autorización al seguro y hace el seguimiento", "Agenda, confirma y reprograma con el paciente", "Nunca se hace pasar por persona ni da orientación médica"]),
  mock=f'''<div aria-hidden="true" class="mock mock-chat"><div class="mock-topo"><b>Guida</b><span>assistente virtual da clínica</span></div>
<p class="bal bal-e">Oi! O doutor pediu um exame. Como eu marco?</p>
<p class="bal bal-d">Olá! Sou a Guida, assistente virtual da clínica. Já pedi a autorização ao seu convênio.</p>
<p class="mock-status">{V} Autorização aprovada</p>
<p class="bal bal-d">Tenho três horários: terça 9h, quarta 14h ou sexta 8h.</p>
<p class="bal bal-e">Quarta, 14h.</p></div>''',
  detalhe=dict(
   problema_titulo="A secretária passa o dia entre o telefone, a agenda e o portal do convênio.",
   problema=["A secretaria de uma clínica vive de tarefas repetitivas e espalhadas: mensagens, telefone, agenda, o portal de cada convênio e os pedidos de exame.",
             "É um trabalho lento e sujeito a erro. Quem paga a conta é o paciente, que espera, e o médico, que perde consultas."],
   faz_titulo="Quatro frentes da secretaria, uma assistente.",
   faz=[("Agendamento", "Marca consultas, confirma, remarca, mantém a fila de espera e envia lembretes."),
        ("Autorização", "Pede a autorização de procedimentos aos convênios, com a guia no padrão TISS, e acompanha até a resposta."),
        ("Exames", "Solicita e agenda exames e envia ao paciente o preparo aprovado pela equipe da clínica."),
        ("Cadastro", "Cadastra o paciente e confere os dados da carteirinha do convênio.")],
   como_titulo="A pessoa aprova; a Guida executa.",
   como=["O pedido médico chega pela recepção ou por mensagem do próprio médico.", "A Guida transcreve o pedido e aponta as pendências: campo faltando, carteirinha vencida, pedido sem assinatura.",
         "A secretária confere, corrige o que for preciso e aprova o envio.", "A Guida monta a guia, envia ao convênio e acompanha a resposta.",
         "Autorizado, ela oferece horários ao paciente e envia o preparo do exame."],
   regras_olho="Princípios", regras_titulo="Regras que nenhuma funcionalidade pode violar.",
   regras=["<strong>Nunca se passa por pessoa.</strong> A Guida se apresenta como assistente virtual e confirma que é uma IA sempre que perguntam.",
           "<strong>Não faz triagem clínica nem dá orientação médica.</strong> O trabalho dela é administrativo; sintomas e condutas vão para um profissional de saúde.",
           "<strong>Sempre existe uma pessoa responsável.</strong> O que a Guida não resolve com segurança vai para a secretária, com o contexto completo.",
           "<strong>Dados de saúde são dados sensíveis.</strong> Coleta só o necessário, registra quem acessou o quê e segue a LGPD.",
           "<strong>Tudo fica registrado.</strong> Cada ação fica no histórico, com o que foi feito e por quê."],
   estagio=["A Guida está em desenvolvimento. Hoje existe uma versão de demonstração que cobre, de ponta a ponta, a autorização de convênio e a solicitação de exame.",
            "Essa versão é usada só com dados fictícios, para validar o fluxo com secretárias e médicos. A Guida ainda não atende pacientes reais nem está à venda."])),

 dict(slug="zelvo", nome="Zelvo", genero="m", estagio="inicial",
  linha=dict(pt="Gestão de trabalho e conhecimento com agentes de IA.", en="Work and knowledge management with AI agents.", es="Gestión del trabajo y del conocimiento con agentes de IA."),
  resumo=dict(
   pt="Chamados, projetos e base de conhecimento num lugar só, com agentes de IA que resolvem ou ajudam a resolver as demandas e mantêm a documentação viva. Foco inicial em operadoras de saúde.",
   en="Tickets, projects and a knowledge base in one place, with AI agents that solve or help solve requests and keep the documentation alive. First focus: health insurers.",
   es="Tickets, proyectos y base de conocimiento en un solo lugar, con agentes de IA que resuelven o ayudan a resolver las demandas y mantienen viva la documentación. Foco inicial: aseguradoras de salud."),
  pontos=dict(
   pt=["Chamados e projetos com agentes trabalhando junto", "Base de conhecimento atualizada com a ajuda de agentes", "Pensado para as regras do setor de saúde e a LGPD"],
   en=["Tickets and projects with agents working alongside people", "A knowledge base kept up to date with help from agents", "Designed for healthcare regulation and data protection law"],
   es=["Tickets y proyectos con agentes trabajando junto a las personas", "Base de conocimiento actualizada con ayuda de agentes", "Pensado para la regulación de salud y la protección de datos"]),
  mock=f'''<div aria-hidden="true" class="mock mock-chamado"><div class="mock-topo"><b>Chamado 128</b><span>prazo: hoje</span></div>
<p class="mock-titulo">Beneficiário pede reanálise de uma autorização</p>
<div class="agente"><b>Agente</b><p>Encontrei a regra na base de conhecimento e montei a resposta. Falta a sua aprovação.</p></div>
<ul class="mock-tags"><li>Resposta sugerida</li><li>Documentação atualizada</li></ul>
<p class="mock-status">{V} Aprovado por você</p></div>''',
  detalhe=dict(
   problema_titulo="A demanda chega por um lado e o conhecimento para resolver está em outro.",
   problema=["Em operações com muito atendimento e muita regra, como as operadoras de saúde, cada chamado exige consultar normas, contratos e decisões anteriores que ficam espalhados.",
             "A documentação envelhece rápido, e quem resolve as demandas gasta mais tempo procurando a resposta do que respondendo."],
   faz_titulo="Trabalho e conhecimento no mesmo lugar.",
   faz=[("Chamados", "As demandas entram, são classificadas e ganham uma resposta sugerida por um agente, para a pessoa responsável aprovar ou ajustar."),
        ("Projetos", "Acompanhamento de projetos e tarefas, com os agentes cuidando do que é repetitivo."),
        ("Base de conhecimento", "A documentação é atualizada a partir do que foi resolvido, em vez de depender de alguém lembrar de escrever."),
        ("Regras do setor", "Foco inicial em operadoras de saúde, com atenção às exigências regulatórias e à LGPD.")],
   como_titulo="A ideia, em quatro passos.",
   como=["A demanda entra como chamado ou tarefa de projeto.", "Um agente busca o que já se sabe sobre o assunto na base de conhecimento.",
         "Ele propõe a resposta ou o próximo passo; a pessoa responsável aprova.", "O que foi decidido volta para a base, e a documentação fica em dia."],
   estagio=["O Zelvo está em fase inicial: o conceito e o nome estão definidos e o desenvolvimento está começando. O nome vem de <em>zelo</em> + <em>resolvo</em>.",
            "Ainda não existe versão para demonstração nem data de lançamento. Se o tema interessa à sua operação, fale com a Wantuil."])),

 dict(slug="refaz-ai", nome="Refaz Aí", genero="m", estagio="experimental",
  linha=dict(pt="Automação de tarefas repetitivas por gravação.", en="Automation of repetitive tasks by recording.", es="Automatización de tareas repetitivas por grabación."),
  resumo=dict(
   pt="Grave uma tarefa num navegador uma vez e depois é só pedir para refazer. Para quem repete toda semana os mesmos cliques num portal ou sistema.",
   en="Record a task in a browser once, then just ask for it to be done again. For anyone who repeats the same clicks on a portal or system every week.",
   es="Graba una tarea en un navegador una vez y luego solo pide que se repita. Para quien repite cada semana los mismos clics en un portal o sistema."),
  pontos=dict(
   pt=["Grava a tarefa enquanto você faz", "Pede confirmação antes de pagar, enviar ou excluir", "Projetado para não gravar senhas no roteiro"],
   en=["Records the task while you do it", "Asks for confirmation before paying, sending or deleting", "Designed not to record passwords in the script"],
   es=["Graba la tarea mientras la haces", "Pide confirmación antes de pagar, enviar o eliminar", "Diseñado para no grabar contraseñas en el guion"]),
  mock=f'''<div aria-hidden="true" class="mock mock-nav"><div class="mock-topo"><i class="rec"></i><b>Gravando</b><span>portal de um fornecedor</span></div>
<ol><li>{V}<span>Abrir o portal e entrar</span></li><li>{V}<span>Preencher o formulário do mês</span></li><li>{V}<span>Baixar o comprovante</span></li></ol>
<p class="mock-botao">Refaz aí</p></div>''',
  detalhe=dict(
   problema_titulo="Toda semana, os mesmos cliques no mesmo portal.",
   problema=["Muita rotina de escritório acontece em sites que não oferecem integração: entrar, preencher o mesmo formulário, baixar o mesmo arquivo.",
             "Automatizar isso costuma exigir um programador. O Refaz Aí parte do contrário: quem sabe fazer a tarefa grava uma vez."],
   faz_titulo="Gravar, salvar e refazer.",
   faz=[("Gravação", "Você faz a tarefa num navegador compartilhado e cada passo é registrado, com mais de uma forma de encontrar cada botão ou campo."),
        ("Parâmetros", "Um valor digitado pode virar pergunta: a cada execução o Refaz Aí pede o dado que muda, como o mês ou o número do documento."),
        ("Trava de confirmação", "Passos sensíveis, como pagar, enviar ou excluir, pausam a execução e esperam a sua confirmação."),
        ("Autocorreção assistida", "Quando a página muda e um passo quebra, uma IA sugere o novo alvo. O ajuste só vale depois de aprovado por uma pessoa.")],
   como_titulo="Do primeiro clique à repetição.",
   como=["Clique em “Nova ação” e faça a tarefa normalmente.", "Revise os passos gravados e marque o que deve virar pergunta.",
         "Salve a ação.", "Quando precisar de novo, peça para refazer e acompanhe a execução passo a passo."],
   regras_olho="Cuidados", regras_titulo="O que o Refaz Aí não faz.",
   regras=["<strong>Não guarda senha no roteiro.</strong> Senhas ficam num cofre cifrado e nunca aparecem em registros, capturas de tela ou no que é enviado à IA.",
           "<strong>Não repete um pagamento por engano.</strong> Cada ação roda uma execução de cada vez.",
           "<strong>Não age na dúvida.</strong> Se o passo é sensível ou a IA não tem confiança, a execução para e pergunta."],
   estagio=["O Refaz Aí é experimental. A primeira versão grava, salva e refaz tarefas, e está em uso interno na Wantuil.",
            "Ainda não está disponível para clientes. O que está descrito aqui pode mudar."])),
]

# ---------------------------------------------------------------------------------- consultoria, sobre, privacidade
CONSULTORIA = dict(
 servicos=[
  ("Sistemas web e apps sob medida", "Do levantamento à entrega: painéis, portais, aplicativos e as rotinas que só o seu negócio tem."),
  ("Automação de rotinas", "Relatórios periódicos, emissão de notas fiscais de serviço, preenchimento de portais e outras tarefas que hoje dependem de alguém repetir."),
  ("Integrações entre sistemas", "Fazer o sistema de gestão, o financeiro e a contabilidade conversarem, sem redigitação."),
  ("Agentes de IA aplicados", "Assistentes e agentes para tarefas administrativas, com pessoa responsável, registro do que foi feito e testes de qualidade."),
  ("Faturamento em saúde", "Conciliação, glosas, repasse e o padrão TISS: o domínio em que nossos produtos nasceram."),
  ("Arquitetura e confiabilidade", "Revisão de arquitetura, testes de carga, análise de incidentes e custo de nuvem."),
 ],
 casos=[
  ("Saúde", "Relatórios de produção por profissional", "Para uma clínica de médio porte, automatizamos a montagem dos relatórios mensais de produção por médico, que antes eram feitos à mão."),
  ("Serviços", "Emissão automática de notas fiscais de serviço", "Automatizamos a emissão de notas no portal de uma prefeitura e a entrega dos arquivos à contabilidade, com conferência de uma pessoa antes do envio."),
  ("Saúde", "Integração entre prontuário e financeiro", "Um conector leva os dados de produção de um sistema de prontuário eletrônico para a conciliação financeira, sem redigitação."),
  ("Tecnologia", "Testes de qualidade para um assistente de IA", "Montamos uma bateria de testes automáticos que mede se um assistente virtual responde corretamente antes de cada nova versão."),
 ],
 para_quem=["Clínicas, consultórios e centros de diagnóstico", "Operadoras e empresas do setor de saúde", "Escritórios e empresas de serviços", "Equipes de tecnologia que precisam de reforço em arquitetura, testes ou automação"],
)

SOBRE = dict(
 empresa=["A Wantuil é uma empresa brasileira de software, com sede em Uberaba, Minas Gerais. A razão social é WANTUIL SERVICOS EM TECNOLOGIA LTDA.",
          "Desenvolvemos soluções de tecnologia para pequenas e médias empresas: sistemas web, aplicativos, automações e integrações. O foco mais forte é em saúde e serviços.",
          "Além dos projetos sob medida, a Wantuil cria e mantém produtos próprios: <a href=\"/produtos/saluslabs/\">SalusLabs</a>, <a href=\"/produtos/guida/\">Guida</a>, <a href=\"/produtos/zelvo/\">Zelvo</a> e <a href=\"/produtos/refaz-ai/\">Refaz Aí</a>.",
          "A marca resume o jeito de trabalhar: um W que termina num visto. A tarefa só está pronta quando alguém pode dar como resolvida."],
 fundador=["Conhecido como Ed Wantuil, é engenheiro de software, fundador da Wantuil e responsável pela empresa e pelos seus produtos.",
           "Publica código aberto, artigos e vídeos sobre desenvolvimento de software, testes, performance e operação de sistemas."],
 compromissos=["<strong>Dados sensíveis tratados como dados sensíveis.</strong> Buscamos coletar só o necessário e projetamos os sistemas com a LGPD em mente, principalmente quando há dados de saúde.",
               "<strong>Sempre uma pessoa responsável.</strong> Nossos agentes de IA propõem e executam; quem aprova e responde é gente.",
               "<strong>Estágio dito às claras.</strong> Cada produto traz o estágio real: em produção, em desenvolvimento ou experimental.",
               "<strong>Histórico das ações.</strong> Nossos produtos são desenhados para registrar o que o sistema fez e quando."],
)

PRIVACIDADE = [
 ("English summary", ["This website (wantuil.com) is a static site operated by WANTUIL SERVICOS EM TECNOLOGIA LTDA (CNPJ 42.250.859/0001-07), Uberaba, MG, Brazil. It sets no tracking cookies, has no forms and no user accounts. Our hosting provider (Cloudflare) may log technical data such as IP address and browser type to deliver and protect the site. Beyond that, we only process the personal data you choose to send us by email or WhatsApp, and only to reply to you. Each Wantuil product has its own terms and privacy notice. Questions: <a href=\"mailto:contato@wantuil.com\">contato@wantuil.com</a>."]),
 ("O que este site coleta", ["O wantuil.com é um site estático. Ele não tem formulários, cadastro nem área de login, e não usa cookies de rastreamento ou de publicidade.",
                             "O site é entregue pela Cloudflare, que registra dados técnicos de acesso, como endereço IP, data e hora, para manter o serviço seguro e disponível."]),
 ("Dados que você envia", ["Se você escrever para o nosso e-mail ou WhatsApp, tratamos os dados da mensagem (nome, contato e o que você contar) apenas para responder e dar andamento ao que foi pedido."]),
 ("Produtos da Wantuil", ["Cada produto tem seus próprios termos de uso e aviso de privacidade, apresentados no próprio produto. Esta página vale só para o site institucional."]),
 ("Seus direitos", ["Você pode pedir acesso, correção ou exclusão dos seus dados pessoais, conforme a Lei Geral de Proteção de Dados (Lei 13.709/2018), pelo e-mail <a href=\"mailto:contato@wantuil.com\">contato@wantuil.com</a>."]),
]

REPOS = [
 dict(nome="java-docker-samples", ling="Java", desc=dict(pt="Exemplo de aplicação Java com Spring e Gradle rodando em Docker.", en="Sample Java application with Spring and Gradle running on Docker.", es="Ejemplo de aplicación Java con Spring y Gradle en Docker.")),
 dict(nome="java-integration-tests-samples", ling="Java", desc=dict(pt="Exemplos de testes de integração em Java com JUnit, Spring Boot e Testcontainers.", en="Integration test examples in Java with JUnit, Spring Boot and Testcontainers.", es="Ejemplos de pruebas de integración en Java con JUnit, Spring Boot y Testcontainers.")),
 dict(nome="k6-load-test-example", ling="JavaScript", desc=dict(pt="Exemplo simples de teste de carga com k6.", en="A simple load test example with k6.", es="Ejemplo sencillo de prueba de carga con k6.")),
]
ARTIGOS = [
 dict(data="2026-01-12", data_pt="jan. 2026", titulo="Cloud Sem Falência: O mínimo que você precisa saber de FinOps", url="https://dev.to/ed-wantuil/cloud-sem-falencia-o-minimo-que-voce-precisa-saber-de-finops-8ao"),
 dict(data="2025-09-28", data_pt="set. 2025", titulo="Java 25: tudo que mudou desde o Java 21 em um guia prático", url="https://dev.to/ed-wantuil/java-25-tudo-que-mudou-desde-o-java-21-em-um-guia-pratico-1b5n"),
 dict(data="2025-09-21", data_pt="set. 2025", titulo="Seu Sistema Está Pronto pro Pico ou Vai Abandonar o Usuário Quando Mais Precisar?", url="https://dev.to/ed-wantuil/seu-sistema-esta-pronto-pro-pico-ou-vai-abandonar-o-usuario-quando-mais-precisar-4ogb"),
 dict(data="2025-09-14", data_pt="set. 2025", titulo="10 Passos Para Conduzir um Pós-Mortem Que Realmente Evita Novos Incidentes", url="https://dev.to/ed-wantuil/10-passos-para-conduzir-um-pos-mortem-que-realmente-evita-novos-incidentes-4795"),
 dict(data="2025-09-07", data_pt="set. 2025", titulo="Top 5 Vacilos que Desenvolvedores Cometem em uma Crise (e como evitar)", url="https://dev.to/ed-wantuil/top-5-vacilos-que-desenvolvedores-cometem-em-uma-crise-e-como-evitar-13l8"),
]

# ---------------------------------------------------------------------------------- textos por idioma
T = {
 "pt": dict(
  html_lang="pt-BR", og_locale="pt_BR", pular="Pular para o conteúdo", inicio="página inicial", nav_label="Principal", idioma="Idioma", menu="Abrir menu",
  nav=[("produtos", "Produtos", "/produtos/"), ("consultoria", "Consultoria", "/consultoria/"), ("aberto", "Código aberto", "/codigo-aberto/"), ("sobre", "Sobre", "/sobre/"), ("contato", "Contato", "/contato/")],
  url_contato="/contato/", url_produto="/produtos/{slug}/", url_consultoria="/consultoria/", url_aberto="/codigo-aberto/", url_sobre="/sobre/", url_privacidade="/privacidade/", url_blog="/blog/",
  id_produtos="produtos", id_consultoria="consultoria", id_aberto="codigo-aberto", id_sobre="sobre", id_contato="contato",
  cta_curto="Fale com a gente", slogan="Considere feito.", sede="Sede", brasil="Brasil", responsavel="Fundador e responsável", contato="Contato",
  direitos="Todos os direitos reservados.", privacidade="Política de privacidade", rodape_site="Site", rodape_produtos="Produtos", rodape_contato="Contato",
  l_razao="Razão social", l_marca="Marca", l_fone="Telefone e WhatsApp", l_atividade="Atividade", atividade="Desenvolvimento de software e consultoria em tecnologia",
  meta_titulo="Wantuil | Empresa de software para saúde e serviços",
  meta_desc="Site oficial da Wantuil (WANTUIL SERVICOS EM TECNOLOGIA LTDA, Uberaba, MG). Empresa de software que desenvolve sistemas web, apps, automações e integrações para pequenas e médias empresas e presta consultoria em tecnologia.",
  hero_olho="Empresa de software · Uberaba, MG, Brasil", hero_oficial="Site oficial",
  hero_titulo="Software que tira o trabalho repetitivo <em>da sua frente.</em>",
  hero_sub="A Wantuil é uma empresa brasileira de software. Criamos produtos próprios e desenvolvemos sistemas web, apps, automações e integrações para pequenas e médias empresas, com foco em saúde e serviços. Também prestamos consultoria em tecnologia.",
  cta_produtos="Conheça os produtos", cta_contato="Fale com a gente",
  lista_label="Exemplos de tarefas que os produtos da Wantuil resolvem", lista_titulo="Tarefas que a gente assume",
  tarefas=[("Pedir a autorização do convênio e avisar o paciente", "Guida", "guida"), ("Conciliar a produção com o que a operadora pagou", "SalusLabs", "saluslabs"),
           ("Responder o chamado e atualizar a documentação", "Zelvo", "zelvo"), ("Refazer aquela tarefa de toda semana no portal", "Refaz Aí", "refaz-ai")],
  faixa=["Sistemas web", "Apps", "Automações", "Integrações", "Agentes de IA", "Consultoria"],
  prod_olho="Produtos", prod_titulo="Quatro produtos. <em>Cada um resolve uma tarefa.</em>",
  prod_sub="Todos desenvolvidos e mantidos pela Wantuil. O estágio de cada um está indicado: em produção, em desenvolvimento ou experimental.",
  saber_mais="Saber mais", ilustracao="Ilustração da interface, com dados fictícios",
  cons_olho="Consultoria", cons_titulo="Tecnologia sob medida para <em>quem tem um negócio para tocar.</em>",
  cons_sub="Além dos produtos, desenvolvemos sistemas, automações e integrações para pequenas e médias empresas.",
  servicos=[("Sistemas web e apps", "Painéis, portais e aplicativos feitos para a rotina do seu negócio."), ("Automações", "Relatórios, notas fiscais e portais: o que hoje alguém repete toda semana."),
            ("Integrações", "Gestão, financeiro e contabilidade conversando, sem redigitação."), ("Agentes de IA", "Assistentes para tarefas administrativas, sempre com uma pessoa responsável.")],
  passos=[("Entender", "Conversamos com quem faz o trabalho hoje e medimos onde o tempo vai embora."), ("Desenhar", "Propomos a solução mais simples que resolve, com escopo e prazo combinados antes de começar."),
          ("Entregar", "Desenvolvemos em etapas curtas, com você vendo funcionar a cada uma."), ("Acompanhar", "Colocamos em uso, treinamos a equipe e seguimos junto depois da entrega.")],
  cons_cta="Ver a consultoria",
  ab_olho="Código aberto e conteúdo", ab_titulo="O que a gente aprende, <em>a gente publica.</em>", ab_sub="Exemplos de código, artigos e vídeos sobre desenvolvimento de software.",
  ab_repos="Repositórios públicos", ab_artigos="Artigos recentes", ab_cta="Ver tudo",
  sob_olho="Sobre", sob_titulo="Uma empresa de software <em>de Uberaba, Minas Gerais.</em>",
  sob_texto=["A Wantuil (WANTUIL SERVICOS EM TECNOLOGIA LTDA) desenvolve soluções de tecnologia para pequenas e médias empresas, com foco em saúde e serviços, e presta consultoria em tecnologia.",
             "Este é o site oficial da empresa. Aqui estão os nossos produtos, os serviços que prestamos e os canais de contato."],
  foto_alt="Foto de Ed Wantuil, fundador da Wantuil", fundador_papel="Ed Wantuil · fundador e responsável", sob_cta="Conhecer a empresa",
  fecho_titulo="Tem uma tarefa que não devia mais <em>depender de você?</em>", fecho_sub="Conte o que toma o tempo da sua equipe. A gente responde com um caminho.",
  voltar_blog="Voltar para o blog",
 ),
 "en": dict(
  html_lang="en", og_locale="en_US", pular="Skip to content", inicio="home", nav_label="Main", idioma="Language", menu="Open menu",
  nav=[("produtos", "Products", "/en/#products"), ("consultoria", "Consulting", "/en/#consulting"), ("aberto", "Open source", "/en/#open-source"), ("sobre", "About", "/en/#about"), ("contato", "Contact", "/en/#contact")],
  url_contato="/en/#contact", url_produto="/produtos/{slug}/", url_consultoria="/consultoria/", url_aberto="/codigo-aberto/", url_sobre="/sobre/", url_privacidade="/privacidade/", url_blog="/blog/",
  id_produtos="products", id_consultoria="consulting", id_aberto="open-source", id_sobre="about", id_contato="contact",
  cta_curto="Get in touch", slogan="Consider it done.", sede="Headquarters", brasil="Brazil", responsavel="Founder and legal representative", contato="Contact",
  direitos="All rights reserved.", privacidade="Privacy policy", rodape_site="Site", rodape_produtos="Products", rodape_contato="Contact",
  l_razao="Legal name", l_marca="Brand", l_fone="Phone and WhatsApp", l_atividade="Business", atividade="Software development and technology consulting",
  meta_titulo="Wantuil | Software company for healthcare and services",
  meta_desc="Official website of Wantuil (WANTUIL SERVICOS EM TECNOLOGIA LTDA, Uberaba, MG, Brazil). A software company that builds web systems, apps, automations and integrations for small and mid-sized businesses and provides technology consulting.",
  hero_olho="Software company · Uberaba, MG, Brazil", hero_oficial="Official website",
  hero_titulo="Software that takes repetitive work <em>off your plate.</em>",
  hero_sub="Wantuil is a Brazilian software company. We build our own products and develop web systems, apps, automations and integrations for small and mid-sized businesses, with a strong focus on healthcare and services. We also provide technology consulting.",
  cta_produtos="See our products", cta_contato="Get in touch",
  lista_label="Examples of tasks solved by Wantuil products", lista_titulo="Tasks we take on",
  tarefas=[("Request the insurance authorization and notify the patient", "Guida", "guida"), ("Reconcile what was produced with what the insurer paid", "SalusLabs", "saluslabs"),
           ("Answer the ticket and update the documentation", "Zelvo", "zelvo"), ("Redo that weekly task on the web portal", "Refaz Aí", "refaz-ai")],
  faixa=["Web systems", "Apps", "Automation", "Integrations", "AI agents", "Consulting"],
  prod_olho="Products", prod_titulo="Four products. <em>Each one gets a task done.</em>",
  prod_sub="All of them are developed and maintained by Wantuil. Each product shows its real stage: in production, in development or experimental.",
  saber_mais="Full page (in Portuguese)", ilustracao="Interface illustration with fictitious data (the products are in Portuguese)",
  cons_olho="Consulting", cons_titulo="Custom technology for <em>people with a business to run.</em>",
  cons_sub="Besides our products, we build systems, automations and integrations for small and mid-sized businesses.",
  servicos=[("Web systems and apps", "Dashboards, portals and apps built around the way your business works."), ("Automation", "Reports, invoices and web portals: whatever someone repeats every week today."),
            ("Integrations", "Management, finance and accounting systems talking to each other, with no retyping."), ("AI agents", "Assistants for administrative work, always with a person in charge.")],
  passos=[("Understand", "We talk to the people doing the work today and measure where the time goes."), ("Design", "We propose the simplest solution that works, with scope and schedule agreed before we start."),
          ("Deliver", "We build in short stages, and you see it working at each one."), ("Support", "We roll it out, train the team and stay with you after delivery.")],
  cons_cta="Consulting page (in Portuguese)",
  ab_olho="Open source and content", ab_titulo="What we learn, <em>we publish.</em>", ab_sub="Code samples, articles and videos about software development.",
  ab_repos="Public repositories", ab_artigos="Recent articles (in Portuguese)", ab_cta="See everything (in Portuguese)",
  sob_olho="About", sob_titulo="A software company <em>from Uberaba, Minas Gerais, Brazil.</em>",
  sob_texto=["Wantuil (legal name WANTUIL SERVICOS EM TECNOLOGIA LTDA) develops technology solutions for small and mid-sized businesses, with a strong focus on healthcare and services, and provides technology consulting.",
             "This is the company's official website. Here you will find our products, the services we provide and our contact channels."],
  foto_alt="Photo of Ed Wantuil, founder of Wantuil", fundador_papel="Ed Wantuil · founder and legal representative", sob_cta="About the company (in Portuguese)",
  fecho_titulo="Is there a task that should no longer <em>depend on you?</em>", fecho_sub="Tell us what takes up your team's time. We will reply with a way forward.",
  voltar_blog="Back to the blog",
 ),
 "es": dict(
  html_lang="es", og_locale="es_ES", pular="Saltar al contenido", inicio="inicio", nav_label="Principal", idioma="Idioma", menu="Abrir menú",
  nav=[("produtos", "Productos", "/es/#productos"), ("consultoria", "Consultoría", "/es/#consultoria"), ("aberto", "Código abierto", "/es/#codigo-abierto"), ("sobre", "Acerca", "/es/#acerca"), ("contato", "Contacto", "/es/#contacto")],
  url_contato="/es/#contacto", url_produto="/produtos/{slug}/", url_consultoria="/consultoria/", url_aberto="/codigo-aberto/", url_sobre="/sobre/", url_privacidade="/privacidade/", url_blog="/blog/",
  id_produtos="productos", id_consultoria="consultoria", id_aberto="codigo-abierto", id_sobre="acerca", id_contato="contacto",
  cta_curto="Hablemos", slogan="Dalo por hecho.", sede="Sede", brasil="Brasil", responsavel="Fundador y responsable", contato="Contacto",
  direitos="Todos los derechos reservados.", privacidade="Política de privacidad", rodape_site="Sitio", rodape_produtos="Productos", rodape_contato="Contacto",
  l_razao="Razón social", l_marca="Marca", l_fone="Teléfono y WhatsApp", l_atividade="Actividad", atividade="Desarrollo de software y consultoría en tecnología",
  meta_titulo="Wantuil: software para salud y servicios | Sistemas web, apps, automatizaciones y consultoría",
  meta_desc="Sitio oficial de Wantuil (WANTUIL SERVICOS EM TECNOLOGIA LTDA, Uberaba, MG, Brasil). Empresa de software que desarrolla sistemas web, apps, automatizaciones e integraciones para pequeñas y medianas empresas y ofrece consultoría en tecnología.",
  hero_olho="Empresa de software · Uberaba, MG, Brasil", hero_oficial="Sitio oficial",
  hero_titulo="Software que quita el trabajo repetitivo <em>de tu camino.</em>",
  hero_sub="Wantuil es una empresa brasileña de software. Creamos productos propios y desarrollamos sistemas web, apps, automatizaciones e integraciones para pequeñas y medianas empresas, con foco en salud y servicios. También ofrecemos consultoría en tecnología.",
  cta_produtos="Conoce los productos", cta_contato="Hablemos",
  lista_label="Ejemplos de tareas que resuelven los productos de Wantuil", lista_titulo="Tareas que asumimos",
  tarefas=[("Pedir la autorización del seguro y avisar al paciente", "Guida", "guida"), ("Conciliar la producción con lo que pagó la aseguradora", "SalusLabs", "saluslabs"),
           ("Responder el ticket y actualizar la documentación", "Zelvo", "zelvo"), ("Repetir esa tarea de cada semana en el portal", "Refaz Aí", "refaz-ai")],
  faixa=["Sistemas web", "Apps", "Automatizaciones", "Integraciones", "Agentes de IA", "Consultoría"],
  prod_olho="Productos", prod_titulo="Cuatro productos. <em>Cada uno resuelve una tarea.</em>",
  prod_sub="Todos desarrollados y mantenidos por Wantuil. Cada producto indica su etapa real: en producción, en desarrollo o experimental.",
  saber_mais="Página completa (en portugués)", ilustracao="Ilustración de la interfaz con datos ficticios (los productos están en portugués)",
  cons_olho="Consultoría", cons_titulo="Tecnología a medida para <em>quien tiene un negocio que atender.</em>",
  cons_sub="Además de los productos, desarrollamos sistemas, automatizaciones e integraciones para pequeñas y medianas empresas.",
  servicos=[("Sistemas web y apps", "Paneles, portales y aplicaciones hechos para la rutina de tu negocio."), ("Automatizaciones", "Informes, facturas y portales: lo que hoy alguien repite cada semana."),
            ("Integraciones", "Gestión, finanzas y contabilidad conectadas, sin volver a teclear."), ("Agentes de IA", "Asistentes para tareas administrativas, siempre con una persona responsable.")],
  passos=[("Entender", "Hablamos con quien hace el trabajo hoy y medimos dónde se va el tiempo."), ("Diseñar", "Proponemos la solución más simple que resuelve, con alcance y plazo acordados antes de empezar."),
          ("Entregar", "Desarrollamos en etapas cortas, y lo ves funcionar en cada una."), ("Acompañar", "Lo ponemos en uso, capacitamos al equipo y seguimos contigo después de la entrega.")],
  cons_cta="Página de consultoría (en portugués)",
  ab_olho="Código abierto y contenido", ab_titulo="Lo que aprendemos, <em>lo publicamos.</em>", ab_sub="Ejemplos de código, artículos y videos sobre desarrollo de software.",
  ab_repos="Repositorios públicos", ab_artigos="Artículos recientes (en portugués)", ab_cta="Ver todo (en portugués)",
  sob_olho="Acerca", sob_titulo="Una empresa de software <em>de Uberaba, Minas Gerais, Brasil.</em>",
  sob_texto=["Wantuil (razón social WANTUIL SERVICOS EM TECNOLOGIA LTDA) desarrolla soluciones de tecnología para pequeñas y medianas empresas, con foco en salud y servicios, y ofrece consultoría en tecnología.",
             "Este es el sitio oficial de la empresa. Aquí están nuestros productos, los servicios que ofrecemos y los canales de contacto."],
  foto_alt="Foto de Ed Wantuil, fundador de Wantuil", fundador_papel="Ed Wantuil · fundador y responsable", sob_cta="Conocer la empresa (en portugués)",
  fecho_titulo="¿Hay una tarea que ya no debería <em>depender de ti?</em>", fecho_sub="Cuéntanos qué le quita tiempo a tu equipo. Te respondemos con un camino.",
  voltar_blog="Volver al blog",
 ),
}
