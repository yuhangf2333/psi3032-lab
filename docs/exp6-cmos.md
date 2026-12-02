---
title: Exp. 6 · Circuitos CMOS
template: lab.html
lab_data: javascripts/exp6-wiring.js
hide:
  - navigation
  - toc
---

<!-- 由 tools/pdf2page.py 从 exp6.pdf 生成，改内容请改 PDF 后重新生成 -->

<div class="pdf-doc" style="--pdf-ratio:595.6/842.5">
<section class="pdf-page" data-page="1" aria-label="Página 1">
<i class="pdf-fill" style="left:11.670%;top:8.427%;width:76.667%;height:7.098%;background:rgb(217 217 217)"></i>
<span class="pdf-t sans b" style="left:41.677%;top:8.471%;font-size:4.3724cqw;width:16.626%;">PSI3032</span>
<span class="pdf-t sans b j" style="left:22.470%;top:12.075%;font-size:4.3724cqw;width:55.041%;">Laboratório de Eletrônica I</span>
<img class="pdf-img" src="assets/roteiro/exp6/p1-fig1.webp" alt="" style="left:11.905%;top:25.089%;width:77.279%;height:13.050%;" draggable="false">
<i class="pdf-fill" style="left:11.670%;top:44.145%;width:76.684%;height:2.464%;background:rgb(217 217 217)"></i>
<span class="pdf-t sans b j" style="left:24.948%;top:44.205%;font-size:3.0224cqw;width:49.802%;">Exp. 6: Circuitos Integrados CMOS</span>
<span class="pdf-t sans b j" style="left:31.501%;top:50.248%;font-size:2.0149cqw;width:19.125%;">Membros do Grupo:</span>
<span class="pdf-t sans b j" style="left:74.830%;top:50.248%;font-size:2.0149cqw;width:8.604%;">Nro. USP</span>
<i class="pdf-fill" style="left:11.952%;top:52.620%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.952%;top:52.620%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.033%;top:52.620%;width:58.223%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:70.257%;top:52.620%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:70.337%;top:52.620%;width:17.815%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.152%;top:52.620%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.152%;top:52.620%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.952%;top:52.676%;width:0.081%;height:3.022%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:70.257%;top:52.676%;width:0.081%;height:3.022%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.152%;top:52.676%;width:0.081%;height:3.022%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p1-1" style="left:12.413%;top:52.790%;width:57.549%;height:2.841%;font-size:1.8470cqw;" aria-label="Campo p1-1">
<input class="pdf-field" data-key="p1-2" style="left:70.717%;top:52.790%;width:17.140%;height:2.841%;font-size:1.8470cqw;" aria-label="Campo p1-2">
<i class="pdf-fill" style="left:11.952%;top:55.698%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.033%;top:55.698%;width:58.223%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:70.257%;top:55.698%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:70.337%;top:55.698%;width:17.815%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.152%;top:55.698%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.952%;top:55.755%;width:0.081%;height:3.005%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:70.257%;top:55.755%;width:0.081%;height:3.005%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.152%;top:55.755%;width:0.081%;height:3.005%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p1-3" style="left:12.413%;top:55.869%;width:57.549%;height:2.825%;font-size:1.8470cqw;" aria-label="Campo p1-3">
<input class="pdf-field" data-key="p1-4" style="left:70.717%;top:55.869%;width:17.140%;height:2.825%;font-size:1.8470cqw;" aria-label="Campo p1-4">
<i class="pdf-fill" style="left:11.952%;top:58.761%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.033%;top:58.761%;width:58.223%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:70.257%;top:58.761%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:70.337%;top:58.761%;width:17.815%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.152%;top:58.761%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.952%;top:58.818%;width:0.081%;height:3.020%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:70.257%;top:58.818%;width:0.081%;height:3.020%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.152%;top:58.818%;width:0.081%;height:3.020%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p1-5" style="left:12.413%;top:58.932%;width:57.549%;height:2.839%;font-size:1.8470cqw;" aria-label="Campo p1-5">
<input class="pdf-field" data-key="p1-6" style="left:70.717%;top:58.932%;width:17.140%;height:2.839%;font-size:1.8470cqw;" aria-label="Campo p1-6">
<i class="pdf-fill" style="left:11.952%;top:61.837%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.952%;top:61.837%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.033%;top:61.837%;width:58.223%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:70.257%;top:61.837%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:70.337%;top:61.837%;width:17.815%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.152%;top:61.837%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.152%;top:61.837%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:63.532%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:63.532%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:63.532%;width:18.923%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:30.998%;top:63.532%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:31.078%;top:63.532%;width:57.034%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:63.532%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:63.532%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:63.589%;width:0.081%;height:2.350%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:30.998%;top:63.589%;width:0.081%;height:2.350%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:63.589%;width:0.081%;height:2.350%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p1-7" style="left:31.458%;top:63.703%;width:56.359%;height:2.170%;font-size:1.8470cqw;" aria-label="Campo p1-7">
<span class="pdf-t sans b j" style="left:12.980%;top:63.995%;font-size:2.0149cqw;width:15.217%;">No. De Bancada</span>
<i class="pdf-fill" style="left:11.993%;top:65.939%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:65.939%;width:18.923%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:30.998%;top:65.939%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:31.078%;top:65.939%;width:57.034%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:65.939%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:65.996%;width:0.081%;height:2.350%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:30.998%;top:65.996%;width:0.081%;height:2.350%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:65.996%;width:0.081%;height:2.350%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p1-8" style="left:31.458%;top:66.110%;width:56.359%;height:2.170%;font-size:1.8470cqw;" aria-label="Campo p1-8">
<span class="pdf-t sans b j" style="left:12.980%;top:66.402%;font-size:2.0149cqw;width:10.940%;">Professor 1</span>
<i class="pdf-fill" style="left:11.993%;top:68.346%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:68.346%;width:18.923%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:30.998%;top:68.346%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:31.078%;top:68.346%;width:57.034%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:68.346%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:68.403%;width:0.081%;height:2.350%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:30.998%;top:68.403%;width:0.081%;height:2.350%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:68.403%;width:0.081%;height:2.350%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p1-9" style="left:31.458%;top:68.517%;width:56.359%;height:2.170%;font-size:1.8470cqw;" aria-label="Campo p1-9">
<span class="pdf-t sans b j" style="left:12.980%;top:68.809%;font-size:2.0149cqw;width:10.940%;">Professor 2</span>
<i class="pdf-fill" style="left:11.993%;top:70.753%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:70.753%;width:18.923%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:30.998%;top:70.753%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:31.078%;top:70.753%;width:57.034%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:70.753%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:70.810%;width:0.081%;height:2.364%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:30.998%;top:70.810%;width:0.081%;height:2.364%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:70.810%;width:0.081%;height:2.364%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p1-10" style="left:31.458%;top:70.924%;width:56.359%;height:2.184%;font-size:1.8470cqw;" aria-label="Campo p1-10">
<span class="pdf-t sans b j" style="left:12.980%;top:71.216%;font-size:2.0149cqw;width:13.983%;">Dia da semana</span>
<i class="pdf-fill" style="left:11.993%;top:73.175%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:73.175%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:73.175%;width:18.923%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:30.998%;top:73.175%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:31.078%;top:73.175%;width:57.034%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:73.175%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:73.175%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p1-11" style="left:22.086%;top:74.835%;width:42.649%;height:2.350%;font-size:2.3440cqw;" aria-label="Campo p1-11">
<span class="pdf-t sans b" style="left:11.912%;top:74.953%;font-size:2.6798cqw;width:8.422%;">NOTA:</span>
<span class="pdf-t sans b j" style="left:32.509%;top:86.100%;font-size:3.0224cqw;width:35.007%;">3º Quadrimestre de 2026</span>
</section>
<section class="pdf-page" data-page="2" aria-label="Página 2">
<span class="pdf-t sans b j" style="left:27.975%;top:8.486%;font-size:2.6798cqw;width:44.054%;">Exp. 6: Circuitos Integrados CMOS</span>
<i class="pdf-fill" style="left:27.975%;top:10.400%;width:44.054%;height:0.199%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans b j" style="left:11.912%;top:12.775%;font-size:1.8537cqw;width:24.506%;">1. Objetivos da experiência</span>
<span class="pdf-t sans j" style="left:11.912%;top:16.421%;font-size:1.8537cqw;width:76.193%;">Este experimento tem como principal objetivo o levantamento experimental das principais</span>
<span class="pdf-t sans j" style="left:11.912%;top:17.916%;font-size:1.8537cqw;width:76.175%;">características estáticas e dinâmicas de um inversor CMOS e analisar circuitos CMOS</span>
<span class="pdf-t sans j" style="left:11.912%;top:19.412%;font-size:1.8537cqw;width:36.961%;">básicos, tais como portas lógicas e multiplex.</span>
<span class="pdf-t sans b j" style="left:11.912%;top:23.058%;font-size:1.8537cqw;width:48.003%;">2. Circuito Integrado que será utilizado na experiência</span>
<span class="pdf-t sans j" style="left:11.912%;top:26.690%;font-size:1.8537cqw;width:76.225%;">Para esta experiência será utilizado o circuito integrado CD4007. Este circuito integrado</span>
<span class="pdf-t sans j" style="left:11.912%;top:28.186%;font-size:1.8537cqw;width:76.271%;">possui um arranjo de três transistores MOS canal n (NMOS) e três transistores MOS canal p</span>
<span class="pdf-t sans j" style="left:11.912%;top:29.695%;font-size:1.8537cqw;width:47.237%;">(PMOS), que estão interligados como mostrado na Fig. 1.</span>
<img class="pdf-img" src="assets/roteiro/exp6/p2-fig1.webp" alt="Observação importante" style="left:11.905%;top:31.149%;width:76.462%;height:26.818%;" draggable="false">
<span class="pdf-t sans b j" style="left:11.912%;top:59.170%;font-size:1.8537cqw;width:20.630%;">Observação importante</span>
<span class="pdf-t sans j" style="left:32.529%;top:59.170%;font-size:1.8537cqw;width:55.622%;">: Nos circuitos tipicamente implementados com o CD 4007, deve-se</span>
<i class="pdf-fill" style="left:11.912%;top:60.498%;width:20.616%;height:0.142%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans j" style="left:11.912%;top:60.680%;font-size:1.8537cqw;width:76.177%;">conectar o pino 7 ao ponto de menor potencial (GND por exemplo) e o pino 14 ao ponto de</span>
<span class="pdf-t sans j" style="left:11.912%;top:62.175%;font-size:1.8537cqw;width:65.719%;">maior potencial (VDD), para correta polarização dos substratos dos transistores.</span>
<span class="pdf-t sans j" style="left:11.912%;top:66.591%;font-size:1.8537cqw;width:76.195%;">Além da representação utilizada na Fig. 1 para transistores canal n e p, outras formas também</span>
<span class="pdf-t sans j" style="left:11.912%;top:68.100%;font-size:1.8537cqw;width:41.495%;">podem ser utilizadas, como apresentado na Fig. 2.</span>
<img class="pdf-img" src="assets/roteiro/exp6/p2-fig2.webp" alt="Circuitos Integrados CMOS" style="left:17.609%;top:71.052%;width:64.763%;height:17.317%;" draggable="false">
<i class="pdf-fill" style="left:11.670%;top:89.814%;width:76.664%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t j" style="left:11.892%;top:90.054%;font-size:2.0149cqw;width:22.390%;">Circuitos Integrados CMOS</span>
<span class="pdf-t" style="left:86.077%;top:90.054%;font-size:2.0149cqw;width:0.967%;">2</span>
</section>
<section class="pdf-page" data-page="3" aria-label="Página 3">
<span class="pdf-t sans b j" style="left:11.912%;top:8.442%;font-size:1.8537cqw;width:49.877%;">3. Procedimento Experimental e Análise dos Resultados</span>
<span class="pdf-t sans b j" data-step="static-transfer" style="left:14.935%;top:12.091%;font-size:1.8537cqw;width:67.520%;">3.1. (2,0 pontos) Levantamento da Característica de Transferência Estática (V</span>
<span class="pdf-t sans b j" style="left:83.716%;top:12.091%;font-size:1.8537cqw;width:2.731%;">x V</span>
<span class="pdf-t sans b" style="left:87.225%;top:12.091%;font-size:1.8537cqw;width:0.604%;">)</span>
<span class="pdf-t sans b" style="left:82.447%;top:12.643%;font-size:1.1686cqw;width:0.786%;">S</span>
<span class="pdf-t sans b" style="left:86.440%;top:12.643%;font-size:1.1686cqw;width:0.779%;">E</span>
<span class="pdf-t sans b j" style="left:18.561%;top:13.487%;font-size:1.8537cqw;width:16.628%;">do Inversor CMOS.</span>
<span class="pdf-t sans j" style="left:15.499%;top:17.233%;font-size:1.8537cqw;width:72.283%;">Utilizando o CD4007, pode-se implementar o inversor CMOS de três maneiras diferentes,</span>
<span class="pdf-t sans j" style="left:15.499%;top:18.728%;font-size:1.8537cqw;width:23.297%;">conforme indicado na Fig. 3.</span>
<img class="pdf-img" src="assets/roteiro/exp6/p3-fig1.webp" alt="Fig. 3 – Três alternativas para se implementar um inversor CMOS com o CD4007." style="left:21.412%;top:21.690%;width:61.849%;height:20.324%;" draggable="false">
<span class="pdf-t sans j" style="left:18.158%;top:43.030%;font-size:1.8537cqw;width:66.730%;">Fig. 3 – Três alternativas para se implementar um inversor CMOS com o CD4007.</span>
<span class="pdf-t sans j" data-step="static-transfer" style="left:15.499%;top:46.263%;font-size:1.8537cqw;width:66.039%;">3.1.1. Utilizando o inversor indicado na Fig. 3b, monte o circuito da Fig. 4 com V</span>
<span class="pdf-t sans j" style="left:83.777%;top:46.263%;font-size:1.8537cqw;width:4.390%;">= 5V.</span>
<span class="pdf-t sans" style="left:81.520%;top:46.816%;font-size:1.1686cqw;width:1.693%;">DD</span>
<span class="pdf-t sans j" style="left:20.737%;top:47.645%;font-size:1.8537cqw;width:67.436%;">Configure o gerador de tensão para aplicar na entrada uma onda triangular de</span>
<span class="pdf-t sans j" style="left:20.737%;top:48.984%;font-size:1.8537cqw;width:12.424%;">1 KHz com 5 V</span>
<span class="pdf-t sans j" style="left:34.967%;top:48.984%;font-size:1.8537cqw;width:53.198%;">e nível CC (offset) de 2,5 V. Utilize o gerador na configuração de</span>
<span class="pdf-t sans" style="left:33.154%;top:49.536%;font-size:1.1686cqw;width:1.290%;">pp</span>
<span class="pdf-t sans j" style="left:20.737%;top:50.365%;font-size:1.8537cqw;width:67.384%;">alta impedância (High Z). Observe a curva de transferência através do</span>
<span class="pdf-t sans b j" style="left:20.737%;top:51.704%;font-size:1.8537cqw;width:22.693%;">osciloscópio no modo XY</span>
<span class="pdf-t sans j" style="left:43.994%;top:51.704%;font-size:1.8537cqw;width:5.910%;">onde V</span>
<span class="pdf-t sans j" style="left:51.029%;top:51.704%;font-size:1.8537cqw;width:2.886%;">= V</span>
<span class="pdf-t sans j" style="left:55.261%;top:51.704%;font-size:1.8537cqw;width:2.827%;">e V</span>
<span class="pdf-t sans j" style="left:59.431%;top:51.704%;font-size:1.8537cqw;width:2.886%;">= V</span>
<span class="pdf-t sans j" style="left:63.099%;top:51.704%;font-size:1.8537cqw;width:25.055%;">. Coloque ambos os canais na</span>
<span class="pdf-t sans" style="left:49.901%;top:52.256%;font-size:1.1686cqw;width:0.786%;">E</span>
<span class="pdf-t sans" style="left:53.911%;top:52.256%;font-size:1.1686cqw;width:0.786%;">X</span>
<span class="pdf-t sans" style="left:58.081%;top:52.256%;font-size:1.1686cqw;width:0.786%;">S</span>
<span class="pdf-t sans" style="left:62.313%;top:52.256%;font-size:1.1686cqw;width:0.779%;">Y</span>
<span class="pdf-t sans j" style="left:20.737%;top:53.074%;font-size:1.8537cqw;width:15.410%;">escala de 1V/div e</span>
<span class="pdf-t sans b" style="left:36.781%;top:53.074%;font-size:1.8537cqw;width:1.338%;">R</span>
<span class="pdf-t sans b j" style="left:39.138%;top:53.074%;font-size:1.8537cqw;width:4.715%;">= 0 Ω</span>
<span class="pdf-t sans j" style="left:44.437%;top:53.074%;font-size:1.8537cqw;width:43.718%;">(caixa de resistências). Deve-se observar uma curva</span>
<span class="pdf-t sans b" style="left:38.110%;top:53.626%;font-size:1.1686cqw;width:0.645%;">1</span>
<span class="pdf-t sans j" style="left:20.737%;top:54.456%;font-size:1.8537cqw;width:67.431%;">semelhante à mostrada na Fig. 4b. Determine as margens de ruído em nível baixo</span>
<span class="pdf-t sans" style="left:20.737%;top:55.794%;font-size:1.8537cqw;width:3.514%;">(MR</span>
<span class="pdf-t sans j" style="left:24.888%;top:55.794%;font-size:1.8537cqw;width:16.598%;">), em nível alto (MR</span>
<span class="pdf-t sans j" style="left:42.342%;top:55.794%;font-size:1.8537cqw;width:26.086%;">), tensão de transição lógica (V</span>
<span class="pdf-t sans j" style="left:69.410%;top:55.794%;font-size:1.8537cqw;width:18.745%;">) com o osciloscópio e</span>
<span class="pdf-t sans" style="left:24.243%;top:56.347%;font-size:1.1686cqw;width:0.650%;">L</span>
<span class="pdf-t sans" style="left:41.495%;top:56.347%;font-size:1.1686cqw;width:0.844%;">H</span>
<span class="pdf-t sans" style="left:68.443%;top:56.347%;font-size:1.1686cqw;width:0.972%;">th</span>
<span class="pdf-t sans" style="left:80.795%;top:57.062%;font-size:1.8537cqw;width:0.504%;">.</span>
<span class="pdf-t sans j" style="left:20.737%;top:57.176%;font-size:1.8537cqw;width:15.412%;">anote na Tabela 1.</span>
<span class="pdf-t sans b j" style="left:36.680%;top:57.176%;font-size:1.8537cqw;width:44.120%;">Não utilize o sincronismo externo para o modo XY</span>
<span class="pdf-t sans b j" style="left:20.011%;top:59.255%;font-size:1.8537cqw;width:8.119%;">ANEXO 1</span>
<span class="pdf-t sans j" style="left:28.640%;top:59.255%;font-size:1.8537cqw;width:57.880%;">- Anexar a curva de transferência obtida, impressa com o programa de</span>
<span class="pdf-t sans j" style="left:20.011%;top:60.623%;font-size:1.8537cqw;width:29.890%;">captura de imagens do osciloscópio.</span>
<img class="pdf-img" src="assets/roteiro/exp6/p3-fig2.webp" alt="Fig. 4a – Circuito para obtenção da Curva de Transferência Estática do inversor CMOS." style="left:13.802%;top:62.775%;width:73.670%;height:22.788%;" draggable="false">
<span class="pdf-t sans j" style="left:14.008%;top:87.104%;font-size:1.8537cqw;width:71.324%;">Fig. 4a – Circuito para obtenção da Curva de Transferência Estática do inversor CMOS.</span>
<i class="pdf-fill" style="left:11.670%;top:89.814%;width:76.664%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t j" style="left:11.892%;top:90.054%;font-size:2.0149cqw;width:22.390%;">Circuitos Integrados CMOS</span>
<span class="pdf-t" style="left:86.077%;top:90.054%;font-size:2.0149cqw;width:0.967%;">3</span>
</section>
<section class="pdf-page" data-page="4" aria-label="Página 4">
<img class="pdf-img" src="assets/roteiro/exp6/p4-fig1.webp" alt="Fig. 4b – Curva de Transferência Estática do inversor CMOS com indicação dos parâmetros" style="left:16.808%;top:10.801%;width:66.504%;height:38.020%;" draggable="false">
<span class="pdf-t sans j" style="left:12.255%;top:49.853%;font-size:1.8537cqw;width:75.082%;">Fig. 4b – Curva de Transferência Estática do inversor CMOS com indicação dos parâmetros</span>
<span class="pdf-t sans j" style="left:42.906%;top:51.348%;font-size:1.8537cqw;width:14.168%;">elétricos básicos.</span>
<span class="pdf-t sans j" data-step="static-current" style="left:15.499%;top:55.310%;font-size:1.8537cqw;width:34.933%;">3.1.2. Modifique a posição do canal 2 (V</span>
<span class="pdf-t sans j" style="left:51.190%;top:55.310%;font-size:1.8537cqw;width:34.181%;">) de modo a medir a tensão no resistor</span>
<span class="pdf-t sans b" style="left:86.218%;top:55.310%;font-size:1.8537cqw;width:1.338%;">R</span>
<span class="pdf-t sans" style="left:50.425%;top:55.862%;font-size:1.1686cqw;width:0.779%;">Y</span>
<span class="pdf-t sans b" style="left:87.548%;top:55.862%;font-size:1.1686cqw;width:0.625%;">1</span>
<span class="pdf-t sans b j" style="left:20.737%;top:56.820%;font-size:1.8537cqw;width:6.730%;">= 100 Ω</span>
<span class="pdf-t sans j" style="left:28.076%;top:56.820%;font-size:1.8537cqw;width:60.097%;">que é proporcional a corrente total da alimentação do inversor. Deve ser</span>
<span class="pdf-t sans j" style="left:20.737%;top:58.415%;font-size:1.8537cqw;width:67.430%;">observada uma curva semelhante à mostrada na Fig. 5. Estime a corrente máxima</span>
<span class="pdf-t sans" style="left:20.737%;top:60.010%;font-size:1.8537cqw;width:1.140%;">(I</span>
<span class="pdf-t sans j" style="left:25.794%;top:60.010%;font-size:1.8537cqw;width:62.378%;">) através da medida da tensão máxima no resistor utilizando os cursores do</span>
<span class="pdf-t sans" style="left:21.885%;top:60.563%;font-size:1.1686cqw;width:3.907%;">DDmax</span>
<span class="pdf-t sans j" style="left:20.737%;top:61.620%;font-size:1.8537cqw;width:67.430%;">osciloscópio e anote na tabela 1. Para melhor visualização desta curva, acione</span>
<span class="pdf-t sans j" style="left:20.737%;top:62.987%;font-size:1.8537cqw;width:43.933%;">ACQUIRE e selecione o modo “ALTA RESOLUÇÃO”.</span>
<span class="pdf-t sans b j" style="left:20.011%;top:65.337%;font-size:1.8537cqw;width:8.119%;">ANEXO 2</span>
<span class="pdf-t sans j" style="left:28.640%;top:65.337%;font-size:1.8537cqw;width:57.195%;">- Imprima o resultado utilizando o programa de captura de imagem do</span>
<span class="pdf-t sans" style="left:20.011%;top:66.833%;font-size:1.8537cqw;width:10.362%;">osciloscópio.</span>
<span class="pdf-t sans j" style="left:28.701%;top:68.926%;font-size:1.8537cqw;width:42.180%;">Tabela 1 – Parâmetros Estáticos do Inversor CMOS</span>
<i class="pdf-fill" style="left:19.689%;top:71.736%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.689%;top:71.736%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.770%;top:71.736%;width:39.158%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.928%;top:71.736%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:59.008%;top:71.736%;width:21.382%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.392%;top:71.736%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.392%;top:71.736%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.689%;top:71.793%;width:0.081%;height:3.076%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.928%;top:71.793%;width:0.081%;height:3.076%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.392%;top:71.793%;width:0.081%;height:3.076%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans b j" style="left:30.071%;top:72.558%;font-size:1.8537cqw;width:18.500%;">Parâmetros estáticos</span>
<span class="pdf-t sans b" style="left:66.066%;top:72.558%;font-size:1.8954cqw;width:1.293%;">V</span>
<span class="pdf-t sans b j" style="left:69.655%;top:72.558%;font-size:1.8954cqw;width:3.849%;">= 5V</span>
<span class="pdf-t sans b" style="left:67.355%;top:73.111%;font-size:1.1893cqw;width:1.760%;">DD</span>
<i class="pdf-fill" style="left:19.689%;top:74.869%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.770%;top:74.869%;width:39.158%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.928%;top:74.869%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:59.008%;top:74.869%;width:21.382%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.392%;top:74.869%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.689%;top:74.927%;width:0.081%;height:3.079%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.928%;top:74.927%;width:0.081%;height:3.079%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.392%;top:74.927%;width:0.081%;height:3.079%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p4-1" style="left:59.388%;top:75.040%;width:20.708%;height:2.900%;font-size:1.8470cqw;" aria-label="Campo p4-1">
<span class="pdf-t sans j" style="left:20.374%;top:75.824%;font-size:1.8537cqw;width:30.241%;">Margem de ruído em nível baixo: MR</span>
<span class="pdf-t sans" style="left:51.835%;top:75.824%;font-size:1.8537cqw;width:2.337%;">(V)</span>
<span class="pdf-t sans" style="left:50.606%;top:76.203%;font-size:1.3500cqw;width:0.746%;">L</span>
<i class="pdf-fill" style="left:19.689%;top:78.006%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.770%;top:78.006%;width:39.158%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.928%;top:78.006%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:59.008%;top:78.006%;width:21.382%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.392%;top:78.006%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.689%;top:78.063%;width:0.081%;height:3.062%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.928%;top:78.063%;width:0.081%;height:3.062%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.392%;top:78.063%;width:0.081%;height:3.062%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p4-2" style="left:59.388%;top:78.177%;width:20.708%;height:2.882%;font-size:1.8470cqw;" aria-label="Campo p4-2">
<span class="pdf-t sans j" style="left:20.374%;top:78.929%;font-size:1.8537cqw;width:28.807%;">Margem de ruído em nível alto: MR</span>
<span class="pdf-t sans" style="left:50.606%;top:78.929%;font-size:1.8537cqw;width:2.317%;">(V)</span>
<span class="pdf-t sans" style="left:49.176%;top:79.308%;font-size:1.3500cqw;width:0.947%;">H</span>
<i class="pdf-fill" style="left:19.689%;top:81.126%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.770%;top:81.126%;width:39.158%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.928%;top:81.126%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:59.008%;top:81.126%;width:21.382%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.392%;top:81.126%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.689%;top:81.183%;width:0.081%;height:2.906%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.928%;top:81.183%;width:0.081%;height:2.906%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.392%;top:81.183%;width:0.081%;height:2.906%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p4-3" style="left:59.388%;top:81.297%;width:20.708%;height:2.725%;font-size:1.8470cqw;" aria-label="Campo p4-3">
<span class="pdf-t sans j" style="left:20.374%;top:81.934%;font-size:1.8537cqw;width:24.211%;">Tensão de transição lógica: V</span>
<span class="pdf-t sans" style="left:46.009%;top:81.934%;font-size:1.8537cqw;width:2.341%;">(V)</span>
<span class="pdf-t sans" style="left:44.578%;top:82.486%;font-size:1.1686cqw;width:0.967%;">th</span>
<i class="pdf-fill" style="left:19.689%;top:84.088%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.770%;top:84.088%;width:39.158%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.928%;top:84.088%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:59.008%;top:84.088%;width:21.382%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.392%;top:84.088%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.689%;top:84.145%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.928%;top:84.145%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.392%;top:84.145%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p4-4" style="left:59.388%;top:84.259%;width:20.708%;height:2.754%;font-size:1.8470cqw;" aria-label="Campo p4-4">
<span class="pdf-t sans j" style="left:20.374%;top:84.911%;font-size:1.8537cqw;width:28.551%;">Corrente máxima de alimentação: I</span>
<span class="pdf-t sans" style="left:53.125%;top:84.911%;font-size:1.8537cqw;width:3.385%;">(µA)</span>
<span class="pdf-t sans" style="left:48.934%;top:85.463%;font-size:1.1686cqw;width:3.909%;">DDmax</span>
<i class="pdf-fill" style="left:19.689%;top:87.079%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.689%;top:87.079%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.770%;top:87.079%;width:39.158%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.928%;top:87.079%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:59.008%;top:87.079%;width:21.382%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.392%;top:87.079%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.392%;top:87.079%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.670%;top:89.814%;width:76.664%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t j" style="left:11.892%;top:90.054%;font-size:2.0149cqw;width:22.390%;">Circuitos Integrados CMOS</span>
<span class="pdf-t" style="left:86.077%;top:90.054%;font-size:2.0149cqw;width:0.967%;">4</span>
</section>
<section class="pdf-page" data-page="5" aria-label="Página 5">
<img class="pdf-img" src="assets/roteiro/exp6/p5-fig1.webp" alt="Fig. 5 – Tensão na saída do inversor (V" style="left:28.402%;top:9.377%;width:46.214%;height:31.251%;" draggable="false">
<span class="pdf-t sans j" style="left:18.621%;top:42.788%;font-size:1.8537cqw;width:32.295%;">Fig. 5 – Tensão na saída do inversor (V</span>
<span class="pdf-t sans j" style="left:52.178%;top:42.788%;font-size:1.8537cqw;width:2.808%;">= V</span>
<span class="pdf-t sans j" style="left:55.744%;top:42.788%;font-size:1.8537cqw;width:26.593%;">) e da corrente de alimentação (I</span>
<span class="pdf-t sans" style="left:84.018%;top:42.788%;font-size:1.8537cqw;width:0.625%;">)</span>
<span class="pdf-t sans" style="left:50.908%;top:43.340%;font-size:1.1686cqw;width:0.786%;">S</span>
<span class="pdf-t sans" style="left:54.979%;top:43.340%;font-size:1.1686cqw;width:0.779%;">Y</span>
<span class="pdf-t sans" style="left:82.346%;top:43.340%;font-size:1.1686cqw;width:1.690%;">DD</span>
<span class="pdf-t sans j" style="left:32.851%;top:44.269%;font-size:1.8537cqw;width:28.975%;">em função da tensão na entrada (V</span>
<span class="pdf-t sans j" style="left:62.937%;top:44.269%;font-size:1.8537cqw;width:2.827%;">= V</span>
<span class="pdf-t sans" style="left:66.549%;top:44.269%;font-size:1.8537cqw;width:0.604%;">)</span>
<span class="pdf-t sans" style="left:61.829%;top:44.822%;font-size:1.1686cqw;width:0.786%;">E</span>
<span class="pdf-t sans" style="left:65.758%;top:44.822%;font-size:1.1686cqw;width:0.779%;">X</span>
<span class="pdf-t sans b j" style="left:11.912%;top:48.058%;font-size:1.8537cqw;width:13.147%;">Questão 1 (0,5)</span>
<span class="pdf-t sans j" style="left:25.069%;top:48.058%;font-size:1.8537cqw;width:34.665%;">: Baseado nos resultados acima responda:</span>
<span class="pdf-t sans j" style="left:11.912%;top:51.049%;font-size:1.8537cqw;width:76.188%;">- Qual a potência dissipada pelo inversor quando sua saída permanece estável em um dos</span>
<span class="pdf-t sans j" style="left:11.912%;top:52.561%;font-size:1.8537cqw;width:45.504%;">níveis lógicos possíveis (0 ou 1)? Explique sua reposta.</span>
<textarea class="pdf-area" data-key="p5-1" style="left:11.892%;top:54.972%;width:76.810%;height:10.156%;font-size:1.8470cqw;" aria-label="Espaço para resposta p5-1"></textarea>
<span class="pdf-t sans j" style="left:11.912%;top:66.078%;font-size:1.8537cqw;width:76.177%;">- O que ocorre com a potência dinâmica em função da frequência, ou seja, a potência</span>
<span class="pdf-t sans j" style="left:11.912%;top:67.573%;font-size:1.8537cqw;width:76.201%;">dissipada pelo inversor CMOS quando for aplicada na entrada uma onda quadrada de</span>
<span class="pdf-t sans j" style="left:11.912%;top:69.069%;font-size:1.8537cqw;width:24.647%;">frequência variável? Explique.</span>
<textarea class="pdf-area" data-key="p5-2" style="left:11.892%;top:71.479%;width:76.810%;height:16.438%;font-size:1.8470cqw;" aria-label="Espaço para resposta p5-2"></textarea>
<i class="pdf-fill" style="left:11.670%;top:89.814%;width:76.664%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t j" style="left:11.892%;top:90.054%;font-size:2.0149cqw;width:22.390%;">Circuitos Integrados CMOS</span>
<span class="pdf-t" style="left:86.077%;top:90.054%;font-size:2.0149cqw;width:0.967%;">5</span>
</section>
<section class="pdf-page" data-page="6" aria-label="Página 6">
<span class="pdf-t sans b j" data-step="dynamic" style="left:14.935%;top:8.442%;font-size:1.8537cqw;width:70.296%;">3.2. (2,0 pontos) Levantamento das Características Dinâmicas do Inversor CMOS</span>
<span class="pdf-t sans j" data-step="dynamic" data-variant="0" style="left:14.773%;top:12.917%;font-size:1.8537cqw;width:70.139%;">3.2.1. Utilizando o mesmo inversor da Fig. 3b, monte o circuito da Fig. 6. Ajustando V</span>
<span class="pdf-t sans" style="left:87.105%;top:12.917%;font-size:1.8537cqw;width:1.088%;">=</span>
<span class="pdf-t sans" style="left:84.908%;top:13.469%;font-size:1.1686cqw;width:1.693%;">DD</span>
<span class="pdf-t sans j" style="left:20.011%;top:14.441%;font-size:1.8537cqw;width:6.327%;">5 V e V</span>
<span class="pdf-t sans j" style="left:27.507%;top:14.441%;font-size:1.8537cqw;width:60.631%;">para uma onda quadrada de 0 a 5 V com 100 KHz (impedância de saída</span>
<span class="pdf-t sans" style="left:26.338%;top:14.993%;font-size:1.1686cqw;width:0.786%;">E</span>
<span class="pdf-t sans j" style="left:20.011%;top:15.951%;font-size:1.8537cqw;width:68.177%;">do gerador de ondas em “HIGH Z”), preencha a Tabela 2 com os tempos definidos</span>
<span class="pdf-t sans j" style="left:20.011%;top:17.446%;font-size:1.8537cqw;width:8.560%;">na Fig. 7.</span>
<span class="pdf-t sans b j" style="left:29.527%;top:17.446%;font-size:1.8537cqw;width:58.618%;">(Verifique se a caixa de capacitâncias já tem uma capacitância</span>
<span class="pdf-t sans b" style="left:20.011%;top:18.942%;font-size:1.8537cqw;width:6.842%;">inicial!).</span>
<img class="pdf-img" src="assets/roteiro/exp6/p6-fig1.webp" alt="Fig. 6 – Circuito para determinação das características dinâmicas do inversor CMOS" style="left:14.264%;top:22.326%;width:73.440%;height:23.798%;" draggable="false">
<span class="pdf-t sans j" style="left:15.337%;top:46.449%;font-size:1.8537cqw;width:68.701%;">Fig. 6 – Circuito para determinação das características dinâmicas do inversor CMOS</span>
<span class="pdf-t sans j" style="left:11.912%;top:49.454%;font-size:1.8537cqw;width:17.776%;">Os tempos de subida,</span>
<span class="pdf-t sans i" style="left:30.151%;top:49.454%;font-size:1.8537cqw;width:0.515%;">t</span>
<span class="pdf-t sans i j" style="left:31.320%;top:49.454%;font-size:1.8537cqw;width:8.154%;">(rise time)</span>
<span class="pdf-t sans j" style="left:39.460%;top:49.454%;font-size:1.8537cqw;width:9.353%;">, e descida,</span>
<span class="pdf-t sans i" style="left:49.276%;top:49.454%;font-size:1.8537cqw;width:0.515%;">t</span>
<span class="pdf-t sans i j" style="left:50.385%;top:49.454%;font-size:1.8537cqw;width:7.508%;">(fall time)</span>
<span class="pdf-t sans j" style="left:57.900%;top:49.454%;font-size:1.8537cqw;width:30.289%;">, de um inversor CMOS são definidos</span>
<span class="pdf-t sans i" style="left:30.675%;top:50.006%;font-size:1.1686cqw;width:0.383%;">r</span>
<span class="pdf-t sans i" style="left:49.800%;top:50.006%;font-size:1.1686cqw;width:0.322%;">f</span>
<span class="pdf-t sans j" style="left:11.912%;top:50.949%;font-size:1.8537cqw;width:64.739%;">como os intervalos tempo que o sinal de saída leva para ir de 10% a 90% de V</span>
<span class="pdf-t sans j" style="left:78.860%;top:50.949%;font-size:1.8537cqw;width:9.327%;">e de 90% a</span>
<span class="pdf-t sans" style="left:76.644%;top:51.502%;font-size:1.1686cqw;width:1.693%;">DD</span>
<span class="pdf-t sans j" style="left:11.912%;top:52.462%;font-size:1.8537cqw;width:7.905%;">10% de V</span>
<span class="pdf-t sans j" style="left:21.502%;top:52.462%;font-size:1.8537cqw;width:43.853%;">, respectivamente. O tempo de atraso na propagação,</span>
<span class="pdf-t sans i" style="left:65.799%;top:52.462%;font-size:1.8537cqw;width:0.515%;">t</span>
<span class="pdf-t sans i j" style="left:67.254%;top:52.462%;font-size:1.8537cqw;width:14.943%;">(propagation time)</span>
<span class="pdf-t sans j" style="left:82.185%;top:52.462%;font-size:1.8537cqw;width:6.007%;">, de um</span>
<span class="pdf-t sans" style="left:19.810%;top:53.014%;font-size:1.1686cqw;width:1.690%;">DD</span>
<span class="pdf-t sans i" style="left:66.327%;top:53.014%;font-size:1.1686cqw;width:0.645%;">p</span>
<span class="pdf-t sans j" style="left:11.912%;top:53.957%;font-size:1.8537cqw;width:76.225%;">inversor CMOS é definido como o intervalo de tempo entre o instante em que o sinal de</span>
<span class="pdf-t sans j" style="left:11.912%;top:55.438%;font-size:1.8537cqw;width:19.214%;">entrada atinge 50% de</span>
<span class="pdf-t sans i" style="left:31.844%;top:55.438%;font-size:1.8537cqw;width:1.236%;">V</span>
<span class="pdf-t sans j" style="left:35.692%;top:55.438%;font-size:1.8537cqw;width:52.457%;">e o instante em que o sinal de saída também atinge 50%. Na</span>
<span class="pdf-t sans i" style="left:33.073%;top:55.991%;font-size:1.1686cqw;width:1.693%;">DD</span>
<span class="pdf-t sans j" style="left:11.912%;top:56.934%;font-size:1.8537cqw;width:76.277%;">realidade, como mostrado na Fig. 7, dois tempos de atraso podem ser considerados: o tempo</span>
<span class="pdf-t sans j" style="left:11.912%;top:58.429%;font-size:1.8537cqw;width:49.830%;">de atraso na propagação da saída ir de baixo para alto,</span>
<span class="pdf-t sans i" style="left:62.736%;top:58.429%;font-size:1.8537cqw;width:0.515%;">t</span>
<span class="pdf-t sans j" style="left:65.537%;top:58.429%;font-size:1.8537cqw;width:22.638%;">, e o tempo de atraso na</span>
<span class="pdf-t sans i" style="left:63.260%;top:58.982%;font-size:1.1686cqw;width:2.273%;">PLH</span>
<span class="pdf-t sans j" style="left:11.912%;top:59.925%;font-size:1.8537cqw;width:37.714%;">propagação de da saída ir de alto para baixo,</span>
<span class="pdf-t sans i" style="left:50.223%;top:59.925%;font-size:1.8537cqw;width:0.515%;">t</span>
<span class="pdf-t sans j" style="left:53.004%;top:59.925%;font-size:1.8537cqw;width:35.159%;">. O tempo de atraso na propagação médio</span>
<span class="pdf-t sans i" style="left:50.747%;top:60.477%;font-size:1.1686cqw;width:2.260%;">PHL</span>
<span class="pdf-t sans i" style="left:11.912%;top:61.420%;font-size:1.8537cqw;width:0.515%;">t</span>
<span class="pdf-t sans j" style="left:13.605%;top:61.420%;font-size:1.8537cqw;width:74.581%;">pode ser calculado pela média destes dois valores ou alternativamente utilizando-se os</span>
<span class="pdf-t sans i" style="left:12.436%;top:61.973%;font-size:1.1686cqw;width:0.645%;">p</span>
<span class="pdf-t sans j" style="left:11.912%;top:62.930%;font-size:1.8537cqw;width:8.522%;">valores de</span>
<span class="pdf-t sans i" style="left:20.958%;top:62.930%;font-size:1.8537cqw;width:0.515%;">t</span>
<span class="pdf-t sans" style="left:22.490%;top:62.930%;font-size:1.8537cqw;width:1.028%;">e</span>
<span class="pdf-t sans i" style="left:24.041%;top:62.930%;font-size:1.8537cqw;width:0.515%;">t</span>
<span class="pdf-t sans j" style="left:24.888%;top:62.930%;font-size:1.8537cqw;width:30.575%;">, como mostra as expressões abaixo:</span>
<span class="pdf-t sans i" style="left:21.482%;top:63.482%;font-size:1.1686cqw;width:0.383%;">r</span>
<span class="pdf-t sans i" style="left:24.565%;top:63.482%;font-size:1.1686cqw;width:0.325%;">f</span>
<img class="pdf-img" src="assets/roteiro/exp6/p6-fig2.webp" alt="Onde C" style="left:12.047%;top:65.857%;width:75.895%;height:17.446%;" draggable="false">
<span class="pdf-t sans j" style="left:11.912%;top:85.138%;font-size:1.8537cqw;width:6.274%;">Onde C</span>
<span class="pdf-t sans j" style="left:19.085%;top:85.138%;font-size:1.8537cqw;width:6.053%;">= C + C</span>
<span class="pdf-t sans j" style="left:25.714%;top:85.138%;font-size:1.8537cqw;width:62.452%;">é a capacitância total na saída do inversor considerando que ele vai alimentar</span>
<span class="pdf-t sans" style="left:18.178%;top:85.691%;font-size:1.1686cqw;width:0.645%;">L</span>
<span class="pdf-t sans" style="left:25.129%;top:85.691%;font-size:1.1686cqw;width:0.262%;">i</span>
<span class="pdf-t sans j" style="left:11.912%;top:86.634%;font-size:1.8537cqw;width:32.030%;">outro circuito digital com capacitância C</span>
<span class="pdf-t sans j" style="left:44.175%;top:86.634%;font-size:1.8537cqw;width:43.992%;">. (O valor típico da capacitância de entrada do Inversor</span>
<span class="pdf-t sans" style="left:43.933%;top:87.186%;font-size:1.1686cqw;width:0.259%;">i</span>
<span class="pdf-t sans j" style="left:11.912%;top:88.129%;font-size:1.8537cqw;width:46.210%;">CMOS do CI CD4007 usado nesta experiência é 10 pF.)</span>
<i class="pdf-fill" style="left:11.670%;top:89.814%;width:76.664%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t j" style="left:11.892%;top:90.054%;font-size:2.0149cqw;width:22.390%;">Circuitos Integrados CMOS</span>
<span class="pdf-t" style="left:86.077%;top:90.054%;font-size:2.0149cqw;width:0.967%;">6</span>
</section>
<section class="pdf-page" data-page="7" aria-label="Página 7">
<img class="pdf-img" src="assets/roteiro/exp6/p7-fig1.webp" alt="Fig. 7 – Tempos de subida (t" style="left:15.229%;top:11.792%;width:70.379%;height:22.877%;" draggable="false">
<span class="pdf-t sans j" style="left:16.627%;top:36.151%;font-size:1.8537cqw;width:23.409%;">Fig. 7 – Tempos de subida (t</span>
<span class="pdf-t sans j" style="left:40.427%;top:36.151%;font-size:1.8537cqw;width:9.586%;">), descida (t</span>
<span class="pdf-t sans j" style="left:50.344%;top:36.151%;font-size:1.8537cqw;width:29.676%;">), atraso de propagação na subida (t</span>
<span class="pdf-t sans" style="left:82.306%;top:36.151%;font-size:1.8537cqw;width:1.127%;">),</span>
<span class="pdf-t sans" style="left:40.045%;top:36.703%;font-size:1.1686cqw;width:0.389%;">r</span>
<span class="pdf-t sans" style="left:50.022%;top:36.703%;font-size:1.1686cqw;width:0.325%;">f</span>
<span class="pdf-t sans" style="left:80.029%;top:36.703%;font-size:1.1686cqw;width:2.273%;">PLH</span>
<span class="pdf-t sans j" style="left:42.261%;top:37.632%;font-size:1.8537cqw;width:12.118%;">e na descida (t</span>
<span class="pdf-t sans" style="left:56.671%;top:37.632%;font-size:1.8537cqw;width:1.128%;">).</span>
<span class="pdf-t sans" style="left:54.394%;top:38.184%;font-size:1.1686cqw;width:2.278%;">PHL</span>
<span class="pdf-t sans j" style="left:25.250%;top:42.147%;font-size:1.8537cqw;width:50.044%;">Tabela 2 – Tempos de atraso na propagação em função de C</span>
<i class="pdf-fill" style="left:12.698%;top:44.501%;width:0.242%;height:0.541%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.698%;top:44.501%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:13.423%;top:44.501%;width:7.616%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.039%;top:44.501%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.764%;top:44.501%;width:6.351%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:28.116%;top:44.501%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:28.842%;top:44.501%;width:7.596%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.438%;top:44.501%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:37.163%;top:44.501%;width:8.805%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:45.968%;top:44.501%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:46.694%;top:44.501%;width:8.789%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:55.482%;top:44.501%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:56.208%;top:44.501%;width:18.339%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.548%;top:44.501%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:75.274%;top:44.501%;width:12.859%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.616%;top:44.501%;width:0.242%;height:0.541%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.132%;top:44.501%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:13.182%;top:44.843%;width:0.242%;height:0.199%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:13.182%;top:44.843%;width:0.242%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:13.423%;top:44.843%;width:7.616%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.039%;top:44.843%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.764%;top:44.843%;width:6.351%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:28.116%;top:44.843%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:28.842%;top:44.843%;width:7.596%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.438%;top:44.843%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:37.163%;top:44.843%;width:8.805%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:45.968%;top:44.843%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:46.694%;top:44.843%;width:8.789%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:55.482%;top:44.843%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:56.208%;top:44.843%;width:18.339%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.548%;top:44.843%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:75.274%;top:44.843%;width:12.859%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.132%;top:44.843%;width:0.242%;height:0.199%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.132%;top:44.843%;width:0.242%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.039%;top:45.014%;width:0.121%;height:0.028%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:28.116%;top:45.014%;width:0.121%;height:0.028%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.438%;top:45.014%;width:0.121%;height:0.028%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:45.968%;top:45.014%;width:0.121%;height:0.028%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:55.482%;top:45.014%;width:0.121%;height:0.028%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.548%;top:45.014%;width:0.121%;height:0.028%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:13.182%;top:45.042%;width:0.242%;height:3.190%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.698%;top:45.042%;width:0.242%;height:3.190%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.039%;top:45.042%;width:0.121%;height:3.190%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:28.116%;top:45.042%;width:0.121%;height:3.190%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.438%;top:45.042%;width:0.121%;height:3.190%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:45.968%;top:45.042%;width:0.121%;height:3.190%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:55.482%;top:45.042%;width:0.121%;height:3.190%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.548%;top:45.042%;width:0.121%;height:3.190%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.616%;top:45.042%;width:0.242%;height:3.190%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.132%;top:45.042%;width:0.242%;height:3.190%;background:rgb(0 0 0)"></i>
<span class="pdf-t" style="left:77.087%;top:45.748%;font-size:1.8537cqw;width:1.018%;">≈</span>
<span class="pdf-t sans j" style="left:15.055%;top:45.779%;font-size:1.8537cqw;width:5.097%;">C (pF)</span>
<span class="pdf-t sans" style="left:22.369%;top:45.779%;font-size:1.8537cqw;width:0.515%;">t</span>
<span class="pdf-t sans" style="left:23.920%;top:45.779%;font-size:1.8537cqw;width:3.022%;">(ns)</span>
<span class="pdf-t sans" style="left:30.111%;top:45.779%;font-size:1.8537cqw;width:0.515%;">t</span>
<span class="pdf-t sans" style="left:31.582%;top:45.779%;font-size:1.8537cqw;width:3.022%;">(ns)</span>
<span class="pdf-t sans" style="left:37.788%;top:45.779%;font-size:1.8537cqw;width:0.515%;">t</span>
<span class="pdf-t sans" style="left:41.757%;top:45.779%;font-size:1.8537cqw;width:3.022%;">(ns)</span>
<span class="pdf-t sans" style="left:47.302%;top:45.779%;font-size:1.8537cqw;width:0.515%;">t</span>
<span class="pdf-t sans" style="left:51.271%;top:45.779%;font-size:1.8537cqw;width:3.022%;">(ns)</span>
<span class="pdf-t sans" style="left:56.711%;top:45.779%;font-size:1.8537cqw;width:0.515%;">t</span>
<span class="pdf-t sans" style="left:58.081%;top:45.779%;font-size:1.8537cqw;width:2.206%;">=(t</span>
<span class="pdf-t sans" style="left:63.219%;top:45.779%;font-size:1.8537cqw;width:1.603%;">+t</span>
<span class="pdf-t sans j" style="left:67.758%;top:45.779%;font-size:1.8537cqw;width:5.622%;">)/2 (ns)</span>
<span class="pdf-t sans" style="left:75.717%;top:45.879%;font-size:1.8537cqw;width:0.515%;">t</span>
<span class="pdf-t sans" style="left:78.095%;top:45.879%;font-size:1.8537cqw;width:1.120%;">(t</span>
<span class="pdf-t sans" style="left:79.727%;top:45.879%;font-size:1.8537cqw;width:1.583%;">+t</span>
<span class="pdf-t sans j" style="left:81.742%;top:45.879%;font-size:1.8537cqw;width:5.645%;">)/4 (ns)</span>
<span class="pdf-t sans" style="left:22.893%;top:46.183%;font-size:1.5112cqw;width:0.504%;">r</span>
<span class="pdf-t sans" style="left:30.635%;top:46.183%;font-size:1.5112cqw;width:0.423%;">f</span>
<span class="pdf-t sans" style="left:38.312%;top:46.183%;font-size:1.5112cqw;width:2.942%;">PLH</span>
<span class="pdf-t sans" style="left:47.826%;top:46.183%;font-size:1.5112cqw;width:2.942%;">PHL</span>
<span class="pdf-t sans" style="left:57.235%;top:46.183%;font-size:1.5112cqw;width:0.840%;">p</span>
<span class="pdf-t sans" style="left:60.298%;top:46.183%;font-size:1.5112cqw;width:2.923%;">PLH</span>
<span class="pdf-t sans" style="left:64.831%;top:46.183%;font-size:1.5112cqw;width:2.939%;">PHL</span>
<span class="pdf-t sans" style="left:76.241%;top:46.283%;font-size:1.5112cqw;width:0.840%;">p</span>
<span class="pdf-t sans" style="left:79.223%;top:46.283%;font-size:1.5112cqw;width:0.503%;">r</span>
<span class="pdf-t sans" style="left:81.318%;top:46.283%;font-size:1.5112cqw;width:0.420%;">f</span>
<i class="pdf-fill" style="left:13.182%;top:48.233%;width:0.242%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.698%;top:48.233%;width:0.242%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:13.423%;top:48.233%;width:7.616%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.039%;top:48.233%;width:0.121%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.160%;top:48.233%;width:6.955%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:28.116%;top:48.233%;width:0.121%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:28.237%;top:48.233%;width:8.201%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.438%;top:48.233%;width:0.121%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.559%;top:48.233%;width:9.410%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:45.968%;top:48.233%;width:0.121%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:46.089%;top:48.233%;width:9.394%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:55.482%;top:48.233%;width:0.121%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:55.603%;top:48.233%;width:18.944%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.548%;top:48.233%;width:0.121%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.669%;top:48.233%;width:13.464%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.616%;top:48.233%;width:0.242%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.132%;top:48.233%;width:0.242%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:13.182%;top:48.318%;width:0.242%;height:2.920%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.698%;top:48.318%;width:0.242%;height:2.920%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.039%;top:48.318%;width:0.121%;height:2.920%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:28.116%;top:48.318%;width:0.121%;height:2.920%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.438%;top:48.318%;width:0.121%;height:2.920%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:45.968%;top:48.318%;width:0.121%;height:2.920%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:55.482%;top:48.318%;width:0.121%;height:2.920%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.548%;top:48.318%;width:0.121%;height:2.920%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.616%;top:48.318%;width:0.242%;height:2.920%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.132%;top:48.318%;width:0.242%;height:2.920%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p7-1" style="left:21.519%;top:48.418%;width:6.322%;height:2.768%;font-size:1.8470cqw;" aria-label="Campo p7-1">
<input class="pdf-field" data-key="p7-2" style="left:28.597%;top:48.418%;width:7.566%;height:2.768%;font-size:1.8470cqw;" aria-label="Campo p7-2">
<input class="pdf-field" data-key="p7-3" style="left:36.918%;top:48.418%;width:8.775%;height:2.768%;font-size:1.8470cqw;" aria-label="Campo p7-3">
<input class="pdf-field" data-key="p7-4" style="left:46.449%;top:48.418%;width:8.758%;height:2.768%;font-size:1.8470cqw;" aria-label="Campo p7-4">
<input class="pdf-field" data-key="p7-5" style="left:55.962%;top:48.418%;width:18.311%;height:2.768%;font-size:1.8470cqw;" aria-label="Campo p7-5">
<input class="pdf-field" data-key="p7-6" style="left:75.029%;top:48.418%;width:12.889%;height:2.768%;font-size:1.8470cqw;" aria-label="Campo p7-6">
<span class="pdf-t sans" data-step="dynamic" data-variant="0" style="left:15.740%;top:49.069%;font-size:1.8537cqw;width:2.961%;">150</span>
<i class="pdf-fill" style="left:13.182%;top:51.238%;width:0.242%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.698%;top:51.238%;width:0.242%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:13.423%;top:51.238%;width:7.616%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.039%;top:51.238%;width:0.121%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.160%;top:51.238%;width:6.955%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:28.116%;top:51.238%;width:0.121%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:28.237%;top:51.238%;width:8.201%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.438%;top:51.238%;width:0.121%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.559%;top:51.238%;width:9.410%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:45.968%;top:51.238%;width:0.121%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:46.089%;top:51.238%;width:9.394%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:55.482%;top:51.238%;width:0.121%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:55.603%;top:51.238%;width:18.944%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.548%;top:51.238%;width:0.121%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.669%;top:51.238%;width:13.464%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.616%;top:51.238%;width:0.242%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.132%;top:51.238%;width:0.242%;height:0.085%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:13.182%;top:51.323%;width:0.242%;height:2.980%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.698%;top:51.323%;width:0.242%;height:2.980%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.039%;top:51.323%;width:0.121%;height:2.980%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:28.116%;top:51.323%;width:0.121%;height:2.980%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.438%;top:51.323%;width:0.121%;height:2.980%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:45.968%;top:51.323%;width:0.121%;height:2.980%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:55.482%;top:51.323%;width:0.121%;height:2.980%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.548%;top:51.323%;width:0.121%;height:2.980%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.616%;top:51.323%;width:0.242%;height:2.980%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.132%;top:51.323%;width:0.242%;height:2.980%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p7-7" style="left:21.519%;top:51.423%;width:6.322%;height:2.870%;font-size:1.8470cqw;" aria-label="Campo p7-7">
<input class="pdf-field" data-key="p7-8" style="left:28.597%;top:51.423%;width:7.566%;height:2.870%;font-size:1.8470cqw;" aria-label="Campo p7-8">
<input class="pdf-field" data-key="p7-9" style="left:36.918%;top:51.423%;width:8.775%;height:2.870%;font-size:1.8470cqw;" aria-label="Campo p7-9">
<input class="pdf-field" data-key="p7-10" style="left:46.449%;top:51.423%;width:8.758%;height:2.870%;font-size:1.8470cqw;" aria-label="Campo p7-10">
<input class="pdf-field" data-key="p7-11" style="left:55.962%;top:51.423%;width:18.311%;height:2.870%;font-size:1.8470cqw;" aria-label="Campo p7-11">
<input class="pdf-field" data-key="p7-12" style="left:75.029%;top:51.423%;width:12.889%;height:2.870%;font-size:1.8470cqw;" aria-label="Campo p7-12">
<span class="pdf-t sans" data-step="dynamic" data-variant="1" style="left:15.740%;top:52.089%;font-size:1.8537cqw;width:2.961%;">550</span>
<i class="pdf-fill" style="left:12.698%;top:54.303%;width:0.242%;height:0.513%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:13.182%;top:54.303%;width:0.242%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:13.182%;top:54.303%;width:0.242%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:13.423%;top:54.303%;width:7.616%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.039%;top:54.303%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.764%;top:54.303%;width:6.351%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:28.116%;top:54.303%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:28.842%;top:54.303%;width:7.596%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.438%;top:54.303%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:37.163%;top:54.303%;width:8.805%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:45.968%;top:54.303%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:46.694%;top:54.303%;width:8.789%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:55.482%;top:54.303%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:56.208%;top:54.303%;width:18.339%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.548%;top:54.303%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:75.274%;top:54.303%;width:12.859%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.616%;top:54.303%;width:0.242%;height:0.513%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.132%;top:54.303%;width:0.242%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.132%;top:54.303%;width:0.242%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.698%;top:54.644%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:13.423%;top:54.644%;width:7.616%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.039%;top:54.644%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.764%;top:54.644%;width:6.351%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:28.116%;top:54.644%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:28.842%;top:54.644%;width:7.596%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.438%;top:54.644%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:37.163%;top:54.644%;width:8.805%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:45.968%;top:54.644%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:46.694%;top:54.644%;width:8.789%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:55.482%;top:54.644%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:56.208%;top:54.644%;width:18.339%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.548%;top:54.644%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:75.274%;top:54.644%;width:12.859%;height:0.171%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.132%;top:54.644%;width:0.725%;height:0.171%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans j" style="left:11.912%;top:55.885%;font-size:1.5112cqw;width:74.861%;">Obs.: Cuidado! Não esqueça de verificar qual é o valor mínimo de capacitâncias para a situação de ajuste inicial</span>
<span class="pdf-t sans j" style="left:11.912%;top:57.110%;font-size:1.5112cqw;width:42.079%;">(em algumas caixas devemos somar 50pF a todas as leituras).</span>
<span class="pdf-t sans b j" style="left:11.912%;top:59.854%;font-size:1.8537cqw;width:18.692%;">Questão 2 (0,5 ponto)</span>
<span class="pdf-t sans j" style="left:30.595%;top:59.854%;font-size:1.8537cqw;width:57.249%;">: Qual foi a relação observada experimentalmente entre C e os tempos</span>
<span class="pdf-t sans j" style="left:11.912%;top:61.349%;font-size:1.8537cqw;width:24.546%;">de subida, descida e atrasos?</span>
<textarea class="pdf-area" data-key="p7-13" style="left:11.892%;top:63.760%;width:76.810%;height:24.158%;font-size:1.8470cqw;" aria-label="Espaço para resposta p7-13"></textarea>
<i class="pdf-fill" style="left:11.670%;top:89.814%;width:76.664%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t j" style="left:11.892%;top:90.054%;font-size:2.0149cqw;width:22.390%;">Circuitos Integrados CMOS</span>
<span class="pdf-t" style="left:86.077%;top:90.054%;font-size:2.0149cqw;width:0.967%;">7</span>
</section>
<section class="pdf-page" data-page="8" aria-label="Página 8">
<span class="pdf-t sans b j" data-step="nand" style="left:14.935%;top:8.442%;font-size:1.8537cqw;width:35.571%;">3.3. (1,0 pontos) Porta Lógica NAND (NE)</span>
<span class="pdf-t sans j" data-step="nand" data-variant="0" style="left:15.499%;top:12.889%;font-size:1.8537cqw;width:72.271%;">3.3.1. Utilizando o CD4007, monte uma porta lógica NAND de 2 entradas (Fig. 8) e</span>
<span class="pdf-t sans j" style="left:20.737%;top:14.384%;font-size:1.8537cqw;width:64.695%;">preencha a Tabela 3 com a tensão na saída medido com o multímetro de mão.</span>
<i class="pdf-fill" style="left:57.417%;top:15.712%;width:27.512%;height:0.100%;background:rgb(0 0 0)"></i>
<img class="pdf-img" src="assets/roteiro/exp6/p8-fig1.webp" alt="Fig. 8 – Circuito de uma Porta NAND (NE) de 2 entradas" style="left:12.400%;top:19.108%;width:76.157%;height:28.260%;" draggable="false">
<span class="pdf-t sans j" style="left:26.761%;top:50.764%;font-size:1.8537cqw;width:46.167%;">Fig. 8 – Circuito de uma Porta NAND (NE) de 2 entradas</span>
<span class="pdf-t sans j" style="left:34.141%;top:55.153%;font-size:1.8537cqw;width:31.723%;">Tabela 3 – Porta NAND de 2 entradas.</span>
<i class="pdf-fill" style="left:19.105%;top:57.365%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.105%;top:57.365%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.185%;top:57.365%;width:19.246%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.433%;top:57.365%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.513%;top:57.365%;width:19.266%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:57.779%;top:57.365%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:57.860%;top:57.365%;width:23.094%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.956%;top:57.365%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.956%;top:57.365%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.105%;top:57.422%;width:0.081%;height:3.048%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.433%;top:57.422%;width:0.081%;height:3.048%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:57.779%;top:57.422%;width:0.081%;height:3.048%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.956%;top:57.422%;width:0.081%;height:3.048%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans" style="left:28.217%;top:58.184%;font-size:2.0149cqw;width:1.269%;">A</span>
<span class="pdf-t sans" style="left:47.543%;top:58.184%;font-size:2.0149cqw;width:1.269%;">B</span>
<span class="pdf-t sans j" style="left:63.663%;top:58.184%;font-size:2.0149cqw;width:11.389%;">Saída NAND</span>
<i class="pdf-fill" style="left:19.105%;top:60.470%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.185%;top:60.470%;width:19.246%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.433%;top:60.470%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.513%;top:60.470%;width:19.266%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:57.779%;top:60.470%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:57.860%;top:60.470%;width:23.094%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.956%;top:60.470%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.105%;top:60.527%;width:0.081%;height:3.062%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.433%;top:60.527%;width:0.081%;height:3.062%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:57.779%;top:60.527%;width:0.081%;height:3.062%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.956%;top:60.527%;width:0.081%;height:3.062%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p8-1" style="left:58.239%;top:60.641%;width:22.421%;height:2.882%;font-size:1.8470cqw;" aria-label="Campo p8-1">
<span class="pdf-t sans j" data-step="nand" data-variant="0" style="left:25.976%;top:61.303%;font-size:2.0149cqw;width:5.748%;">0,00 V</span>
<span class="pdf-t sans j" style="left:45.324%;top:61.303%;font-size:2.0149cqw;width:5.706%;">0,00 V</span>
<i class="pdf-fill" style="left:19.105%;top:63.589%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.185%;top:63.589%;width:19.246%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.433%;top:63.589%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.513%;top:63.589%;width:19.266%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:57.779%;top:63.589%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:57.860%;top:63.589%;width:23.094%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.956%;top:63.589%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.105%;top:63.646%;width:0.081%;height:3.062%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.433%;top:63.646%;width:0.081%;height:3.062%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:57.779%;top:63.646%;width:0.081%;height:3.062%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.956%;top:63.646%;width:0.081%;height:3.062%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p8-2" style="left:58.239%;top:63.760%;width:22.421%;height:2.882%;font-size:1.8470cqw;" aria-label="Campo p8-2">
<span class="pdf-t sans j" data-step="nand" data-variant="1" style="left:25.996%;top:64.408%;font-size:2.0149cqw;width:5.707%;">0,00 V</span>
<span class="pdf-t sans j" style="left:45.304%;top:64.408%;font-size:2.0149cqw;width:5.746%;">5,00 V</span>
<i class="pdf-fill" style="left:19.105%;top:66.708%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.185%;top:66.708%;width:19.246%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.433%;top:66.708%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.513%;top:66.708%;width:19.266%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:57.779%;top:66.708%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:57.860%;top:66.708%;width:23.094%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.956%;top:66.708%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.105%;top:66.765%;width:0.081%;height:3.076%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.433%;top:66.765%;width:0.081%;height:3.076%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:57.779%;top:66.765%;width:0.081%;height:3.076%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.956%;top:66.765%;width:0.081%;height:3.076%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p8-3" style="left:58.239%;top:66.879%;width:22.421%;height:2.896%;font-size:1.8470cqw;" aria-label="Campo p8-3">
<span class="pdf-t sans j" data-step="nand" data-variant="2" style="left:25.996%;top:67.541%;font-size:2.0149cqw;width:5.707%;">5,00 V</span>
<span class="pdf-t sans j" style="left:45.324%;top:67.541%;font-size:2.0149cqw;width:5.706%;">0,00 V</span>
<i class="pdf-fill" style="left:19.105%;top:69.842%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.185%;top:69.842%;width:19.246%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.433%;top:69.842%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.513%;top:69.842%;width:19.266%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:57.779%;top:69.842%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:57.860%;top:69.842%;width:23.094%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.956%;top:69.842%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.105%;top:69.899%;width:0.081%;height:3.062%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.433%;top:69.899%;width:0.081%;height:3.062%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:57.779%;top:69.899%;width:0.081%;height:3.062%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.956%;top:69.899%;width:0.081%;height:3.062%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p8-4" style="left:58.239%;top:70.013%;width:22.421%;height:2.882%;font-size:1.8470cqw;" aria-label="Campo p8-4">
<span class="pdf-t sans j" data-step="nand" data-variant="3" style="left:25.996%;top:70.661%;font-size:2.0149cqw;width:5.707%;">5,00 V</span>
<span class="pdf-t sans j" style="left:45.324%;top:70.661%;font-size:2.0149cqw;width:5.706%;">5,00 V</span>
<i class="pdf-fill" style="left:19.105%;top:72.961%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.105%;top:72.961%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:19.185%;top:72.961%;width:19.246%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.433%;top:72.961%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.513%;top:72.961%;width:19.266%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:57.779%;top:72.961%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:57.860%;top:72.961%;width:23.094%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.956%;top:72.961%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:80.956%;top:72.961%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<textarea class="pdf-area" data-key="p8-5" style="left:11.892%;top:73.967%;width:76.810%;height:13.950%;font-size:1.8470cqw;" aria-label="Espaço para resposta p8-5"></textarea>
<i class="pdf-fill" style="left:11.670%;top:89.814%;width:76.664%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t j" style="left:11.892%;top:90.054%;font-size:2.0149cqw;width:22.390%;">Circuitos Integrados CMOS</span>
<span class="pdf-t" style="left:86.077%;top:90.054%;font-size:2.0149cqw;width:0.967%;">8</span>
</section>
<section class="pdf-page" data-page="9" aria-label="Página 9">
<span class="pdf-t sans b j" data-step="mux" style="left:14.935%;top:8.442%;font-size:1.8537cqw;width:71.439%;">3.4.  (2,0 pontos) Multiplex CMOS (2x1) utilizando porta de transmissão CMOS</span>
<span class="pdf-t sans b j" style="left:18.561%;top:9.955%;font-size:1.8537cqw;width:15.500%;">(chave analógica)</span>
<span class="pdf-t sans j" data-step="mux" data-variant="0" style="left:15.499%;top:13.672%;font-size:1.8537cqw;width:56.410%;">3.4.1. Monte o circuito da Fig. 9 abaixo e analise seu funcionamento.</span>
<img class="pdf-img" src="assets/roteiro/exp6/p9-fig1.webp" alt="Fig. 9 – Circuito de um Multiplex de 2 entradas" style="left:17.043%;top:16.552%;width:65.814%;height:28.901%;" draggable="false">
<span class="pdf-t sans j" style="left:31.098%;top:47.260%;font-size:1.8537cqw;width:37.828%;">Fig. 9 – Circuito de um Multiplex de 2 entradas</span>
<span class="pdf-t sans j" style="left:15.479%;top:50.180%;font-size:1.8537cqw;width:71.222%;">Assegure-se de que ambos os pinos dos substratos (pinos 7 e 14) estejam conectados</span>
<span class="pdf-t sans j" style="left:15.479%;top:51.676%;font-size:1.8537cqw;width:57.458%;">de maneira apropriada, ou seja, o pino 7 no GND e o pino 14 em +5V.</span>
<span class="pdf-t sans j" data-step="mux" data-variant="0" style="left:15.499%;top:54.612%;font-size:1.8537cqw;width:22.068%;">3.4.2 Preencha a Tabela 4.</span>
<span class="pdf-t sans j" style="left:43.651%;top:56.834%;font-size:1.8537cqw;width:16.324%;">Tabela 4 – Multiplex</span>
<i class="pdf-fill" style="left:21.643%;top:59.003%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.643%;top:59.003%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.724%;top:59.003%;width:14.350%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.075%;top:59.003%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.156%;top:59.003%;width:11.952%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.108%;top:59.003%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.188%;top:59.003%;width:11.928%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:60.117%;top:59.003%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:60.197%;top:59.003%;width:18.238%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:78.437%;top:59.003%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:78.437%;top:59.003%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.643%;top:59.060%;width:0.081%;height:4.686%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.075%;top:59.060%;width:0.081%;height:4.686%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.108%;top:59.060%;width:0.081%;height:4.686%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:60.117%;top:59.060%;width:0.081%;height:4.686%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:78.437%;top:59.060%;width:0.081%;height:4.686%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans" style="left:25.109%;top:59.822%;font-size:2.0149cqw;width:7.475%;">Controle</span>
<span class="pdf-t sans j" style="left:37.828%;top:59.822%;font-size:2.0149cqw;width:8.737%;">Entrada 1</span>
<span class="pdf-t sans j" style="left:49.800%;top:59.822%;font-size:2.0149cqw;width:8.737%;">Entrada 2</span>
<span class="pdf-t sans" style="left:66.751%;top:60.648%;font-size:2.0149cqw;width:5.178%;">Saída</span>
<span class="pdf-t sans j" style="left:23.840%;top:61.460%;font-size:2.0149cqw;width:10.059%;">Tensão CC</span>
<span class="pdf-t sans j" style="left:37.103%;top:61.460%;font-size:2.0149cqw;width:10.078%;">Tensão CC</span>
<span class="pdf-t sans j" style="left:49.095%;top:61.460%;font-size:2.0149cqw;width:10.075%;">Tensão CC</span>
<i class="pdf-fill" style="left:21.643%;top:63.746%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.724%;top:63.746%;width:14.350%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.075%;top:63.746%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.156%;top:63.746%;width:11.952%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.108%;top:63.746%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.188%;top:63.746%;width:11.928%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:60.117%;top:63.746%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:60.197%;top:63.746%;width:18.238%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:78.437%;top:63.746%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.643%;top:63.803%;width:0.081%;height:3.176%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.075%;top:63.803%;width:0.081%;height:3.176%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.108%;top:63.803%;width:0.081%;height:3.176%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:60.117%;top:63.803%;width:0.081%;height:3.176%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:78.437%;top:63.803%;width:0.081%;height:3.176%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p9-1" style="left:60.577%;top:63.917%;width:17.565%;height:2.996%;font-size:1.8470cqw;" aria-label="Campo p9-1">
<span class="pdf-t" style="left:40.307%;top:64.522%;font-size:2.0149cqw;width:1.989%;">→</span>
<span class="pdf-t sans j" style="left:52.722%;top:64.622%;font-size:2.0149cqw;width:2.942%;">0 V</span>
<span class="pdf-t sans" data-step="mux" data-variant="0" style="left:38.614%;top:64.664%;font-size:2.0149cqw;width:1.128%;">0</span>
<span class="pdf-t sans j" style="left:42.845%;top:64.664%;font-size:2.0149cqw;width:2.942%;">5 V</span>
<span class="pdf-t sans j" style="left:26.016%;top:65.889%;font-size:2.0149cqw;width:5.707%;">0,00 V</span>
<i class="pdf-fill" style="left:21.643%;top:66.979%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.075%;top:66.979%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.156%;top:66.979%;width:11.952%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.108%;top:66.979%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.188%;top:66.979%;width:11.928%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:60.117%;top:66.979%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:60.197%;top:66.979%;width:18.238%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:78.437%;top:66.979%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.643%;top:67.036%;width:0.081%;height:3.162%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.075%;top:67.036%;width:0.081%;height:3.162%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.108%;top:67.036%;width:0.081%;height:3.162%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:60.117%;top:67.036%;width:0.081%;height:3.162%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:78.437%;top:67.036%;width:0.081%;height:3.162%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p9-2" style="left:60.577%;top:67.150%;width:17.565%;height:2.982%;font-size:1.8470cqw;" aria-label="Campo p9-2">
<span class="pdf-t" style="left:52.299%;top:67.755%;font-size:2.0149cqw;width:1.989%;">→</span>
<span class="pdf-t sans j" data-step="mux" data-variant="1" style="left:40.730%;top:67.855%;font-size:2.0149cqw;width:2.942%;">0 V</span>
<span class="pdf-t sans" style="left:50.606%;top:67.898%;font-size:2.0149cqw;width:1.128%;">0</span>
<span class="pdf-t sans j" style="left:54.837%;top:67.898%;font-size:2.0149cqw;width:2.942%;">5 V</span>
<i class="pdf-fill" style="left:21.643%;top:70.198%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.724%;top:70.198%;width:14.350%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.075%;top:70.198%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.156%;top:70.198%;width:11.952%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.108%;top:70.198%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.188%;top:70.198%;width:11.928%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:60.117%;top:70.198%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:60.197%;top:70.198%;width:18.238%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:78.437%;top:70.198%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.643%;top:70.255%;width:0.081%;height:3.162%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.075%;top:70.255%;width:0.081%;height:3.162%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.108%;top:70.255%;width:0.081%;height:3.162%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:60.117%;top:70.255%;width:0.081%;height:3.162%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:78.437%;top:70.255%;width:0.081%;height:3.162%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p9-3" style="left:60.577%;top:70.369%;width:17.565%;height:2.982%;font-size:1.8470cqw;" aria-label="Campo p9-3">
<span class="pdf-t" style="left:52.299%;top:70.988%;font-size:2.0149cqw;width:1.989%;">→</span>
<span class="pdf-t sans j" data-step="mux" data-variant="2" style="left:40.730%;top:71.074%;font-size:2.0149cqw;width:2.942%;">0 V</span>
<span class="pdf-t sans" style="left:50.606%;top:71.131%;font-size:2.0149cqw;width:1.128%;">0</span>
<span class="pdf-t sans j" style="left:54.837%;top:71.131%;font-size:2.0149cqw;width:2.942%;">5 V</span>
<span class="pdf-t sans j" style="left:26.016%;top:72.341%;font-size:2.0149cqw;width:5.707%;">5,00 V</span>
<i class="pdf-fill" style="left:21.643%;top:73.417%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.075%;top:73.417%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.156%;top:73.417%;width:11.952%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.108%;top:73.417%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.188%;top:73.417%;width:11.928%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:60.117%;top:73.417%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:60.197%;top:73.417%;width:18.238%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:78.437%;top:73.417%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.643%;top:73.474%;width:0.081%;height:3.179%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.075%;top:73.474%;width:0.081%;height:3.179%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.108%;top:73.474%;width:0.081%;height:3.179%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:60.117%;top:73.474%;width:0.081%;height:3.179%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:78.437%;top:73.474%;width:0.081%;height:3.179%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p9-4" style="left:60.577%;top:73.588%;width:17.565%;height:2.999%;font-size:1.8470cqw;" aria-label="Campo p9-4">
<span class="pdf-t" style="left:40.307%;top:74.211%;font-size:2.0149cqw;width:1.989%;">→</span>
<span class="pdf-t sans j" style="left:52.722%;top:74.310%;font-size:2.0149cqw;width:2.942%;">0 V</span>
<span class="pdf-t sans" data-step="mux" data-variant="3" style="left:38.614%;top:74.353%;font-size:2.0149cqw;width:1.128%;">0</span>
<span class="pdf-t sans j" style="left:42.845%;top:74.353%;font-size:2.0149cqw;width:2.942%;">5 V</span>
<i class="pdf-fill" style="left:21.643%;top:76.653%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.643%;top:76.653%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:21.724%;top:76.653%;width:14.350%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.075%;top:76.653%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:36.156%;top:76.653%;width:11.952%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.108%;top:76.653%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.188%;top:76.653%;width:11.928%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:60.117%;top:76.653%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:60.197%;top:76.653%;width:18.238%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:78.437%;top:76.653%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:78.437%;top:76.653%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans j" style="left:14.914%;top:78.202%;font-size:1.8537cqw;width:47.459%;">- Explique resumidamente o funcionamento desse circuito:</span>
<textarea class="pdf-area" data-key="p9-5" style="left:11.892%;top:80.613%;width:76.810%;height:7.305%;font-size:1.8470cqw;" aria-label="Espaço para resposta p9-5"></textarea>
<i class="pdf-fill" style="left:11.670%;top:89.814%;width:76.664%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t j" style="left:11.892%;top:90.054%;font-size:2.0149cqw;width:22.390%;">Circuitos Integrados CMOS</span>
<span class="pdf-t" style="left:86.077%;top:90.054%;font-size:2.0149cqw;width:0.967%;">9</span>
</section>
<section class="pdf-page" data-page="10" aria-label="Página 10">
<span class="pdf-t sans b j" data-step="nor" style="left:14.914%;top:8.442%;font-size:1.8537cqw;width:41.313%;">3.5. (1,0 ponto) Porta NOR (NOU) de 2 entradas.</span>
<span class="pdf-t sans j" style="left:14.290%;top:10.667%;font-size:1.8537cqw;width:73.881%;">Desenhe o circuito esquemático completo de uma porta NOR (NOU) de 2 entradas usando</span>
<span class="pdf-t sans j" style="left:14.290%;top:12.148%;font-size:1.8537cqw;width:14.513%;">os transistores M</span>
<span class="pdf-t sans j" style="left:29.466%;top:12.148%;font-size:1.8537cqw;width:2.790%;">, M</span>
<span class="pdf-t sans j" style="left:32.912%;top:12.148%;font-size:1.8537cqw;width:2.771%;">, M</span>
<span class="pdf-t sans j" style="left:37.284%;top:12.148%;font-size:1.8537cqw;width:3.316%;">e M</span>
<span class="pdf-t sans j" style="left:42.201%;top:12.148%;font-size:1.8537cqw;width:45.939%;">do CD 4007, indicando o nome de cada transistor e a</span>
<span class="pdf-t sans" style="left:28.822%;top:12.700%;font-size:1.1686cqw;width:0.650%;">1</span>
<span class="pdf-t sans" style="left:32.267%;top:12.700%;font-size:1.1686cqw;width:0.650%;">2</span>
<span class="pdf-t sans" style="left:35.692%;top:12.700%;font-size:1.1686cqw;width:0.645%;">5</span>
<span class="pdf-t sans" style="left:40.609%;top:12.700%;font-size:1.1686cqw;width:0.645%;">6</span>
<span class="pdf-t sans j" style="left:14.290%;top:13.643%;font-size:1.8537cqw;width:24.747%;">numeração de seus terminais.</span>
<textarea class="pdf-area" data-key="p10-1" style="left:11.892%;top:16.054%;width:76.810%;height:26.682%;font-size:1.8470cqw;" aria-label="Espaço para resposta p10-1"></textarea>
<span class="pdf-t sans b j" style="left:11.912%;top:43.685%;font-size:1.8537cqw;width:24.203%;">4. (1,0 pontos) Conclusões</span>
<span class="pdf-t" style="left:11.912%;top:45.875%;font-size:2.0149cqw;width:0.927%;">•</span>
<span class="pdf-t sans j" style="left:13.399%;top:46.018%;font-size:2.0149cqw;width:51.376%;">Fale sobre as relações obtidas experimentalmente de MR</span>
<span class="pdf-t sans j" style="left:65.738%;top:46.018%;font-size:2.0149cqw;width:4.240%;">, MR</span>
<span class="pdf-t sans j" style="left:71.244%;top:46.018%;font-size:2.0149cqw;width:2.996%;">e V</span>
<span class="pdf-t sans" style="left:75.254%;top:46.018%;font-size:2.0149cqw;width:0.560%;">.</span>
<span class="pdf-t sans" style="left:64.771%;top:46.500%;font-size:1.3500cqw;width:0.975%;">H</span>
<span class="pdf-t sans" style="left:69.974%;top:46.500%;font-size:1.3500cqw;width:0.746%;">L</span>
<span class="pdf-t sans" style="left:74.206%;top:46.500%;font-size:1.3500cqw;width:1.093%;">th</span>
<span class="pdf-t" style="left:11.912%;top:47.969%;font-size:2.0149cqw;width:0.927%;">•</span>
<span class="pdf-t sans j" style="left:13.399%;top:48.112%;font-size:2.0149cqw;width:62.415%;">Comente as relações entre a carga C e os tempos de atraso medidos.</span>
<span class="pdf-t" style="left:11.912%;top:50.063%;font-size:2.0149cqw;width:0.927%;">•</span>
<span class="pdf-t sans j" style="left:13.399%;top:50.205%;font-size:2.0149cqw;width:58.194%;">Fale sobre a potência dissipada em nível 0, nível 1 e na transição</span>
<textarea class="pdf-area" data-key="p10-2" style="left:11.892%;top:52.752%;width:76.810%;height:29.572%;font-size:1.8470cqw;" aria-label="Espaço para resposta p10-2"></textarea>
<span class="pdf-t sans b j" style="left:11.912%;top:83.273%;font-size:1.8537cqw;width:9.550%;">5. Anexos</span>
<span class="pdf-t sans b j" style="left:11.912%;top:85.509%;font-size:1.8537cqw;width:7.152%;">Anexo 1</span>
<span class="pdf-t sans j" style="left:19.548%;top:85.509%;font-size:1.8537cqw;width:26.803%;">– Curva de transferência estática</span>
<span class="pdf-t sans b j" style="left:11.912%;top:87.360%;font-size:1.8537cqw;width:7.152%;">Anexo 2</span>
<span class="pdf-t sans j" style="left:19.528%;top:87.360%;font-size:1.8537cqw;width:56.451%;">– Curva de corrente de alimentação em função da tensão de entrada.</span>
<i class="pdf-fill" style="left:11.670%;top:89.814%;width:76.664%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t j" style="left:11.892%;top:90.054%;font-size:2.0149cqw;width:22.390%;">Circuitos Integrados CMOS</span>
<span class="pdf-t" style="left:86.077%;top:90.054%;font-size:2.0149cqw;width:1.934%;">10</span>
</section>
</div>
