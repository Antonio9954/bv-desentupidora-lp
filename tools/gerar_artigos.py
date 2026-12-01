"""Gera os artigos do blog no mesmo formato do artigo pilar.
Uso (na raiz do repo): python tools/gerar_artigos.py publicar/blog
O conteúdo de cada artigo fica em tools/artigos.py. Topo, rodapé, autor e empresa são copiados do artigo pilar.
"""
import json
import re
import sys
from pathlib import Path

BLOG = Path(sys.argv[1])
SITE = "https://bvdesentupidora.com.br"
DATA = "2026-10-26"
DATA_BR = "26/10/2026"
LINKEDIN = "https://www.linkedin.com/in/bvdesentupidora/"

pilar = (BLOG / "niveis-de-entupimento" / "index.html").read_text(encoding="utf-8")
GTM_HEAD = re.search(r"<!-- Google Tag Manager -->.*?<!-- End Google Tag Manager -->", pilar, re.S).group(0)
GTM_BODY = re.search(r"<!-- Google Tag Manager \(noscript\) -->\n<noscript>.*?</noscript>", pilar, re.S).group(0)
TOPO = re.search(r'<header class="topo">.*?</header>', pilar, re.S).group(0)
RODAPE = re.search(r'<footer class="rodape">.*?</footer>', pilar, re.S).group(0)
SCRIPT = re.search(r"<script>\ndocument\.querySelectorAll\('\.video-facade'\).*?</script>", pilar, re.S).group(0)
SOBRE = re.search(r'<section class="sobre-autor">.*?</section>', pilar, re.S).group(0)
EMPRESA = [n for n in json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', pilar, re.S).group(1))["@graph"]
           if n["@type"] in ("Plumber", "Person")]
for n in EMPRESA:
    if n["@type"] == "Person":
        n.setdefault("url", LINKEDIN)

VIDEOS = {
    "bn_lcqH_SDA": dict(name="Como o cano enche de gordura: caso real", up="2026-09-24T13:00:00-07:00", dur=None, short=True,
                        desc="Lucas Nonato, da BV Desentupidora, mostra como a gordura gruda nas paredes do cano, estreita a passagem da água e causa entupimentos que voltam depois de desobstruídos."),
    "rIHn8FNLqQM": dict(name="Olha o que saiu desse cano nesse desentupimento", up="2026-07-26T04:00:07-07:00", dur="PT6M56S", short=False,
                        desc="Desentupimento da rede pluvial de uma casa em Heitoraí (GO). Lucas Nonato, da BV Desentupidora, mostra o que foi retirado de dentro do cano: chinelo infantil, tampa de garrafa, lata de cerveja, lápis, escova de dente, papel, cabelo e muita terra."),
    "BjAMEKyD2ZQ": dict(name="Dicas para Evitar Entupimentos em Casas de Eventos | BV Desentupidora", up="2026-07-24T14:40:16-07:00", dur="PT1M10S", short=True,
                        desc="Atendimento real em uma casa de eventos em que o vaso sanitário e o ralo do banheiro entupiram juntos durante um evento, com dicas de Lucas Nonato, da BV Desentupidora, para evitar entupimentos em casas de eventos, buffets e salões de festa."),
    "qkuLm06mmnM": dict(name="Serviço de desentupimento residencial na cidade de Itaberaí GO", up="2026-05-31T05:31:29-07:00", dur="PT1M20S", short=True,
                        desc="Desentupimento residencial de pia e esgoto no bairro Beira Rio, em Itaberaí (GO), feito pela BV Desentupidora sem quebrar piso. O vídeo mostra o que costuma entupir a pia e os equipamentos usados no atendimento."),
    "cvyNzEpSA-U": dict(name="Serviço de desentupimento de pia: vídeo real", up="2026-09-07T05:32:05-07:00", dur="PT45S", short=True,
                        desc="Desentupimento de pia feito pela BV Desentupidora em 31/08/2026, em Inhumas (GO), com a retirada de pedras de gordura que obstruíam a tubulação."),
    "FZJdTEZoqXE": dict(name="Antes e depois da pia: serviço real em Goiânia", up="2026-10-20T05:10:04-07:00", dur="PT35S", short=True,
                        desc="Antes e depois de um desentupimento de pia com limpeza de caixa de gordura feito pela BV Desentupidora em Goiânia: a caixa estava com a água totalmente preta e, depois do serviço, a água voltou a ficar transparente e a pia passou a escoar normalmente."),
    "D4aA6c9-8lc": dict(name="Desentupimento de restaurante em Goiânia GO", up="2026-10-17T07:00:24-07:00", dur="PT30S", short=False,
                        desc="Restaurante em Goiânia com a rede de esgoto totalmente parada e sem nenhuma caixa de inspeção. Lucas Nonato, da BV Desentupidora, abriu a fossa e entrou com o hidrojato pelo cano que chega até ela."),
    "cjH3O35wWQI": dict(name="Olha o tanto de gordura no final", up="2026-09-28T07:15:20-07:00", dur="PT1M9S", short=True,
                        desc="Lucas Nonato, da BV Desentupidora, mostra na prática como a gordura se acumula nas paredes internas da tubulação e por que esse acúmulo diminui a passagem da água até provocar o entupimento."),
    # capa = foto real no lugar da miniatura do YouTube (a miniatura tem selos de propaganda, que o PADRAO-BLOG não aceita)
    "MWbG7DCMUyo": dict(name="Raiz de 2 metros dentro da rede pluvial: 2 anos de obstrução resolvido sem quebrar", up="2026-11-07T05:07:08-08:00", dur="PT1M3S", short=False,
                        capa=("raiz-2-metros-capa.webp", 873, 491),
                        desc="Rede pluvial entupida por raízes de um canteiro: a casa alagava havia 2 anos e a recomendação era quebrar o piso e trocar os canos. O problema foi resolvido com desobstrução, sem quebra."),
    "hQdNCBS5Q6M": dict(name="Rede pluvial com cimento e raízes de 2 metros: antes e depois", up="2026-11-07T05:30:09-08:00", dur="PT47S", short=True,
                        desc="Dois trechos da mesma rede pluvial lado a lado: à esquerda, a tubulação já limpa; à direita, a que ainda estava suja, antes da passagem do hidrojato."),
    "sIpndvlOzd8": dict(name="Cimento na tubulação: Goiânia GO - BV Desentupidora", up="2026-11-10T06:26:14-08:00", dur="PT47S", short=True,
                        desc="Cimento endurecido dentro de uma rede pluvial em Goiânia: o mesmo cano com um lado já limpo pelo hidrojato e o outro ainda com crosta de cimento e terra, resíduo de ferramentas de obra lavadas no ralo."),
    "fvLFIs4SRYg": dict(name="Serviço real: caixa cega aberta e limpa (parte 1)", up="2026-11-14T05:16:54-08:00", dur="PT16S", short=True,
                        desc="Caixa cega de esgoto em uma jantinha no interior de Goiás, já aberta depois de localizada debaixo do piso: água parada e os resíduos retirados de dentro dela (tampas de garrafa, latas, palitos de espetinho e plásticos)."),
    "L69sYPQ8uSc": dict(name="Caixa cega: desentupimento parte 2", up="2026-11-14T05:30:08-08:00", dur="PT12S", short=True,
                        desc="A mesma caixa cega depois do serviço: fechada com tampa de acesso no lugar do piso, para que a próxima limpeza seja só abrir a tampa."),
    "lk54797N6pM": dict(name="Desentupimento real Itaberaí/Goiânia: sonda rotativa em rede pluvial achatada", up="2026-11-16T04:12:15-08:00", dur="PT41S", short=True,
                        desc="Desentupimento de rede pluvial em um sobradinho em Itaberaí (GO), feito pelas equipes da BV Desentupidora de Itaberaí e de Goiânia: o encanamento estava achatado e cheio de terra, o hidrojato não passava e a passagem foi aberta com sonda rotativa, até a água voltar a escorrer."),
}

# (texto, url para o "citation" do JSON-LD ou None)
FONTES = {
    "nbr8160": ("ABNT. <em>NBR 8160:1999 — Sistemas prediais de esgoto sanitário: projeto e execução</em>. Define caixa de gordura, caixa de inspeção e caixa sifonada.", None),
    "nbr10844": ("ABNT. <em>NBR 10844:1989 — Instalações prediais de águas pluviais</em>. Trata de calhas, condutores e da rede que leva a água da chuva para fora do imóvel.", None),
    "saneago_oleo": ('Governo de Goiás / Saneago. <a href="https://goias.gov.br/saneago-alerta-para-o-descarte-correto-do-oleo-de-cozinha/" rel="nofollow noopener" target="_blank">Saneago incentiva descarte correto do óleo de cozinha</a>. Estudo da Saneago aponta que 25% dos extravasamentos de esgoto são causados pelo descarte de óleo em pias e ralos. Programa Olho no Óleo: entrega em garrafa PET com tampa em postos como o Vapt Vupt, crédito na conta de água (R$ 0,50 por litro em 2023) e coleta no local para grandes geradores.',
                     "https://goias.gov.br/saneago-alerta-para-o-descarte-correto-do-oleo-de-cozinha/"),
    "tribuna": ('Tribuna do Planalto. <a href="https://tribunadoplanalto.com.br/?p=62957" rel="nofollow noopener" target="_blank">Como usar a rede de esgoto corretamente e evitar entupimentos — Dicas da Saneago</a>.', "https://tribunadoplanalto.com.br/?p=62957"),
    "eng360": ('Engenharia 360. <a href="https://engenharia360.com/esgoto-edificios-pela-nbr-8160/" rel="nofollow noopener" target="_blank">Esgoto em edifícios pela NBR 8160</a>.', "https://engenharia360.com/esgoto-edificios-pela-nbr-8160/"),
    "bobvila": ('Bob Vila. <a href="https://www.bobvila.com/articles/how-to-use-a-plunger/" rel="nofollow noopener" target="_blank">How to Use a Plunger</a> (técnica de uso do desentupidor de ventosa).', "https://www.bobvila.com/articles/how-to-use-a-plunger/"),
    "epa": ("EPA (Agência de Proteção Ambiental dos EUA). <em>Stormwater Best Management Practices</em>. Recomenda a manutenção preventiva dos sistemas de drenagem para reduzir obstruções e alagamentos.", None),
    "epa_fog": ("EPA (Agência de Proteção Ambiental dos EUA). Materiais sobre FOG (<em>fats, oils and grease</em>: gorduras, óleos e graxas), apontados como causa importante de bloqueios em sistemas de esgoto.", None),
    "he2011": ("He, X. et al. (2011). <em>Evidence for fat, oil, and grease (FOG) deposit formation mechanisms in sewer lines</em>. Environmental Science &amp; Technology. Mostra que ácidos graxos reagem com cálcio e formam depósitos sólidos parecidos com sabão.", None),
    "fabricantes": ("Tigre e Amanco Wavin. Materiais técnicos sobre sistemas prediais hidráulicos e prevenção de obstruções em tubulações.", None),
    "tigre45": ("Tigre. Ficha técnica dos tubos de esgoto: temperatura máxima de trabalho de 45 °C em regime não contínuo.", None),
    "sanepar": ("Sanepar (Companhia de Saneamento do Paraná). Orientações sobre caixa de gordura: limpeza a cada 3 a 6 meses em residências e com frequência mensal ou quinzenal em cozinhas comerciais.", None),
    "anvisa": ("Anvisa. Orientações sobre produtos de limpeza: usar cada produto sozinho ou diluído em água, sem misturar. Disque-Intoxicação: 0800-722-6001.", None),
    "bf_metodos": ('Benjamin Franklin Plumbing (Ann Arbor). <a href="https://www.benjaminfranklinplumbing.com/ann-arbor/blog/2025/november/which-methods-are-most-effective-for-drain-cleaning/" rel="nofollow noopener" target="_blank">Which Methods Are Most Effective for Drain Cleaning?</a> (2025). Hidrojateamento opera geralmente entre 1.500 e 4.000 PSI.',
                   "https://www.benjaminfranklinplumbing.com/ann-arbor/blog/2025/november/which-methods-are-most-effective-for-drain-cleaning/"),
    "bf_mitos": ('Benjamin Franklin Plumbing (Redmond). <a href="https://www.benjaminfranklinplumbing.com/redmond/blog/2026/january/debunking-common-drain-cleaning-myths-what-options-really-work/" rel="nofollow noopener" target="_blank">Debunking Common Drain Cleaning Myths</a> (2026).',
                 "https://www.benjaminfranklinplumbing.com/redmond/blog/2026/january/debunking-common-drain-cleaning-myths-what-options-really-work/"),
    "wikem": ('WikEM. <a href="https://wikem.org/wiki/Hydrogen_sulfide_toxicity/pt" rel="nofollow noopener" target="_blank">Toxicidade do sulfeto de hidrogênio</a>. Em concentração alta, o gás pode causar perda de consciência em poucas respirações.', "https://wikem.org/wiki/Hydrogen_sulfide_toxicity/pt"),
    "target10844": ('Target Normas. <a href="https://www.target.com.br/produtos/normas-tecnicas/27559/nbr10844-instalacoes-prediais-de-aguas-pluviais-procedimento" rel="nofollow noopener" target="_blank">ABNT NBR 10844: Instalações prediais de águas pluviais</a> (resumo da norma).',
                    "https://www.target.com.br/produtos/normas-tecnicas/27559/nbr10844-instalacoes-prediais-de-aguas-pluviais-procedimento"),
    "trf6": ('TRF6. <a href="https://portal.trf6.jus.br/wp-content/uploads/2023/10/Edital-Tomada-de-Precos-01-2023-parte-2.pdf" rel="nofollow noopener" target="_blank">Caderno de práticas de projeto: drenagem de águas pluviais</a>.',
             "https://portal.trf6.jus.br/wp-content/uploads/2023/10/Edital-Tomada-de-Precos-01-2023-parte-2.pdf"),
    "rotorooter": ('Roto-Rooter. <a href="https://www.rotorooter.com/frequently-asked-questions/drains/roots/" rel="nofollow noopener" target="_blank">Perguntas frequentes sobre raízes em tubulações</a>.',
                   "https://www.rotorooter.com/frequently-asked-questions/drains/roots/"),
    "uai_distancia": ('UAI. <a href="https://www.uai.com.br/?p=174849" rel="nofollow noopener" target="_blank">Distância segura entre árvores, muros e encanamentos</a>.', "https://www.uai.com.br/?p=174849"),
    "uai_ficus": ('UAI. <a href="https://www.uai.com.br/?p=156217" rel="nofollow noopener" target="_blank">Raízes de fícus e distância de construções</a>.', "https://www.uai.com.br/?p=156217"),
    "em_arvores": ('Estado de Minas. <a href="https://www.em.com.br/emfoco/?p=123015" rel="nofollow noopener" target="_blank">Espécies de árvores e riscos a tubulações</a>.', "https://www.em.com.br/emfoco/?p=123015"),
    "ueg_chuvas": ('UEG. <a href="https://www.anais.ueg.br/index.php/cepe/article/view/13042/9601" rel="nofollow noopener" target="_blank">Estações seca e chuvosa em Goiânia</a>.', "https://www.anais.ueg.br/index.php/cepe/article/view/13042/9601"),
    "maisgoias": ('Mais Goiás / Inmet. <a href="https://www.maisgoias.com.br/cidades/goiania-passa-dos-120-dias-sem-chuva-e-tempo-seco-deve-durar-ate-outubro/" rel="nofollow noopener" target="_blank">Retorno das chuvas em Goiânia</a>.',
                  "https://www.maisgoias.com.br/cidades/goiania-passa-dos-120-dias-sem-chuva-e-tempo-seco-deve-durar-ate-outubro/"),
    "dlubal": ('Dlubal. <a href="https://www.dlubal.com/pt/solucoes/servicos-online/wiki-de-calculo-estrutural/000143" rel="nofollow noopener" target="_blank">Cimento (wiki de cálculo estrutural)</a>. A pasta de cimento endurece ao ar e debaixo d\'água, por hidratação.',
               "https://www.dlubal.com/pt/solucoes/servicos-online/wiki-de-calculo-estrutural/000143"),
    "thames": ('Water Magazine (jul/2026). <a href="https://www.watermagazine.co.uk/2026/07/02/from-building-site-to-blockage-illegal-concrete-disposal-is-choking-our-sewers/" rel="nofollow noopener" target="_blank">From building site to blockage: illegal concrete disposal is choking our sewers</a>. Thames Water gasta cerca de £1,6 milhão por ano removendo concreto endurecido das redes, com jatos de água de alta pressão.',
               "https://www.watermagazine.co.uk/2026/07/02/from-building-site-to-blockage-illegal-concrete-disposal-is-choking-our-sewers/"),
    "epa_washout": ('EPA (Agência de Proteção Ambiental dos EUA). <a href="https://19january2021snapshot.epa.gov/sites/static/files/2015-11/documents/concretewashout.pdf" rel="nofollow noopener" target="_blank">Stormwater Best Management Practice: Concrete Washout</a> (EPA 833-F-11-006). Áreas de lavagem de concreto em canteiros de obra.',
                    "https://19january2021snapshot.epa.gov/sites/static/files/2015-11/documents/concretewashout.pdf"),
    "mpca": ('Minnesota Pollution Control Agency. <a href="https://stormwater.pca.state.mn.us/construction_stormwater_best_management_practice_concrete_paint_stucco_and_other_washout_guidance" rel="nofollow noopener" target="_blank">Concrete, paint, stucco and other washout guidance</a>. Resíduos sólidos de lavagem descartados errado entopem a drenagem e causam alagamentos.',
             "https://stormwater.pca.state.mn.us/construction_stormwater_best_management_practice_concrete_paint_stucco_and_other_washout_guidance"),
    "projetista8160": ('Projetista Pleno. <a href="https://projetistapleno.com/caixas-de-inspecao-de-esgoto/" rel="nofollow noopener" target="_blank">Caixa de inspeção de esgoto: medidas e regras da NBR 8160</a>. No máximo 25 m entre dispositivos de inspeção, 15 m até a ligação com a rede pública, 10 m dos ramais de vaso, caixa de gordura e caixa sifonada; tampa de fácil remoção e com vedação.',
                       "https://projetistapleno.com/caixas-de-inspecao-de-esgoto/"),
    "tigre_cx": ('Tigre / AECweb. <a href="https://www.aecweb.com.br/produto/caixa-de-inspecao-tigre/12995" rel="nofollow noopener" target="_blank">Caixa de Inspeção Tigre: ficha técnica</a>. A caixa de inspeção é destinada a permitir inspeção, limpeza e desobstrução; a tampa quadrada recebe o acabamento do piso.',
                 "https://www.aecweb.com.br/produto/caixa-de-inspecao-tigre/12995"),
    "li_sonda": ('Lucas Nonato (LinkedIn, nov/2026). <a href="https://www.linkedin.com/pulse/o-hidrojato-n%C3%A3o-passou-sonda-rotativa-caso-da-rede-pluvial-vieira-hce4f" rel="noopener" target="_blank">O hidrojato não passou. A sonda rotativa passou: o caso da rede pluvial achatada em Itaberaí-GO</a>.',
                 "https://www.linkedin.com/pulse/o-hidrojato-n%C3%A3o-passou-sonda-rotativa-caso-da-rede-pluvial-vieira-hce4f"),
    "kizny": ('Kizny Gordon, A. E. et al. (2017). <a href="https://pubmed.ncbi.nlm.nih.gov/28200000/" rel="nofollow noopener" target="_blank">The Hospital Water Environment as a Reservoir for Carbapenem-Resistant Organisms Causing Hospital-Acquired Infections: A Systematic Review of the Literature</a>. <em>Clinical Infectious Diseases</em>, 64(10), 1435-1444. 32 relatos em 20 anos; ralos, pias e torneiras foram os pontos mais colonizados e <em>Pseudomonas aeruginosa</em> a bactéria predominante.',
              "https://pubmed.ncbi.nlm.nih.gov/28200000/"),
    "sheba": ('Healio (out/2018). <a href="https://www.healio.com/news/infectious-disease/20181012/sink-traps-in-icu-harbor-antibioticresistant-bacteria" rel="nofollow noopener" target="_blank">Sink traps in ICU harbor antibiotic-resistant bacteria</a>. Resume o estudo de Regev-Yochay et al. (<em>Infection Control &amp; Hospital Epidemiology</em>, 2018) sobre o surto na UTI do Sheba Medical Center, em Israel: 32 casos entre jan/2016 e mai/2017, 3 mortes, bactéria encontrada em 2 saídas de pia e 16 sifões.',
              "https://www.healio.com/news/infectious-disease/20181012/sink-traps-in-icu-harbor-antibioticresistant-bacteria"),
    "degeyter": ('De Geyter, D. et al. (2017). <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC5314675/" rel="nofollow noopener" target="_blank">The sink as a potential source of transmission of carbapenemase-producing Enterobacteriaceae in the intensive care unit</a>. <em>Antimicrobial Resistance &amp; Infection Control</em>, 6, 24. Hospital Universitário de Bruxelas: 7 de 8 pias dos quartos de isolamento da UTI contaminadas; cita que o ralo sob a pia de hospital tem de 10<sup>6</sup> a 10<sup>10</sup> bactérias por mL.',
                 "https://pmc.ncbi.nlm.nih.gov/articles/PMC5314675/"),
    "uva": ('Healio (abr/2023). <a href="https://www.healio.com/news/infectious-disease/20230426/hospital-surprised-by-outbreak-after-replacing-sink-drains-in-icu" rel="nofollow noopener" target="_blank">Hospital surprised by outbreak after replacing sink drains in ICU</a>. Trabalho de Lehman et al. apresentado na conferência da SHEA (2023) sobre o Hospital da Universidade da Virgínia (EUA).',
            "https://www.healio.com/news/infectious-disease/20230426/hospital-surprised-by-outbreak-after-replacing-sink-drains-in-icu"),
    "anvisa_saude": ("Anvisa. RDC nº 50/2002 (projeto físico de estabelecimentos assistenciais de saúde), RDC nº 63/2011 (boas práticas de funcionamento dos serviços de saúde) e RDC nº 222/2018 (gerenciamento de resíduos de serviços de saúde).", None),
    "nbr5674": ("ABNT. <em>NBR 5674 — Manutenção de edificações: requisitos para o sistema de gestão de manutenção</em>.", None),
    "uniceub": ('Melo, J. V. S. (2018). <a href="https://repositorio.uniceub.br/bitstreams/1a039d90-8935-40a0-ae9a-d41b4a5906b4/download" rel="nofollow noopener" target="_blank">Os impactos causados por aportes indevidos de rejeitos na rede coletora de esgoto do Distrito Federal</a>. Trabalho de Curso em Engenharia Civil, UniCEUB (orientador: Rogério Pinheiro Magalhães Carvalho). A seção sobre incrustações descreve a gordura que solidifica e adere à tubulação e o uso de soda cáustica, que a transforma em uma composição empedrada presa às paredes do cano.',
                "https://repositorio.uniceub.br/bitstreams/1a039d90-8935-40a0-ae9a-d41b4a5906b4/download"),
    "ncsu": ('NC State University (2011). <a href="https://news.ncsu.edu/?p=3985" rel="nofollow noopener" target="_blank">Fat in sewers turns into soap</a>. Resume o estudo de He, X. et al., <em>Evidence for fat, oil, and grease (FOG) deposit formation mechanisms in sewer lines</em> (Environmental Science &amp; Technology): os depósitos endurecidos são sais de cálcio de ácidos graxos, ou seja, sabão.',
             "https://news.ncsu.edu/?p=3985"),
    "williams2012": ('Williams, J. B. et al. (2012). <a href="https://pubmed.ncbi.nlm.nih.gov/23039918/" rel="nofollow noopener" target="_blank">Fat, oil and grease deposits in sewers: characterisation of deposits and formation mechanisms</a>. <em>Water Research</em>. Depósitos de redes do Reino Unido: o processo vai além do simples esfriamento da gordura e envolve saponificação com cálcio.',
                     "https://pubmed.ncbi.nlm.nih.gov/23039918/"),
    "epa_ducoste": ('EPA (Agência de Proteção Ambiental dos EUA), projeto de pesquisa R834264 (Ducoste, J. et al.). <a href="https://cfpub.epa.gov/ncer_abstracts/index.cfm/fuseaction/display.abstractDetail/abstract_id/8982/report/F" rel="nofollow noopener" target="_blank">Relatório final</a>. Os depósitos de gordura são sais de cálcio de ácidos graxos formados por saponificação; em laboratório, esses sais também se formaram com a quebra da gordura em meio alcalino.',
                    "https://cfpub.epa.gov/ncer_abstracts/index.cfm/fuseaction/display.abstractDetail/abstract_id/8982/report/F"),
    "diabo_verde": ('Drogaria Araujo. <a href="https://www.araujo.com.br/desentupidor-de-pias-e-ralos-diabo-verde-300g/33279.html" rel="nofollow noopener" target="_blank">Desentupidor de Pias e Ralos Diabo Verde 300g</a> (informações da embalagem): contém hidróxido de sódio, causa queimaduras graves e é indicado só para material orgânico.',
                    "https://www.araujo.com.br/desentupidor-de-pias-e-ralos-diabo-verde-300g/33279.html"),
    "li_niveis": ('Lucas Nonato (LinkedIn). <a href="https://www.linkedin.com/pulse/os-4-n%C3%ADveis-de-entupimento-como-identificar-o-que-fazer-vieira-ixbuf" rel="noopener" target="_blank">Os 4 níveis de entupimento: como identificar e o que fazer</a>.',
                  "https://www.linkedin.com/pulse/os-4-n%C3%ADveis-de-entupimento-como-identificar-o-que-fazer-vieira-ixbuf"),
    "icesp_decliv": ('Revista do ICESP. <a href="https://revistas.icesp.br/index.php/NEAD/article/download/3848/1913" rel="nofollow noopener" target="_blank">Artigo sobre instalações prediais de esgoto (NBR 8160)</a>: declividade de 2% para tubulações de até DN 75 e de 1% a partir de DN 100.',
                     "https://revistas.icesp.br/index.php/NEAD/article/download/3848/1913"),
    "ufg_moreira": ('Moreira, L. C.; Paula, R. F. de (2014). <a href="https://files.cercomp.ufg.br/weby/up/140/o/DIRETRIZES_PARA_AUX%C3%8DLIO_E_CONTROLE_DE_INSTALA%C3%87%C3%95ES_HIDROSSANIT%C3%81RIAS.pdf" rel="nofollow noopener" target="_blank">Diretrizes para auxílio e controle de instalações hidrossanitárias</a>. TCC de Engenharia Civil, UFG (orientador: Marcus André Siqueira Campos). Três empreendimentos residenciais de uma construtora de Goiânia: poucos trechos com a declividade correta, casos de contradeclividade (seção 4.3.2, Figura 4.11) e entupimento logo após a entrega por declividade errada e entulho de obra.',
                    "https://files.cercomp.ufg.br/weby/up/140/o/DIRETRIZES_PARA_AUX%C3%8DLIO_E_CONTROLE_DE_INSTALA%C3%87%C3%95ES_HIDROSSANIT%C3%81RIAS.pdf"),
    "ufg_gondim": ('Gondim, M. A.; Jardim, M. C. V.; Arantes, R. P. C. (2010). <a href="https://files.cercomp.ufg.br/weby/up/140/o/AVALIA%C3%87%C3%83O_DOS_ASPECTOS_CONSTRUTIVOS_DE_REDES_COLETORAS_DE_ESGOTO_ESTUDO_DE_CASO_PARA_A_REGI%C3%83O_METROPOLITANA_DE_GOI%C3%82NIA.pdf" rel="nofollow noopener" target="_blank">Avaliação dos aspectos construtivos de redes coletoras de esgoto: estudo de caso para a Região Metropolitana de Goiânia</a>. TCC de Engenharia Civil, UFG (orientador: Eraldo Henriques de Carvalho). Registra escavação de montante para jusante, que dificulta o controle da declividade, e cadastros que nem sempre refletem o campo.',
                   "https://files.cercomp.ufg.br/weby/up/140/o/AVALIA%C3%87%C3%83O_DOS_ASPECTOS_CONSTRUTIVOS_DE_REDES_COLETORAS_DE_ESGOTO_ESTUDO_DE_CASO_PARA_A_REGI%C3%83O_METROPOLITANA_DE_GOI%C3%82NIA.pdf"),
    "ufg_reis": ('Reis, R. P. A. (2012). <a href="https://revistas.ufg.br/reec/article/view/20805" rel="nofollow noopener" target="_blank">Influência da redução do consumo de água sobre o desempenho dos ramais e coletores prediais de esgoto</a>. <em>REEC — Revista Eletrônica de Engenharia Civil</em> (UFG), v. 5, n. 2. Associa a menor vazão ao aumento de entupimentos, de manutenção e de odores.',
                 "https://revistas.ufg.br/reec/article/view/20805"),
    "ufg_bucar": ('Bucar Filho, C. L. (2019). <a href="https://repositorio.bc.ufg.br/tede/handle/tede/10081" rel="nofollow noopener" target="_blank">Impacto das variáveis de projeto nas características físicas do escoamento de esgoto em tubulações prediais</a>. Dissertação de mestrado, UFG (orientador: Marcus André Siqueira Campos). Conclui que são necessárias mais pesquisas para a renovação da NBR 8160.',
                  "https://repositorio.bc.ufg.br/tede/handle/tede/10081"),
    "deca_cimento": ('Deca. <a href="https://produtos.deca.com.br/P.230.86/pdf/manuais-de-instalacao_p.230.86.pdf" rel="nofollow noopener" target="_blank">Instruções de instalação da bacia para caixa acoplada</a>. Fixação com parafusos e anel de vedação; é proibido assentar a bacia em cama de cimento, pela diferença de dilatação térmica; limpeza só com pano macio, água e sabão neutro, sem produtos químicos.',
     "https://produtos.deca.com.br/P.230.86/pdf/manuais-de-instalacao_p.230.86.pdf"),
    "consumer_reports": ('Consumer Reports. <a href="https://www.consumerreports.org/appliances/drain-cleaners/how-to-choose-and-use-a-drain-cleaner-a1022501780" rel="nofollow noopener" target="_blank">How to Choose and Use a Drain Cleaner</a>. Recomenda tentar antes um desentupidor mecânico, principalmente no vaso, porque o calor da reação química pode rachar a porcelana.',
     "https://www.consumerreports.org/appliances/drain-cleaners/how-to-choose-and-use-a-drain-cleaner-a1022501780"),
    "diabo_verde_sanitario": ('Drogaria Araujo. <a href="https://www.araujo.com.br/desentupidor-de-pias-e-ralos-diabo-verde-300g/33279.html" rel="nofollow noopener" target="_blank">Desentupidor de Pias e Ralos Diabo Verde 300g</a> (descrição da loja): indicado para pias, ralos e sanitários; contém hidróxido de sódio, que causa queimaduras graves; só para material orgânico.',
     "https://www.araujo.com.br/desentupidor-de-pias-e-ralos-diabo-verde-300g/33279.html"),
    "drano": ('Drano (SC Johnson). <a href="https://drano.ca/en-ca/explore-clog-basics/how-to-fix-a-slow-running-toilet" rel="nofollow noopener" target="_blank">How to Fix a Slow-Running Toilet</a>. Um único produto da marca é recomendado para vaso lento, com microrganismos, e ele não abre vaso totalmente entupido.',
     "https://drano.ca/en-ca/explore-clog-basics/how-to-fix-a-slow-running-toilet"),
    "clorox": ('Clorox. <a href="https://clorox.com/learn/how-to-clean-toilet-with-bleach" rel="nofollow noopener" target="_blank">How to Clean a Toilet with Bleach</a>. Água sanitária pode ser usada para limpar a bacia, sem misturar com outros limpadores.',
     "https://clorox.com/learn/how-to-clean-toilet-with-bleach"),
    "rotorooter_mictorio": ('Roto-Rooter. <a href="https://www.rotorooter.com/blog/commercial-plumbing/commercial-plumbing-problem-urinals/" rel="nofollow noopener" target="_blank">How to Unclog a Urinal</a>. Crosta de urina e minerais, papel e chiclete como causas de mictório entupido; tela e limpeza diária como prevenção.',
     "https://www.rotorooter.com/blog/commercial-plumbing/commercial-plumbing-problem-urinals/"),
    "usp_48": ('Valêncio, I. P.; Gonçalves, O. M. (USP, 2018). <a href="https://seer.ufrgs.br/index.php/ambienteconstruido/article/view/75072" rel="nofollow noopener" target="_blank">Estudo laboratorial em bacias sanitárias de 4,8 L/descarga</a>. Revista Ambiente Construído, v. 18, n. 4. Nenhuma bacia projetada para 6,8 L/descarga e regulada para 4,8 L foi aprovada nos ensaios de laboratório.',
     "https://seer.ufrgs.br/index.php/ambienteconstruido/article/view/75072"),
    "maldita": ('Maldita Ciencia (dez/2021). <a href="https://maldita.es/malditaciencia/20211204/vinagre-bicarbonato-desatascar-desague/" rel="nofollow noopener" target="_blank">¿Es buena idea echar vinagre y bicarbonato para desatascar un desagüe?</a> A mistura é uma neutralização (acetato de sódio, água e gás carbônico) e só ajuda em obstruções leves.',
                "https://maldita.es/malditaciencia/20211204/vinagre-bicarbonato-desatascar-desague/"),
    "bobvila_quente": ('Bob Vila. <a href="https://www.bobvila.com/articles/how-to-unclog-a-toilet/" rel="nofollow noopener" target="_blank">How to Unclog a Toilet</a>. Detergente e água quente (não fervendo) para entupimentos leves de vaso.',
                       "https://www.bobvila.com/articles/how-to-unclog-a-toilet/"),
    "plumbermag_mictorio": ('Plumber Magazine. <a href="https://www.plumbermag.com/how-to-articles/plumbing-commercial-troubleshooting/how-to-approach-servicing-urinals" rel="nofollow noopener" target="_blank">How to Approach Servicing Urinals</a>. O sifão interno do mictório é muito estreito: qualquer redução de passagem causa lentidão ou retorno.',
                            "https://www.plumbermag.com/how-to-articles/plumbing-commercial-troubleshooting/how-to-approach-servicing-urinals"),
    "campo": ("Experiência de campo da equipe BV Desentupidora (atendimentos em Goiânia, Itaberaí, Inhumas, Heitoraí e região).", None),
    "ms_agua_sanitaria": ('Metrópoles (jul/2025). <a href="https://www.metropoles.com/saude/agua-sanitaria-pode-ser-fatal" rel="nofollow noopener" target="_blank">Ministério da Saúde alerta sobre risco de misturas com água sanitária</a>. Nota do Ministério da Saúde: misturar água sanitária com água quente ou com outros produtos de limpeza pode liberar vapores tóxicos; o hipoclorito reage com ácidos (como o vinagre), desinfetantes, limpa-pisos e amoníaco.',
        'https://www.metropoles.com/saude/agua-sanitaria-pode-ser-fatal'),
    "tuasaude_cloro": ('Tua Saúde (set/2026). <a href="https://www.tuasaude.com/news/?p=112766" rel="nofollow noopener" target="_blank">Misturar água sanitária com outros produtos pode liberar gases irritantes</a>. Cita a orientação do CDC: a água sanitária pode liberar gás cloro ao ser misturada com certos produtos; gases como cloro e cloraminas irritam olhos, garganta e pulmões, e ambientes pequenos e pouco ventilados aumentam a exposição.',
        'https://www.tuasaude.com/news/?p=112766'),
    "gazeta_misturas": ('Gazeta SP. <a href="https://www.gazetasp.com.br/gazeta-mais/dicas-da-gazeta/5-misturas-de-produtos-de-limpeza-que-parecem-inofensivas-mas-podem/" rel="nofollow noopener" target="_blank">5 misturas de produtos de limpeza que parecem inofensivas</a>. Água sanitária com desinfetante que contém amônia forma cloramina, gás irritante para o sistema respiratório.',
        'https://www.gazetasp.com.br/gazeta-mais/dicas-da-gazeta/5-misturas-de-produtos-de-limpeza-que-parecem-inofensivas-mas-podem/'),
    "canaltech_queda": ('Canaltech. <a href="https://canaltech.com.br/saude/quantos-fios-de-cabelo-e-normal-perdermos-por-dia-253476/" rel="nofollow noopener" target="_blank">Quantos fios de cabelo é normal perdermos por dia?</a>. Segundo a Academia Americana de Dermatologia, é normal perder de 50 a 100 fios por dia; cabelos cacheados e crespos seguram fios soltos que saem de uma vez na lavagem.',
        'https://canaltech.com.br/saude/quantos-fios-de-cabelo-e-normal-perdermos-por-dia-253476/'),
    "opcao_sbd": ('Jornal Opção (out/2026). <a href="https://www.jornalopcao.com.br/ultimas-noticias/queda-de-cabelo-tem-diferentes-causas-saiba-quais-sinais-merecem-atencao-876801/" rel="nofollow noopener" target="_blank">Queda de cabelo tem diferentes causas; saiba quais sinais merecem atenção</a>. Segundo a Sociedade Brasileira de Dermatologia, a perda diária pode ficar, em média, entre 100 e 200 fios, com variações individuais.',
        'https://www.jornalopcao.com.br/ultimas-noticias/queda-de-cabelo-tem-diferentes-causas-saiba-quais-sinais-merecem-atencao-876801/'),
    "wiki_quimico": ('Wikipedia. <a href="https://en.wikipedia.org/wiki/Chemical_drain_cleaners" rel="nofollow noopener" target="_blank">Chemical drain cleaners</a>. Desentupidores alcalinos (soda cáustica) e ácidos atacam proteínas como a do cabelo por hidrólise; são corrosivos e causam queimaduras.',
        'https://en.wikipedia.org/wiki/Chemical_drain_cleaners'),
    "toms_quimico": ('Tom\'s Guide. <a href="https://www.tomsguide.com/home/plumbers-warn-against-using-chemical-drain-cleaners-here-is-how-to-clear-a-clog-safely" rel="nofollow noopener" target="_blank">Plumbers warn against using chemical drain cleaners</a>.',
        'https://www.tomsguide.com/home/plumbers-warn-against-using-chemical-drain-cleaners-here-is-how-to-clear-a-clog-safely'),
    "mrrooter_cabelo": ('Mr. Rooter. <a href="https://www.mrrooter.ca/about/blog/how-to-unclog-hair-in-a-shower-drain/" rel="nofollow noopener" target="_blank">How to unclog hair in a shower drain</a>. O cabelo é a principal causa de entupimento de ralo de chuveiro porque gruda nas paredes do cano e prende sabão e sujeira.',
        'https://www.mrrooter.ca/about/blog/how-to-unclog-hair-in-a-shower-drain/'),
    "hunker_zipit": ('Hunker. <a href="https://www.hunker.com/13726491/how-to-unclog-a-shower-drain" rel="nofollow noopener" target="_blank">The Only Two Ways You Should Be Unclogging Your Shower Drain</a>. Fita plástica com farpas laterais (tipo Zip-It) e arame com gancho para tirar cabelo do ralo do chuveiro.',
        'https://www.hunker.com/13726491/how-to-unclog-a-shower-drain'),
    "guia_garra": ('Melhores para Comprar. <a href="https://melhoresparacomprar.com.br/qual-o-melhor-desentupidor-de-ralo-de-banheiro" rel="nofollow noopener" target="_blank">Qual o melhor desentupidor de ralo de banheiro?</a>. Garras e molas para obstruções físicas; a maioria das garras tem 60 cm, o que limita o alcance ao sifão.',
        'https://melhoresparacomprar.com.br/qual-o-melhor-desentupidor-de-ralo-de-banheiro'),
    "cb_bicarbonato": ('Correio Braziliense. <a href="https://www.correiobraziliense.com.br/cbradar/bicarbonato-ralo-box-mau-cheiro-truque/" rel="nofollow noopener" target="_blank">Bicarbonato no ralo do box e mau cheiro</a>. A mistura funciona como manutenção e não substitui a retirada física da sujeira; a tela coletora reduz a entrada de cabelo; sifão seco deixa os gases subirem.',
        'https://www.correiobraziliense.com.br/cbradar/bicarbonato-ralo-box-mau-cheiro-truque/'),
    "monitor_fecho": ('Monitor do Mercado. <a href="https://monitordomercado.com.br/noticias/imoveis/417615-o-cheiro-de-esgoto-no-banheiro-pode-nascer-em-uma-peca-escondida-sob-o-piso-mesmo-quando-o-ralo-parece-limpo/" rel="nofollow noopener" target="_blank">O cheiro de esgoto no banheiro pode nascer em uma peça escondida sob o piso</a>. Fecho hídrico da caixa sifonada; cabelo, sabonete e matéria orgânica acumulados produzem odor ao se decompor.',
        'https://monitordomercado.com.br/noticias/imoveis/417615-o-cheiro-de-esgoto-no-banheiro-pode-nascer-em-uma-peca-escondida-sob-o-piso-mesmo-quando-o-ralo-parece-limpo/'),
    "aec_fecho": ('AECweb. <a href="https://www.aecweb.com.br/produto/caixa-sifonada-girafacil/21573" rel="nofollow noopener" target="_blank">Caixa sifonada: ficha técnica</a>. Caixa sifonada com fecho hídrico de 50 mm conforme a NBR 8160, cesto de limpeza e sifão removível.',
        'https://www.aecweb.com.br/produto/caixa-sifonada-girafacil/21573'),
    "decorfacil_linear": ('Decorfácil. <a href="https://www.decorfacil.com/ralo-linear" rel="nofollow noopener" target="_blank">Ralo linear: tipos e cuidados</a>. Ralo linear com grelha é mais fácil de limpar; o oculto tem instalação mais cara e limpeza mais trabalhosa em caso de entupimento.',
        'https://www.decorfacil.com/ralo-linear'),
    "uai_linear": ('UAI. <a href="https://www.uai.com.br/?p=175247" rel="nofollow noopener" target="_blank">Limpeza do ralo linear entupido</a>. No ralo linear o cabelo se deposita no fundo da calha; filtro sobre a grelha e limpeza da calha a cada dois meses.',
        'https://www.uai.com.br/?p=175247'),
    "tudogostoso_tampa": ('Tudo Gostoso. <a href="https://www.tudogostoso.com.br/noticias/colocar-uma-tampa-de-garrafa-no-ralo-do-chuveiro-por-que-e-recomendado-fazer-isso-em-casa-e-qual-problema-resolve-a31070.htm" rel="nofollow noopener" target="_blank">Tampa de garrafa no ralo do chuveiro</a>. A tampinha sobre o ralo segura os fios; precisa ser limpa depois de cada banho e nunca pode cair dentro do ralo.',
        'https://www.tudogostoso.com.br/noticias/colocar-uma-tampa-de-garrafa-no-ralo-do-chuveiro-por-que-e-recomendado-fazer-isso-em-casa-e-qual-problema-resolve-a31070.htm'),
    "metropoles_pentear": ('Metrópoles. <a href="https://www.metropoles.com/vida-e-estilo/antes-da-lavagem-o-que-fazer-para-ter-fios-mais-saudaveis" rel="nofollow noopener" target="_blank">Antes da lavagem: o que fazer para ter fios mais saudáveis</a>. Pentear antes do banho é indicado para cabelo sem curvatura; em cacheados e crespos tende a causar frizz e quebra.',
        'https://www.metropoles.com/vida-e-estilo/antes-da-lavagem-o-que-fazer-para-ter-fios-mais-saudaveis'),
    "mrrooter_escova": ('Mr. Rooter. <a href="https://www.mrrooter.com/oneida/about-us/blog/2018/may/4-tools-to-prevent-shower-clogs/" rel="nofollow noopener" target="_blank">4 Tools to Prevent Shower Clogs</a>. Coletor de cabelo no ralo e escovar o cabelo antes do banho.',
        'https://www.mrrooter.com/oneida/about-us/blog/2018/may/4-tools-to-prevent-shower-clogs/'),
}

ARTIGOS = {
    "niveis-de-entupimento": "Como saber se o entupimento é grave: os 4 níveis",
    "rede-pluvial-entupida": "Rede pluvial entupida: sinais, causas e prevenção antes das chuvas",
    "vaso-sanitario-entupido": "Vaso sanitário entupido: o que fazer passo a passo",
    "precisa-quebrar-piso-para-desentupir": "Precisa quebrar o piso para desentupir?",
    "desentupir-pia-com-gordura": "Como desentupir pia com gordura: o que funciona de verdade",
    "limpeza-caixa-de-gordura": "Caixa de gordura: de quanto em quanto tempo limpar",
    "como-funciona-hidrojateamento": "Como funciona o hidrojateamento",
    "pode-jogar-oleo-na-pia": "Pode jogar óleo na pia? E o que não usar para desentupir",
    "raizes-na-rede-pluvial": "Raízes na rede pluvial: o alerta que canteiros perto da tubulação escondem",
    "cimento-no-encanamento": "Cimento no encanamento: por que vira pedra dentro do cano e o que fazer",
    "caixa-cega-esgoto": "Caixa cega no esgoto: o que é e por que encarece o desentupimento",
    "desentupimento-hospitais-e-clinicas": "Desentupimento em hospitais e clínicas",
    "gordura-endurecida-no-cano": "Gordura endurecida no cano: por que vira pedra e como remover",
    "entupimento-recorrente": "Entupimento recorrente: gordura, cano sem caimento ou cano deformado?",
    "como-desentupir-vaso-sanitario": "Como desentupir vaso sanitário: o que funciona e o que estraga o vaso",
    "desentupir-ralo-com-cabelo": "Como desentupir ralo do banheiro com cabelo",
}


def video(vid, label, alt, legenda):
    cls = "video" if VIDEOS[vid]["short"] else "video video-h"
    capa = VIDEOS[vid].get("capa")
    src, w, h = (f"../img/{capa[0]}", capa[1], capa[2]) if capa else (f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg", 480, 360)
    return f'''<figure class="{cls}">
      <button class="video-facade" type="button" data-id="{vid}" aria-label="Assistir ao vídeo: {label}">
        <img src="{src}" alt="{alt}" width="{w}" height="{h}" loading="lazy">
        <span class="play" aria-hidden="true"></span>
      </button>
      <figcaption>{legenda}</figcaption>
    </figure>'''


FOTO_GORDURA = '''<figure class="foto-vertical">
      <img src="../img/nivel-4-cano-de-gordura.webp" alt="Pedaços de gordura endurecida, alguns no formato do cano, retirados de uma caixa de gordura e colocados no chão ao lado da caixa aberta" width="634" height="1378" loading="lazy">
      <figcaption>Gordura endurecida no formato do cano, retirada de uma caixa de gordura.</figcaption>
    </figure>'''


def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;")


def gerar(a):
    url = f"{SITE}/blog/{a['slug']}/"
    data = DATAS.get(a["slug"], DATA)
    data_br = "/".join(reversed(data.split("-")))
    texto = re.sub(r"<[^>]+>", " ", a["corpo"])
    minutos = max(3, round(len(texto.split()) / 200))
    citacoes = [FONTES[f][1] for f in a["fontes"] if FONTES[f][1]] + ([a["linkedin"]] if a.get("linkedin") else [])
    post = {"@type": "BlogPosting", "@id": url + "#artigo", "headline": a["h1"], "description": a["desc"], "inLanguage": "pt-BR",
            "datePublished": data, "dateModified": data, "author": {"@id": f"{SITE}/#lucas-nonato"},
            "publisher": {"@id": f"{SITE}/#empresa"}, "mainEntityOfPage": url, "image": a["imagem"], "keywords": a["keywords"],
            "about": [{"@type": "Thing", "name": t} for t in a["sobre"]]}
    if a.get("linkedin"):
        post["isBasedOn"] = {"@type": "CreativeWork", "url": a["linkedin"], "author": {"@id": f"{SITE}/#lucas-nonato"}}
    post["citation"] = citacoes
    if a.get("videos"):
        post["video"] = [{"@id": f"{url}#video-{v}"} for v in a["videos"]]
    grafo = list(EMPRESA) + [post,
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Início", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": f"{SITE}/blog/"},
            {"@type": "ListItem", "position": 3, "name": a["migalha"], "item": url}]}]
    for vid in a.get("videos", []):
        v = VIDEOS[vid]
        o = {"@type": "VideoObject", "@id": f"{url}#video-{vid}", "name": v["name"], "description": v["desc"],
             "thumbnailUrl": f"{SITE}/blog/img/{v['capa'][0]}" if v.get("capa") else f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg", "uploadDate": v["up"]}
        if v["dur"]:
            o["duration"] = v["dur"]
        o.update({"contentUrl": f"https://www.youtube.com/shorts/{vid}" if v["short"] else f"https://www.youtube.com/watch?v={vid}",
                  "embedUrl": f"https://www.youtube-nocookie.com/embed/{vid}", "inLanguage": "pt-BR",
                  "author": {"@id": f"{SITE}/#lucas-nonato"}, "publisher": {"@id": f"{SITE}/#empresa"}})
        grafo.append(o)
    grafo.append({"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in a["faq"]]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": grafo}, ensure_ascii=False, indent=2)

    faq = "\n".join(f"    <details>\n      <summary>{q}</summary>\n      <p>{r}</p>\n    </details>" for q, r in a["faq"])
    fontes = "\n".join(f"        <li>{FONTES[f][0]}</li>" for f in a["fontes"])
    if a.get("linkedin"):
        fontes += f'\n        <li>Lucas Nonato. <a href="{a["linkedin"]}" rel="noopener" target="_blank">Relato original deste atendimento no LinkedIn</a>.</li>'
    leia = "\n".join(f'        <li><a href="../{s}/">{ARTIGOS[s]}</a></li>' for s in leia_publicados(a["slug"], a["leia"]))

    html = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">

{GTM_HEAD}

<title>{a["title"]}</title>
<meta name="description" content="{esc(a["desc"])}">
<meta name="author" content="Lucas Nonato">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">

<meta property="og:type" content="article">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="BV Desentupidora">
<meta property="og:title" content="{esc(a["h1"])}">
<meta property="og:description" content="{esc(a["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{a["imagem"]}">
<meta property="article:published_time" content="{data}">
<meta property="article:modified_time" content="{data}">
<meta property="article:author" content="{LINKEDIN}">

<link rel="icon" href="../../assets/favicon-48.png" type="image/png" sizes="48x48">
<link rel="stylesheet" href="../blog.css?v=20261027">

<script type="application/ld+json">
{ld}
</script>
</head>
<body>
{GTM_BODY}

{TOPO}

<main>
  <nav class="migalha" aria-label="Você está em"><a href="../../">Início</a> › <a href="../">Blog</a> › {a["migalha"]}</nav>

  <article>
    <h1>{a["h1"]}</h1>

    <div class="autor-linha">
      <img src="../img/lucas-nonato.webp" alt="Lucas Nonato, fundador da BV Desentupidora em Goiânia" width="48" height="48">
      <div>
        Por <strong>Lucas Nonato</strong>, técnico em desentupimento e hidrojateamento há 10 anos em Goiânia e região<br>
        Publicado em <time datetime="{data}">{data_br}</time> · Atualizado em <time datetime="{data}">{data_br}</time> · {minutos} min de leitura
      </div>
    </div>

    <div class="resumo">
      <span class="rotulo">Resumo rápido</span>
      <p>{a["resumo"]}</p>
    </div>

{a["corpo"]}

    <h2>Perguntas frequentes</h2>
{faq}

    {SOBRE}

    <section>
      <h2>Fontes</h2>
      <ol class="fontes">
{fontes}
      </ol>
    </section>

    <nav class="leia-tambem" aria-label="Leia também">
      <h2>Leia também</h2>
      <ul>
{leia}
      </ul>
    </nav>
  </article>
</main>

{RODAPE}
{SCRIPT}
</body>
</html>
'''
    html = sem_links_pendentes(html)
    destino = BLOG / a["slug"] / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(html, encoding="utf-8", newline="\n")
    print(f"{a['slug']}: title {len(a['title'])}c, desc {len(a['desc'])}c, {minutos} min, bv={texto.count('BV')}")


def sem_links_pendentes(html):
    """Link para artigo ainda não publicado vira texto comum (evita link quebrado no site)."""
    return re.sub(r'<a href="\.\./([a-z0-9-]+)/">(.*?)</a>',
                  lambda m: m.group(0) if m.group(1) not in ARTIGOS or m.group(1) in PUB else m.group(2), html)


def leia_publicados(slug, preferidos, n=3):
    lista = [s for s in preferidos if s in PUB and s != slug]
    lista += [s for s in reversed(PUB) if s not in lista and s != slug]
    return lista[:n]


def atualizar_listas():
    """Pilar (Leia também), índice do blog, llms.txt e sitemap só com os artigos publicados."""
    p = BLOG / "niveis-de-entupimento" / "index.html"
    h = p.read_text(encoding="utf-8")
    ul = "      <ul>\n" + "\n".join(f'        <li><a href="../{s}/">{ARTIGOS[s]}</a></li>'
                                  for s in leia_publicados("niveis-de-entupimento", [], 4)) + "\n      </ul>"
    h = re.sub(r'(<nav class="leia-tambem"[^>]*>\s*<h2>Leia também</h2>\n)\s*<ul>.*?</ul>', lambda m: m.group(1) + ul, h, flags=re.S)
    p.write_text(sem_links_pendentes(h), encoding="utf-8", newline="\n")

    p = BLOG / "index.html"
    h = p.read_text(encoding="utf-8")
    itens = "".join(f'    <li>\n      <a href="./{s}/">{LISTA[s][0]}</a>\n      <p>{LISTA[s][1]}</p>\n    </li>\n'
                    for s in sorted(reversed(PUB + EXTRAS), key=DATAS.get, reverse=True))
    h = re.sub(r'(<ul class="lista-artigos">\n).*?(  </ul>)', lambda m: m.group(1) + itens + m.group(2), h, flags=re.S)
    p.write_text(h, encoding="utf-8", newline="\n")

    p = BLOG.parent / "llms.txt"
    h = p.read_text(encoding="utf-8")
    linhas = "".join(f"- [{LISTA[s][0]}]({SITE}/blog/{s}/): {LISTA[s][2]}\n" for s in PUB + EXTRAS)
    h = re.sub(r"(## Artigos\n\n).*?(\n## )", lambda m: m.group(1) + linhas + m.group(2), h, flags=re.S)
    p.write_text(h, encoding="utf-8", newline="\n")

    p = BLOG.parent / "sitemap.xml"
    h = p.read_text(encoding="utf-8")
    h = re.sub(r"  <url>\n    <loc>https://\{\{DOMINIO\}\}/blog/[a-z0-9-]+/</loc>.*?</url>\n", "", h, flags=re.S)
    urls = "".join(f"  <url>\n    <loc>https://{{{{DOMINIO}}}}/blog/{s}/</loc>\n    <lastmod>{DATAS[s]}</lastmod>\n"
                   f"    <changefreq>monthly</changefreq>\n    <priority>0.6</priority>\n  </url>\n" for s in PUB + EXTRAS)
    p.write_text(h.replace("</urlset>", urls + "</urlset>"), encoding="utf-8", newline="\n")
    print("publicados:", ", ".join(PUB))


exec(Path(__file__).with_name("artigos.py").read_text(encoding="utf-8"))
