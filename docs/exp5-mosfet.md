---
title: Exp. 5 · Amplificador MOSFET
template: lab.html
lab_data: javascripts/exp5-wiring.js
hide:
  - navigation
  - toc
---

<!-- 由 tools/pdf2page.py 从 exp5.pdf 生成，改内容请改 PDF 后重新生成 -->

<div class="pdf-doc" style="--pdf-ratio:595.6/842.5">
<section class="pdf-page" data-page="1" aria-label="Página 1">
<i class="pdf-fill" style="left:11.670%;top:8.427%;width:76.667%;height:8.700%;background:rgb(217 217 217)"></i>
<span class="pdf-t black" style="left:40.226%;top:8.507%;font-size:4.3724cqw;width:19.788%;">PSI3032</span>
<span class="pdf-t black j" style="left:18.057%;top:12.780%;font-size:4.3724cqw;width:64.147%;">Laboratório de Eletrônica I</span>
<img class="pdf-img" src="assets/roteiro/exp5/p1-fig1.webp" alt="" style="left:11.905%;top:26.687%;width:77.473%;height:13.086%;" draggable="false">
<i class="pdf-fill" style="left:11.670%;top:45.760%;width:76.667%;height:4.920%;background:rgb(217 217 217)"></i>
<span class="pdf-t sans b j" style="left:13.464%;top:45.829%;font-size:3.0224cqw;width:72.742%;">Exp. 5: Amplificador para Pequenos Sinais usando</span>
<span class="pdf-t sans b" style="left:43.692%;top:48.293%;font-size:3.0224cqw;width:12.496%;">MOSFET</span>
<span class="pdf-t sans b j" style="left:31.501%;top:54.452%;font-size:2.0149cqw;width:19.125%;">Membros do Grupo:</span>
<span class="pdf-t sans b j" style="left:74.830%;top:54.452%;font-size:2.0149cqw;width:8.604%;">Nro. USP</span>
<i class="pdf-fill" style="left:11.952%;top:56.824%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.952%;top:56.824%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.033%;top:56.824%;width:58.223%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:70.257%;top:56.824%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:70.337%;top:56.824%;width:17.815%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.152%;top:56.824%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.152%;top:56.824%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.952%;top:56.881%;width:0.081%;height:3.020%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:70.257%;top:56.881%;width:0.081%;height:3.020%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.152%;top:56.881%;width:0.081%;height:3.020%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p1-1" style="left:12.413%;top:56.994%;width:57.549%;height:2.839%;font-size:1.8470cqw;" aria-label="Campo p1-1">
<input class="pdf-field" data-key="p1-2" style="left:70.717%;top:56.994%;width:17.140%;height:2.839%;font-size:1.8470cqw;" aria-label="Campo p1-2">
<i class="pdf-fill" style="left:11.952%;top:59.900%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.033%;top:59.900%;width:58.223%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:70.257%;top:59.900%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:70.337%;top:59.900%;width:17.815%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.152%;top:59.900%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.952%;top:59.957%;width:0.081%;height:2.991%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:70.257%;top:59.957%;width:0.081%;height:2.991%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.152%;top:59.957%;width:0.081%;height:2.991%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p1-3" style="left:12.413%;top:60.071%;width:57.549%;height:2.811%;font-size:1.8470cqw;" aria-label="Campo p1-3">
<input class="pdf-field" data-key="p1-4" style="left:70.717%;top:60.071%;width:17.140%;height:2.811%;font-size:1.8470cqw;" aria-label="Campo p1-4">
<i class="pdf-fill" style="left:11.952%;top:62.948%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.033%;top:62.948%;width:58.223%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:70.257%;top:62.948%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:70.337%;top:62.948%;width:17.815%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.152%;top:62.948%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.952%;top:63.005%;width:0.081%;height:3.020%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:70.257%;top:63.005%;width:0.081%;height:3.020%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.152%;top:63.005%;width:0.081%;height:3.020%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p1-5" style="left:12.413%;top:63.119%;width:57.549%;height:2.839%;font-size:1.8470cqw;" aria-label="Campo p1-5">
<input class="pdf-field" data-key="p1-6" style="left:70.717%;top:63.119%;width:17.140%;height:2.839%;font-size:1.8470cqw;" aria-label="Campo p1-6">
<i class="pdf-fill" style="left:11.952%;top:66.025%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.952%;top:66.025%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.033%;top:66.025%;width:58.223%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:70.257%;top:66.025%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:70.337%;top:66.025%;width:17.815%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.152%;top:66.025%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.152%;top:66.025%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:67.734%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:67.734%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:67.734%;width:18.923%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:30.998%;top:67.734%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:31.078%;top:67.734%;width:57.034%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:67.734%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:67.734%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:67.791%;width:0.081%;height:2.350%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:30.998%;top:67.791%;width:0.081%;height:2.350%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:67.791%;width:0.081%;height:2.350%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p1-7" style="left:31.458%;top:67.905%;width:56.359%;height:2.170%;font-size:1.8470cqw;" aria-label="Campo p1-7">
<span class="pdf-t sans b j" style="left:12.980%;top:68.197%;font-size:2.0149cqw;width:15.217%;">No. De Bancada</span>
<i class="pdf-fill" style="left:11.993%;top:70.141%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:70.141%;width:18.923%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:30.998%;top:70.141%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:31.078%;top:70.141%;width:57.034%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:70.141%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:70.198%;width:0.081%;height:2.350%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:30.998%;top:70.198%;width:0.081%;height:2.350%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:70.198%;width:0.081%;height:2.350%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p1-8" style="left:31.458%;top:70.312%;width:56.359%;height:2.170%;font-size:1.8470cqw;" aria-label="Campo p1-8">
<span class="pdf-t sans b j" style="left:12.980%;top:70.604%;font-size:2.0149cqw;width:10.940%;">Professor 1</span>
<i class="pdf-fill" style="left:11.993%;top:72.548%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:72.548%;width:18.923%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:30.998%;top:72.548%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:31.078%;top:72.548%;width:57.034%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:72.548%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:72.605%;width:0.081%;height:2.336%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:30.998%;top:72.605%;width:0.081%;height:2.336%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:72.605%;width:0.081%;height:2.336%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p1-9" style="left:31.458%;top:72.719%;width:56.359%;height:2.155%;font-size:1.8470cqw;" aria-label="Campo p1-9">
<span class="pdf-t sans b j" style="left:12.980%;top:73.011%;font-size:2.0149cqw;width:10.940%;">Professor 2</span>
<i class="pdf-fill" style="left:11.993%;top:74.941%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:74.941%;width:18.923%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:30.998%;top:74.941%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:31.078%;top:74.941%;width:57.034%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:74.941%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:74.998%;width:0.081%;height:2.353%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:30.998%;top:74.998%;width:0.081%;height:2.353%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:74.998%;width:0.081%;height:2.353%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p1-10" style="left:31.458%;top:75.112%;width:56.359%;height:2.173%;font-size:1.8470cqw;" aria-label="Campo p1-10">
<span class="pdf-t sans b j" style="left:12.980%;top:75.421%;font-size:2.0149cqw;width:13.983%;">Dia da semana</span>
<i class="pdf-fill" style="left:11.993%;top:77.351%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:77.351%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:77.351%;width:18.923%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:30.998%;top:77.351%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:31.078%;top:77.351%;width:57.034%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:77.351%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:77.351%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p1-11" style="left:22.086%;top:79.008%;width:42.649%;height:2.350%;font-size:2.3440cqw;" aria-label="Campo p1-11">
<span class="pdf-t sans b" style="left:11.912%;top:79.126%;font-size:2.6798cqw;width:8.422%;">NOTA:</span>
<span class="pdf-t sans b j" style="left:32.529%;top:88.820%;font-size:3.0224cqw;width:35.007%;">3º Quadrimestre de 2026</span>
</section>
<section class="pdf-page" data-page="2" aria-label="Página 2">
<span class="pdf-t sans b j" style="left:16.546%;top:8.486%;font-size:2.6798cqw;width:66.283%;">Amplificador para pequenos sinais usando MOSFET</span>
<i class="pdf-fill" style="left:16.546%;top:10.400%;width:66.282%;height:0.199%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans b" style="left:11.912%;top:12.775%;font-size:1.8537cqw;width:1.531%;">1.</span>
<span class="pdf-t sans b j" style="left:15.499%;top:12.775%;font-size:1.8537cqw;width:21.503%;">Objetivos da experiência</span>
<span class="pdf-t sans j" style="left:15.499%;top:16.421%;font-size:1.8537cqw;width:72.307%;">Projetar um amplificador para pequenos sinais usando a configuração Fonte Comum</span>
<span class="pdf-t sans j" style="left:15.499%;top:17.916%;font-size:1.8537cqw;width:70.860%;">(FC). O amplificador será de um único estágio e usará um transistor MOSFET canal n.</span>
<span class="pdf-t sans j" style="left:15.499%;top:20.124%;font-size:1.8537cqw;width:35.067%;">O aluno desenvolverá as seguintes etapas:</span>
<span class="pdf-t sans" style="left:17.956%;top:22.346%;font-size:1.8537cqw;width:0.625%;">-</span>
<span class="pdf-t sans j" style="left:20.958%;top:22.346%;font-size:1.8537cqw;width:66.513%;">Usará parâmetros medidos diretamente do transistor e informações do datasheet</span>
<span class="pdf-t sans j" style="left:20.958%;top:23.841%;font-size:1.8537cqw;width:56.794%;">e do modelo do transistor para projetar analiticamente o amplificador.</span>
<span class="pdf-t sans" style="left:17.956%;top:26.063%;font-size:1.8537cqw;width:0.625%;">-</span>
<span class="pdf-t sans j" style="left:20.958%;top:26.063%;font-size:1.8537cqw;width:57.479%;">Realizará a simulação do amplificador usando o programa Multisim 14.</span>
<span class="pdf-t sans" style="left:17.956%;top:28.271%;font-size:1.8537cqw;width:0.625%;">-</span>
<span class="pdf-t sans j" style="left:20.958%;top:28.271%;font-size:1.8537cqw;width:31.642%;">Montará o amplificador e caracterizará.</span>
<span class="pdf-t sans" style="left:17.956%;top:30.479%;font-size:1.8537cqw;width:0.625%;">-</span>
<span class="pdf-t sans j" style="left:20.958%;top:30.479%;font-size:1.8537cqw;width:51.918%;">Comparará os resultados analíticos, simulados e experimentais.</span>
<span class="pdf-t sans b j" style="left:11.912%;top:34.128%;font-size:1.8537cqw;width:27.850%;">2. Transistor que será utilizado</span>
<span class="pdf-t sans j" style="left:15.499%;top:37.760%;font-size:1.8537cqw;width:72.606%;">Para esta experiência usaremos o circuito integrado CD4007UBE. Este CI possui um</span>
<span class="pdf-t sans j" style="left:15.499%;top:39.256%;font-size:1.8537cqw;width:72.586%;">arranjo de 3 transistores MOS tipo n e 3 transistores MOS tipo p que estão interligados</span>
<span class="pdf-t sans j" style="left:15.499%;top:40.766%;font-size:1.8537cqw;width:23.720%;">da forma mostrada na Fig. 1.</span>
<img class="pdf-img" src="assets/roteiro/exp5/p2-fig1.webp" alt="Figura 1 – Diagrama esquemático básico do circuito integrado CD4007UBE. Atribuição dos" style="left:12.048%;top:43.308%;width:32.978%;height:22.538%;" draggable="false">
<span class="pdf-t calibri b j" style="left:68.987%;top:43.401%;font-size:1.2694cqw;width:9.243%;">MOSFET CANAL N</span>
<span class="pdf-t calibri b j" style="left:52.460%;top:43.458%;font-size:1.2694cqw;width:9.082%;">MOSFET CANAL P</span>
<img class="pdf-img" src="assets/roteiro/exp5/p2-fig2.webp" alt="que será" style="left:71.803%;top:44.992%;width:8.637%;height:3.491%;" draggable="false">
<img class="pdf-img" src="assets/roteiro/exp5/p2-fig3.webp" alt="que será" style="left:55.360%;top:45.049%;width:8.130%;height:3.459%;" draggable="false">
<img class="pdf-img" src="assets/roteiro/exp5/p2-fig4.webp" alt="12" style="left:64.428%;top:47.078%;width:6.995%;height:2.957%;" draggable="false">
<img class="pdf-img" src="assets/roteiro/exp5/p2-fig5.webp" alt="12" style="left:48.027%;top:47.117%;width:6.958%;height:2.960%;" draggable="false">
<img class="pdf-img" src="assets/roteiro/exp5/p2-fig6.webp" alt="2" style="left:71.803%;top:48.899%;width:1.839%;height:2.108%;" draggable="false">
<img class="pdf-img" src="assets/roteiro/exp5/p2-fig7.webp" alt="2" style="left:55.360%;top:48.919%;width:8.230%;height:2.568%;" draggable="false">
<span class="pdf-t calibri j" style="left:74.367%;top:50.718%;font-size:0.9269cqw;width:5.916%;">S (source, fonte)</span>
<img class="pdf-img" src="assets/roteiro/exp5/p2-fig8.webp" alt="5" style="left:61.346%;top:52.803%;width:12.220%;height:11.430%;" draggable="false">
<img class="pdf-img" src="assets/roteiro/exp5/p2-fig9.webp" alt="5" style="left:48.517%;top:52.860%;width:11.523%;height:11.434%;" draggable="false">
<img class="pdf-img" src="assets/roteiro/exp5/p2-fig10.webp" alt="5" style="left:75.072%;top:52.889%;width:12.440%;height:11.360%;" draggable="false">
<span class="pdf-t calibri" style="left:47.402%;top:59.213%;font-size:1.2694cqw;width:0.498%;">6</span>
<span class="pdf-t calibri" style="left:72.674%;top:64.924%;font-size:1.2694cqw;width:0.498%;">5</span>
<span class="pdf-t calibri" style="left:69.451%;top:64.981%;font-size:1.2694cqw;width:0.498%;">4</span>
<span class="pdf-t calibri" style="left:58.847%;top:64.995%;font-size:1.2694cqw;width:0.498%;">8</span>
<span class="pdf-t calibri" style="left:55.623%;top:65.052%;font-size:1.2694cqw;width:0.498%;">7</span>
<span class="pdf-t calibri" style="left:83.555%;top:65.095%;font-size:1.2694cqw;width:0.498%;">9</span>
<span class="pdf-t sans j" style="left:12.658%;top:67.787%;font-size:1.8537cqw;width:74.363%;">Figura 1 – Diagrama esquemático básico do circuito integrado CD4007UBE. Atribuição dos</span>
<span class="pdf-t sans" style="left:47.523%;top:69.297%;font-size:1.8537cqw;width:4.836%;">pinos.</span>
<span class="pdf-t sans j" style="left:15.499%;top:73.142%;font-size:1.8537cqw;width:72.689%;">Neste CI o substrato (corpo) dos transistores NMOS estão interligados (pino 7). O mesmo</span>
<span class="pdf-t sans j" style="left:15.499%;top:74.641%;font-size:1.8537cqw;width:72.664%;">acontece com o substrato dos transistores PMOS (pino 14). Em um circuito NMOS, com</span>
<span class="pdf-t sans j" style="left:15.499%;top:76.137%;font-size:1.8537cqw;width:72.683%;">a finalidade de manter a polarização reversa na junção corpo-canal, o corpo é</span>
<span class="pdf-t sans j" style="left:15.499%;top:77.647%;font-size:1.8537cqw;width:72.632%;">normalmente conectado no ponto mais negativo da fonte de alimentação (ou no ponto</span>
<span class="pdf-t sans j" style="left:15.499%;top:79.156%;font-size:1.8537cqw;width:72.694%;">mais positivo em um circuito PMOS). Porém isso produz uma polarização reversa entre a</span>
<span class="pdf-t sans j" style="left:15.499%;top:80.780%;font-size:1.8537cqw;width:14.739%;">fonte e o corpo (V</span>
<span class="pdf-t sans j" style="left:32.408%;top:80.780%;font-size:1.8537cqw;width:55.784%;">em dispositivos canal n) que termina por afetar o valor da tensão de</span>
<span class="pdf-t sans" style="left:30.252%;top:81.332%;font-size:1.1686cqw;width:1.572%;">SB</span>
<span class="pdf-t sans j" style="left:15.499%;top:82.390%;font-size:1.8537cqw;width:72.685%;">limiar (efeito de corpo). Como para esta experiência só usaremos um transistor NMOS, o</span>
<span class="pdf-t sans j" style="left:15.499%;top:83.885%;font-size:1.8537cqw;width:70.377%;">pino 7 estará ligado na fonte (S, pino 5) do NMOS para evitar assim o efeito de corpo.</span>
<i class="pdf-fill" style="left:11.670%;top:89.814%;width:76.664%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t" style="left:86.077%;top:90.054%;font-size:2.0149cqw;width:0.967%;">2</span>
<span class="pdf-t sans j" style="left:11.892%;top:90.137%;font-size:1.8537cqw;width:27.951%;">Amplificador para pequenos sinais</span>
</section>
<section class="pdf-page" data-page="3" aria-label="Página 3">
<span class="pdf-t sans b j" data-step="vt" style="left:11.912%;top:8.442%;font-size:1.8537cqw;width:46.177%;">3. Determinação experimental da tensão de limiar (V</span>
<span class="pdf-t sans b j" style="left:58.464%;top:8.442%;font-size:1.8537cqw;width:29.679%;">) e do parâmetro de condutividade</span>
<span class="pdf-t sans b" style="left:58.081%;top:8.995%;font-size:1.1686cqw;width:0.389%;">t</span>
<span class="pdf-t sans b j" style="left:14.935%;top:9.955%;font-size:1.8537cqw;width:14.481%;">do transistor (k</span>
<span class="pdf-t sans b j" style="left:30.131%;top:9.955%;font-size:1.8537cqw;width:57.977%;">). [Método aproximado simples de extração de parâmetros do</span>
<span class="pdf-t sans b" style="left:29.426%;top:10.507%;font-size:1.1686cqw;width:0.714%;">n</span>
<span class="pdf-t sans b j" style="left:14.935%;top:11.336%;font-size:1.8537cqw;width:17.353%;">transistor MOSFET]</span>
<span class="pdf-t sans b j" data-step="vt" style="left:15.479%;top:15.082%;font-size:1.8537cqw;width:17.803%;">Tensão de limiar – V</span>
<span class="pdf-t sans b" style="left:33.234%;top:15.634%;font-size:1.1686cqw;width:0.322%;">t</span>
<span class="pdf-t sans j" style="left:15.499%;top:17.290%;font-size:1.8537cqw;width:71.300%;">Usaremos um transistor MOS tipo n para o amplificador para pequenos sinais que</span>
<span class="pdf-t sans j" style="left:15.499%;top:18.785%;font-size:1.8537cqw;width:38.714%;">projetaremos nesta experiência (vide Figura 1).</span>
<span class="pdf-t sans j" style="left:15.499%;top:21.007%;font-size:1.8537cqw;width:72.225%;">Monte o circuito tal como indicado na Fig. 2. Use a fonte de alimentação de bancada para</span>
<span class="pdf-t sans j" style="left:15.499%;top:22.503%;font-size:1.8537cqw;width:10.215%;">gerar +10 V.</span>
<img class="pdf-img" src="assets/roteiro/exp5/p3-fig1.webp" alt="Figura 2 – Montagem do transistor MOS para a medida do V" style="left:15.498%;top:26.892%;width:71.323%;height:28.599%;" draggable="false">
<span class="pdf-t sans j" style="left:17.130%;top:56.336%;font-size:1.8537cqw;width:49.341%;">Figura 2 – Montagem do transistor MOS para a medida do V</span>
<span class="pdf-t sans j" style="left:66.791%;top:56.336%;font-size:1.8537cqw;width:19.241%;">. (a) Conexões a serem</span>
<span class="pdf-t sans" style="left:66.469%;top:56.888%;font-size:1.1686cqw;width:0.325%;">t</span>
<span class="pdf-t sans j" style="left:27.467%;top:57.845%;font-size:1.8537cqw;width:48.593%;">feitas na placa e, (b) Diagrama esquemático da montagem.</span>
<span class="pdf-t sans j" style="left:15.499%;top:60.836%;font-size:1.8537cqw;width:72.616%;">Verifique que a placa já interliga os pinos dos corpos (pinos 7 e 14) nas alimentações</span>
<span class="pdf-t sans j" style="left:15.499%;top:62.318%;font-size:1.8537cqw;width:70.968%;">correspondentes, ou seja, o pino 7 está ligado na fonte (S) e o pino 14 está ligado em V</span>
<span class="pdf-t sans" style="left:86.460%;top:62.870%;font-size:1.1686cqw;width:1.713%;">DD</span>
<span class="pdf-t sans" style="left:15.499%;top:63.813%;font-size:1.8537cqw;width:1.861%;">(V</span>
<span class="pdf-t sans j" style="left:19.709%;top:63.813%;font-size:1.8537cqw;width:20.235%;">= +10 V para este caso).</span>
<span class="pdf-t sans" style="left:17.352%;top:64.365%;font-size:1.1686cqw;width:1.693%;">DD</span>
<span class="pdf-t sans j" style="left:15.499%;top:66.035%;font-size:1.8537cqw;width:26.685%;">- [0,5 pts] Determine a tensão V</span>
<span class="pdf-t sans j" style="left:42.503%;top:66.035%;font-size:1.8537cqw;width:45.670%;">, quase diretamente, como a diferença de tensão entre</span>
<span class="pdf-t sans" style="left:42.180%;top:66.587%;font-size:1.1686cqw;width:0.325%;">t</span>
<i class="pdf-fill" style="left:34.786%;top:67.363%;width:7.395%;height:0.100%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:66.932%;top:67.363%;width:21.241%;height:0.100%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans" style="left:15.499%;top:67.531%;font-size:1.8537cqw;width:1.236%;">V</span>
<span class="pdf-t sans j" style="left:18.903%;top:67.531%;font-size:1.8537cqw;width:69.266%;">e a tensão medida pelo voltímetro de bancada. (Considere o valor até a terceira casa</span>
<span class="pdf-t sans" style="left:16.728%;top:68.083%;font-size:1.1686cqw;width:1.692%;">DD</span>
<span class="pdf-t sans" style="left:15.499%;top:68.912%;font-size:1.8537cqw;width:7.334%;">decimal).</span>
<i class="pdf-fill" style="left:15.499%;top:68.916%;width:41.133%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.579%;top:71.209%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.579%;top:71.209%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.660%;top:71.209%;width:72.453%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:71.209%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:71.209%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.579%;top:71.266%;width:0.081%;height:2.450%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:71.266%;width:0.081%;height:2.450%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans j" style="left:34.403%;top:71.789%;font-size:1.8537cqw;width:35.028%;">Tensão de limiar de condução do transistor</span>
<i class="pdf-fill" style="left:15.579%;top:73.716%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.660%;top:73.716%;width:36.196%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:51.855%;top:73.716%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:51.936%;top:73.716%;width:36.176%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:73.716%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.579%;top:73.773%;width:0.081%;height:2.937%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:51.855%;top:73.773%;width:0.081%;height:2.937%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:73.773%;width:0.081%;height:2.937%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p3-1" style="left:32.272%;top:74.423%;width:19.120%;height:1.711%;font-size:1.8537cqw;" aria-label="Campo p3-1">
<input class="pdf-field" data-key="p3-2" style="left:76.185%;top:74.423%;width:11.463%;height:1.711%;font-size:1.8537cqw;" aria-label="Campo p3-2">
<span class="pdf-t sans j" style="left:16.567%;top:74.542%;font-size:1.8537cqw;width:13.109%;">Valor medido: V</span>
<span class="pdf-t sans" style="left:30.434%;top:74.542%;font-size:1.8537cqw;width:0.987%;">=</span>
<span class="pdf-t sans j" style="left:52.843%;top:74.542%;font-size:1.8537cqw;width:20.706%;">Valor usado no projeto: V</span>
<span class="pdf-t sans" style="left:74.347%;top:74.542%;font-size:1.8537cqw;width:0.987%;">=</span>
<span class="pdf-t sans" style="left:29.668%;top:75.094%;font-size:1.1686cqw;width:0.322%;">t</span>
<span class="pdf-t sans" style="left:73.541%;top:75.094%;font-size:1.1686cqw;width:0.322%;">t</span>
<i class="pdf-fill" style="left:15.579%;top:76.710%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.579%;top:76.710%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.660%;top:76.710%;width:36.196%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:51.855%;top:76.710%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:51.936%;top:76.710%;width:36.176%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:76.710%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:76.710%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans j" style="left:15.499%;top:78.302%;font-size:1.8537cqw;width:70.900%;">- Compare o valor obtido com o valor usado no projeto do amplificador. O desvio</span>
<span class="pdf-t sans j" style="left:15.499%;top:79.797%;font-size:1.8537cqw;width:51.957%;">apresentado, compromete os calculados realizados no projeto?</span>
<textarea class="pdf-area" data-key="p3-3" style="left:11.892%;top:82.208%;width:76.811%;height:5.710%;font-size:1.8470cqw;" aria-label="Espaço para resposta p3-3"></textarea>
<i class="pdf-fill" style="left:11.670%;top:89.814%;width:76.664%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t" style="left:86.077%;top:90.054%;font-size:2.0149cqw;width:0.967%;">3</span>
<span class="pdf-t sans j" style="left:11.892%;top:90.137%;font-size:1.8537cqw;width:27.951%;">Amplificador para pequenos sinais</span>
</section>
<section class="pdf-page" data-page="4" aria-label="Página 4">
<span class="pdf-t sans j" style="left:15.479%;top:8.314%;font-size:1.8537cqw;width:59.964%;">- [1,0 pt] Porque a tensão no nó A pode ser considerada como a tensão V</span>
<span class="pdf-t sans" style="left:75.677%;top:8.314%;font-size:1.8537cqw;width:0.987%;">?</span>
<span class="pdf-t sans" style="left:75.395%;top:8.866%;font-size:1.1686cqw;width:0.325%;">t</span>
<span class="pdf-t sans j" style="left:23.155%;top:9.940%;font-size:1.8537cqw;width:58.204%;">Dica: considere a impedância do voltímetro e a reta de carga do circuito</span>
<textarea class="pdf-area" data-key="p4-6" style="left:11.892%;top:12.351%;width:76.811%;height:5.998%;font-size:1.8470cqw;" aria-label="Espaço para resposta p4-6"></textarea>
<span class="pdf-t sans b j" data-step="kn" style="left:15.479%;top:19.298%;font-size:1.8537cqw;width:40.568%;">Parâmetro de condutividade do transistor – kn</span>
<span class="pdf-t sans j" style="left:15.499%;top:21.506%;font-size:1.8537cqw;width:72.303%;">Monte agora o circuito mostrado na Fig. 3. A resistência de 5,6 kΩ garante que o transistor</span>
<span class="pdf-t sans j" style="left:15.499%;top:23.001%;font-size:1.8537cqw;width:24.848%;">esteja na região de saturação.</span>
<img class="pdf-img" src="assets/roteiro/exp5/p4-fig1.webp" alt="I" style="left:15.498%;top:25.173%;width:72.329%;height:36.486%;" draggable="false">
<i class="pdf-fill" style="left:11.993%;top:62.307%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:62.307%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:62.307%;width:29.643%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:41.717%;top:62.307%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:41.798%;top:62.307%;width:10.582%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:52.379%;top:62.307%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:52.460%;top:62.307%;width:11.888%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:64.348%;top:62.307%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:64.428%;top:62.307%;width:23.684%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:62.307%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:62.307%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:62.364%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:41.717%;top:62.364%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:64.348%;top:62.364%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:62.364%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p4-1" style="left:46.638%;top:62.997%;width:11.228%;height:1.711%;font-size:1.8537cqw;" aria-label="Campo p4-1">
<span class="pdf-t sans" style="left:42.926%;top:63.115%;font-size:1.8537cqw;width:0.515%;">I</span>
<span class="pdf-t sans" style="left:44.800%;top:63.115%;font-size:1.8537cqw;width:0.987%;">=</span>
<span class="pdf-t sans" style="left:58.202%;top:63.115%;font-size:1.8537cqw;width:2.680%;">mA</span>
<span class="pdf-t sans j" style="left:70.841%;top:63.115%;font-size:1.8537cqw;width:11.022%;">Cálculo de kn</span>
<span class="pdf-t sans" style="left:43.450%;top:63.667%;font-size:1.1686cqw;width:0.846%;">D</span>
<span class="pdf-t sans j" style="left:12.980%;top:64.670%;font-size:1.6724cqw;width:25.896%;">Valores obtidos experimentalmente</span>
<i class="pdf-fill" style="left:11.993%;top:65.298%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:41.717%;top:65.298%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:41.798%;top:65.298%;width:10.582%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:52.379%;top:65.298%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:52.460%;top:65.298%;width:11.888%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:64.348%;top:65.298%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:64.428%;top:65.298%;width:23.684%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:65.298%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:65.355%;width:0.081%;height:2.920%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:41.717%;top:65.355%;width:0.081%;height:2.920%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:64.348%;top:65.355%;width:0.081%;height:2.920%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:65.355%;width:0.081%;height:2.920%;background:rgb(0 0 0)"></i>
<textarea class="pdf-area" data-key="p4-3" style="left:64.808%;top:65.469%;width:23.009%;height:8.721%;font-size:1.8470cqw;" aria-label="Espaço para resposta p4-3"></textarea>
<input class="pdf-field" data-key="p4-2" style="left:48.193%;top:65.988%;width:10.238%;height:1.711%;font-size:1.8537cqw;" aria-label="Campo p4-2">
<span class="pdf-t sans" style="left:42.926%;top:66.106%;font-size:1.8537cqw;width:1.236%;">V</span>
<span class="pdf-t sans" style="left:46.331%;top:66.106%;font-size:1.8537cqw;width:1.011%;">=</span>
<span class="pdf-t sans" style="left:58.767%;top:66.106%;font-size:1.8537cqw;width:1.148%;">V</span>
<span class="pdf-t sans" style="left:44.155%;top:66.658%;font-size:1.1686cqw;width:1.693%;">GS</span>
<i class="pdf-fill" style="left:11.993%;top:68.275%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:68.275%;width:29.643%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:41.717%;top:68.275%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:41.798%;top:68.275%;width:10.582%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:52.379%;top:68.275%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:52.460%;top:68.275%;width:11.888%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:64.348%;top:68.275%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:68.275%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:68.332%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:41.717%;top:68.332%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:64.348%;top:68.332%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:68.332%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p4-4" style="left:46.840%;top:68.933%;width:10.301%;height:1.730%;font-size:1.8537cqw;" aria-label="Campo p4-4">
<span class="pdf-t sans" style="left:61.930%;top:69.051%;font-size:1.1686cqw;width:0.650%;">2</span>
<span class="pdf-t sans" style="left:42.926%;top:69.083%;font-size:1.8537cqw;width:0.927%;">k</span>
<span class="pdf-t sans" style="left:45.001%;top:69.083%;font-size:1.8537cqw;width:0.987%;">=</span>
<span class="pdf-t sans" style="left:57.477%;top:69.083%;font-size:1.8537cqw;width:4.480%;">mA/V</span>
<span class="pdf-t sans" style="left:12.980%;top:69.171%;font-size:1.6724cqw;width:1.115%;">K</span>
<span class="pdf-t sans j" style="left:15.035%;top:69.171%;font-size:1.6724cqw;width:13.788%;">calculado usando I</span>
<span class="pdf-t sans j" style="left:29.950%;top:69.171%;font-size:1.6724cqw;width:2.425%;">e V</span>
<span class="pdf-t sans" style="left:34.322%;top:69.171%;font-size:1.6724cqw;width:6.226%;">medidos</span>
<span class="pdf-t sans" style="left:14.088%;top:69.601%;font-size:1.0881cqw;width:0.604%;">n</span>
<span class="pdf-t sans" style="left:28.822%;top:69.601%;font-size:1.0881cqw;width:0.786%;">D</span>
<span class="pdf-t sans" style="left:32.368%;top:69.601%;font-size:1.0881cqw;width:1.592%;">GS</span>
<span class="pdf-t sans" style="left:43.853%;top:69.635%;font-size:1.1686cqw;width:0.645%;">n</span>
<i class="pdf-fill" style="left:11.993%;top:71.266%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:71.266%;width:29.643%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:41.717%;top:71.266%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:41.798%;top:71.266%;width:10.582%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:52.379%;top:71.266%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:52.460%;top:71.266%;width:11.888%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:64.348%;top:71.266%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:71.266%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:71.323%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:41.717%;top:71.323%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:64.348%;top:71.323%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:71.323%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p4-5" style="left:46.840%;top:71.924%;width:10.644%;height:1.730%;font-size:1.8537cqw;" aria-label="Campo p4-5">
<span class="pdf-t sans" style="left:62.272%;top:72.042%;font-size:1.1686cqw;width:0.650%;">2</span>
<span class="pdf-t sans" style="left:42.926%;top:72.074%;font-size:1.8537cqw;width:0.927%;">k</span>
<span class="pdf-t sans" style="left:45.001%;top:72.074%;font-size:1.8537cqw;width:0.987%;">=</span>
<span class="pdf-t sans" style="left:57.820%;top:72.074%;font-size:1.8537cqw;width:4.480%;">mA/V</span>
<span class="pdf-t sans" style="left:12.980%;top:72.147%;font-size:1.6724cqw;width:1.115%;">K</span>
<span class="pdf-t sans j" style="left:15.116%;top:72.147%;font-size:1.6724cqw;width:24.022%;">usado no projeto do amplificador</span>
<span class="pdf-t sans" style="left:14.088%;top:72.578%;font-size:1.0881cqw;width:0.604%;">n</span>
<span class="pdf-t sans" style="left:43.853%;top:72.626%;font-size:1.1686cqw;width:0.645%;">n</span>
<i class="pdf-fill" style="left:11.993%;top:74.257%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:74.257%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:74.257%;width:29.643%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:41.717%;top:74.257%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:41.798%;top:74.257%;width:10.582%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:52.379%;top:74.257%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:52.460%;top:74.257%;width:11.888%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:64.348%;top:74.257%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:64.428%;top:74.257%;width:23.684%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:74.257%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:74.257%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans j" style="left:11.912%;top:75.852%;font-size:1.8537cqw;width:75.834%;">- [0,5 ponto] Compare o valor medido com o valor usado no projeto do amplificador. Esse valor</span>
<span class="pdf-t sans j" style="left:11.912%;top:77.362%;font-size:1.8537cqw;width:9.852%;">é aceitável?</span>
<textarea class="pdf-area" data-key="p4-7" style="left:11.892%;top:79.772%;width:76.811%;height:8.145%;font-size:1.8470cqw;" aria-label="Espaço para resposta p4-7"></textarea>
<i class="pdf-fill" style="left:11.670%;top:89.814%;width:76.664%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t" style="left:86.077%;top:90.054%;font-size:2.0149cqw;width:0.967%;">4</span>
<span class="pdf-t sans j" style="left:11.892%;top:90.137%;font-size:1.8537cqw;width:27.951%;">Amplificador para pequenos sinais</span>
</section>
<section class="pdf-page" data-page="5" aria-label="Página 5">
<span class="pdf-t sans b j" data-step="sim-dc" style="left:11.912%;top:8.442%;font-size:1.8537cqw;width:67.573%;">4. Simulação do amplificador para pequenos sinais usando MOSFET canal n</span>
<span class="pdf-t sans j" style="left:15.499%;top:12.091%;font-size:1.8537cqw;width:72.643%;">Usando todos os valores obtidos no projeto de amplificador para pequenos sinais</span>
<span class="pdf-t sans j" style="left:15.499%;top:13.586%;font-size:1.8537cqw;width:72.668%;">desenvolvido na aula teórica da disciplina PSI3032 – Laboratório de Eletrônica I, vamos</span>
<span class="pdf-t sans j" style="left:15.499%;top:15.096%;font-size:1.8537cqw;width:72.634%;">simular o comportamento do circuito usando o programa Multisim. Usaremos a versão</span>
<span class="pdf-t sans j" style="left:15.499%;top:16.592%;font-size:1.8537cqw;width:72.639%;">Multisim 14 que está disponível no computador de todas as bancadas. O arquivo com o</span>
<span class="pdf-t sans j" style="left:15.499%;top:18.087%;font-size:1.8537cqw;width:72.686%;">diagrama esquemático da simulação encontra-se na área de trabalho dos computadores</span>
<span class="pdf-t sans j" style="left:15.499%;top:19.597%;font-size:1.8537cqw;width:72.651%;">de cada bancada e/ou no Moodle STOA da Disciplina. O diagrama esquemático</span>
<span class="pdf-t sans j" style="left:15.499%;top:21.093%;font-size:1.8537cqw;width:56.168%;">observado nesse arquivo deve ser similar ao observado na Figura 4.</span>
<img class="pdf-img" src="assets/roteiro/exp5/p5-fig1.webp" alt="Figura 4 – Diagrama esquemático do amplificador de pequenos sinais usando MOSFET" style="left:18.823%;top:23.648%;width:65.214%;height:30.421%;" draggable="false">
<span class="pdf-t sans j" style="left:15.499%;top:55.980%;font-size:1.8537cqw;width:72.585%;">Figura 4 – Diagrama esquemático do amplificador de pequenos sinais usando MOSFET</span>
<span class="pdf-t sans j" style="left:15.499%;top:57.489%;font-size:1.8537cqw;width:5.963%;">canal n</span>
<span class="pdf-t sans b" style="left:15.499%;top:59.711%;font-size:1.8537cqw;width:13.867%;">OBSERVAÇÃO:</span>
<span class="pdf-t sans j" style="left:29.769%;top:59.711%;font-size:1.8537cqw;width:58.420%;">Antes de iniciar a simulação, coloque todos os valores obtidos do projeto</span>
<span class="pdf-t sans j" style="left:15.499%;top:61.207%;font-size:1.8537cqw;width:72.632%;">teórico dentro da tabela 1 (pág. 7 deste roteiro experimental) na linha chamada de</span>
<span class="pdf-t sans i" style="left:15.499%;top:62.702%;font-size:1.8537cqw;width:10.477%;">“calculados”.</span>
<span class="pdf-t sans j" style="left:26.419%;top:62.702%;font-size:1.8537cqw;width:61.767%;">Estes valores foram obtidos na aula teórica da disciplina PSI3322-Eletrônica</span>
<span class="pdf-t sans j" style="left:15.499%;top:64.212%;font-size:1.8537cqw;width:72.632%;">II. Para facilitar ao aluno, o projeto desenvolvido em aula teórica se encontra também</span>
<span class="pdf-t sans j" style="left:15.499%;top:65.707%;font-size:1.8537cqw;width:41.273%;">disponível no apêndice deste roteiro experimental.</span>
<span class="pdf-t sans b j" data-step="sim-dc" style="left:15.479%;top:70.137%;font-size:1.8537cqw;width:26.218%;">Análise em Corrente Contínua</span>
<span class="pdf-t sans j" style="left:15.479%;top:73.142%;font-size:1.8537cqw;width:72.636%;">Obtenha os valores de tensão e corrente de cada nó do circuito em corrente contínua</span>
<span class="pdf-t sans j" style="left:15.479%;top:74.641%;font-size:1.8537cqw;width:47.014%;">(DC) e adicione esses valores na tabela 1 dentro da linha</span>
<span class="pdf-t sans i" style="left:63.038%;top:74.641%;font-size:1.8537cqw;width:9.545%;">“simulados”</span>
<span class="pdf-t sans" style="left:72.574%;top:74.641%;font-size:1.8537cqw;width:0.504%;">.</span>
<span class="pdf-t sans j" style="left:15.479%;top:76.151%;font-size:1.8537cqw;width:72.629%;">Também, imprima o diagrama esquemático do circuito e preencha nele os valores das</span>
<span class="pdf-t sans j" style="left:15.479%;top:77.647%;font-size:1.8537cqw;width:61.284%;">correntes e tensões obtidos da simulação. Anexe esta página ao relatório (</span>
<span class="pdf-t sans b j" style="left:76.785%;top:77.647%;font-size:1.8537cqw;width:7.502%;">Anexo A</span>
<span class="pdf-t sans" style="left:84.280%;top:77.647%;font-size:1.8537cqw;width:1.132%;">).</span>
<span class="pdf-t sans b" style="left:15.499%;top:80.652%;font-size:1.8537cqw;width:13.855%;">OBSERVAÇÃO:</span>
<span class="pdf-t sans j" style="left:30.393%;top:80.652%;font-size:1.8537cqw;width:37.464%;">Para conseguir esses valores use o menu</span>
<span class="pdf-t sans i j" style="left:68.907%;top:80.652%;font-size:1.8537cqw;width:19.260%;">Simulate/Analyses and</span>
<span class="pdf-t sans i j" style="left:15.479%;top:82.147%;font-size:1.8537cqw;width:26.187%;">Simulation/DC Operating Point.</span>
<span class="pdf-t sans j" style="left:42.463%;top:82.147%;font-size:1.8537cqw;width:45.679%;">Selecione todas as variáveis que você quer simular e</span>
<span class="pdf-t sans" style="left:15.479%;top:83.657%;font-size:1.8537cqw;width:4.818%;">clique</span>
<span class="pdf-t sans i" style="left:21.039%;top:83.657%;font-size:1.8537cqw;width:3.808%;">Add.</span>
<span class="pdf-t sans j" style="left:25.593%;top:83.657%;font-size:1.8537cqw;width:14.583%;">Depois clique em</span>
<span class="pdf-t sans i" style="left:40.931%;top:83.657%;font-size:1.8537cqw;width:3.385%;">Run</span>
<span class="pdf-t sans j" style="left:45.062%;top:83.657%;font-size:1.8537cqw;width:43.075%;">para simular. Para facilitar ao aluno, as variáveis a</span>
<span class="pdf-t sans j" style="left:15.479%;top:85.153%;font-size:1.8537cqw;width:35.752%;">simular já estão selecionadas no programa.</span>
<i class="pdf-fill" style="left:11.670%;top:89.814%;width:76.664%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t" style="left:86.077%;top:90.054%;font-size:2.0149cqw;width:0.967%;">5</span>
<span class="pdf-t sans j" style="left:11.892%;top:90.137%;font-size:1.8537cqw;width:27.951%;">Amplificador para pequenos sinais</span>
</section>
<section class="pdf-page" data-page="6" aria-label="Página 6">
<span class="pdf-t sans b j" data-step="sim-ac" style="left:15.499%;top:8.442%;font-size:1.8537cqw;width:49.030%;">Análise em Corrente alternada e resposta em frequência</span>
<span class="pdf-t sans j" style="left:15.499%;top:10.667%;font-size:1.8537cqw;width:72.579%;">Antes de iniciar a simulação em corrente alternada preencha a Tabela 2 na coluna</span>
<span class="pdf-t sans j" style="left:15.499%;top:12.162%;font-size:1.8537cqw;width:72.579%;">“Teórico” com os valores calculados teoricamente que se encontram no apêndice deste</span>
<span class="pdf-t sans j" style="left:15.499%;top:13.672%;font-size:1.8537cqw;width:16.849%;">roteiro experimental.</span>
<span class="pdf-t sans j" style="left:15.499%;top:15.880%;font-size:1.8537cqw;width:72.691%;">Faça a simulação da resposta em frequência para determinar o ganho com a resistência</span>
<span class="pdf-t sans j" style="left:15.499%;top:17.361%;font-size:1.8537cqw;width:9.803%;">de carga (G</span>
<span class="pdf-t sans j" style="left:25.895%;top:17.361%;font-size:1.8537cqw;width:19.608%;">). Para isso use o menu</span>
<span class="pdf-t sans i j" style="left:46.069%;top:17.361%;font-size:1.8537cqw;width:38.306%;">Simulate/ Analyses and Simulation/AC Sweep.</span>
<span class="pdf-t sans" style="left:84.949%;top:17.361%;font-size:1.8537cqw;width:3.242%;">Use</span>
<span class="pdf-t sans" style="left:25.311%;top:17.913%;font-size:1.1686cqw;width:0.584%;">v</span>
<span class="pdf-t sans j" style="left:15.499%;top:18.856%;font-size:1.8537cqw;width:41.898%;">os seguintes parâmetros para realizar a simulação:</span>
<span class="pdf-t sans i j" style="left:15.499%;top:21.093%;font-size:1.8537cqw;width:19.065%;">Frequency Parameters:</span>
<i class="pdf-fill" style="left:15.579%;top:23.261%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.579%;top:23.261%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.660%;top:23.261%;width:27.003%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.664%;top:23.261%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.745%;top:23.261%;width:20.173%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:62.917%;top:23.261%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:62.917%;top:23.261%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.579%;top:23.318%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.664%;top:23.318%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:62.917%;top:23.318%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans i j" style="left:16.567%;top:23.713%;font-size:1.8537cqw;width:21.242%;">Start frequency (FSTART)</span>
<span class="pdf-t sans i j" style="left:43.672%;top:23.713%;font-size:1.8537cqw;width:3.711%;">1 Hz</span>
<i class="pdf-fill" style="left:15.579%;top:25.540%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.660%;top:25.540%;width:27.003%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.664%;top:25.540%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.745%;top:25.540%;width:20.173%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:62.917%;top:25.540%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.579%;top:25.597%;width:0.081%;height:2.208%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.664%;top:25.597%;width:0.081%;height:2.208%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:62.917%;top:25.597%;width:0.081%;height:2.208%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans i j" style="left:16.567%;top:25.992%;font-size:1.8537cqw;width:20.133%;">Stop frequency (FSTOP)</span>
<span class="pdf-t sans i j" style="left:43.672%;top:25.992%;font-size:1.8537cqw;width:6.229%;">10 MHz</span>
<i class="pdf-fill" style="left:15.579%;top:27.805%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.660%;top:27.805%;width:27.003%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.664%;top:27.805%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.745%;top:27.805%;width:20.173%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:62.917%;top:27.805%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.579%;top:27.862%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.664%;top:27.862%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:62.917%;top:27.862%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans i j" style="left:16.567%;top:28.257%;font-size:1.8537cqw;width:9.449%;">Sweep type</span>
<span class="pdf-t sans i" style="left:43.672%;top:28.257%;font-size:1.8537cqw;width:6.270%;">Decade</span>
<i class="pdf-fill" style="left:15.579%;top:30.084%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.660%;top:30.084%;width:27.003%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.664%;top:30.084%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.745%;top:30.084%;width:20.173%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:62.917%;top:30.084%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.579%;top:30.141%;width:0.081%;height:2.211%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.664%;top:30.141%;width:0.081%;height:2.211%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:62.917%;top:30.141%;width:0.081%;height:2.211%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans i j" style="left:16.567%;top:30.536%;font-size:1.8537cqw;width:23.599%;">Number of points per decade</span>
<span class="pdf-t sans i" style="left:43.672%;top:30.536%;font-size:1.8537cqw;width:1.975%;">10</span>
<i class="pdf-fill" style="left:15.579%;top:32.352%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.660%;top:32.352%;width:27.003%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.664%;top:32.352%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.745%;top:32.352%;width:20.173%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:62.917%;top:32.352%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.579%;top:32.409%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.664%;top:32.409%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:62.917%;top:32.409%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans i j" style="left:16.567%;top:32.818%;font-size:1.8537cqw;width:11.162%;">Vertical Scale</span>
<span class="pdf-t sans i" style="left:43.672%;top:32.818%;font-size:1.8537cqw;width:6.048%;">Decibel</span>
<i class="pdf-fill" style="left:15.579%;top:34.631%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.579%;top:34.631%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.660%;top:34.631%;width:27.003%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.664%;top:34.631%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.745%;top:34.631%;width:20.173%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:62.917%;top:34.631%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:62.917%;top:34.631%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans i" style="left:15.499%;top:34.741%;font-size:1.8537cqw;width:5.943%;">Output:</span>
<span class="pdf-t sans i" style="left:15.499%;top:36.963%;font-size:1.8537cqw;width:18.239%;">V(Vsaida)/V(Ventrada)</span>
<span class="pdf-t sans j" style="left:15.499%;top:40.808%;font-size:1.8537cqw;width:45.961%;">Marque corretamente as frequências de corte inferior (f</span>
<span class="pdf-t sans j" style="left:62.152%;top:40.808%;font-size:1.8537cqw;width:11.306%;">) e superior (f</span>
<span class="pdf-t sans j" style="left:74.327%;top:40.808%;font-size:1.8537cqw;width:13.853%;">) do amplificador</span>
<span class="pdf-t sans" style="left:61.507%;top:41.361%;font-size:1.1686cqw;width:0.650%;">L</span>
<span class="pdf-t sans" style="left:73.480%;top:41.361%;font-size:1.1686cqw;width:0.844%;">H</span>
<span class="pdf-t sans j" style="left:15.499%;top:42.318%;font-size:1.8537cqw;width:72.645%;">usando os cursores do programa. A impressão deverá mostrar o valor de ganho em</span>
<span class="pdf-t sans j" style="left:15.499%;top:43.814%;font-size:1.8537cqw;width:72.694%;">frequências médias e as frequências de corte superior e inferior. Imprima essas curvas e</span>
<span class="pdf-t sans j" style="left:15.499%;top:45.309%;font-size:1.8537cqw;width:72.645%;">adicione ao relatório: Resposta em frequência SIMULADA com resistência de carga</span>
<span class="pdf-t sans" style="left:15.499%;top:46.819%;font-size:1.8537cqw;width:0.617%;">(</span>
<span class="pdf-t sans b j" style="left:16.123%;top:46.819%;font-size:1.8537cqw;width:7.500%;">Anexo B</span>
<span class="pdf-t sans j" style="left:23.618%;top:46.819%;font-size:1.8537cqw;width:54.315%;">). Adicione todos esses valores na Tabela 2 na coluna “Simulado”.</span>
<span class="pdf-t sans b j" data-step="dc" style="left:11.912%;top:50.437%;font-size:1.8537cqw;width:26.843%;">5. Montagem e caracterização</span>
<span class="pdf-t sans b j" data-step="dc" style="left:15.499%;top:54.071%;font-size:1.8537cqw;width:34.123%;">Caraterização em corrente contínua:</span>
<span class="pdf-t sans j" style="left:50.848%;top:54.071%;font-size:1.8537cqw;width:37.308%;">Monte o amplificador e meça as tensões</span>
<span class="pdf-t sans j" style="left:15.499%;top:55.581%;font-size:1.8537cqw;width:44.195%;">contínuas e correntes de todos os nós do amplificador</span>
<span class="pdf-t sans b j" style="left:60.217%;top:55.581%;font-size:1.8537cqw;width:27.975%;">sem aplicar o sinal alternado de</span>
<span class="pdf-t sans b j" style="left:15.499%;top:57.090%;font-size:1.8537cqw;width:8.203%;">entrada v</span>
<span class="pdf-t sans j" style="left:25.371%;top:57.090%;font-size:1.8537cqw;width:48.754%;">. Adicione todos esses valores na tabela 1 dentro do campo</span>
<span class="pdf-t sans i" style="left:74.589%;top:57.090%;font-size:1.8537cqw;width:12.722%;">“experimentais”</span>
<span class="pdf-t sans" style="left:87.326%;top:57.090%;font-size:1.8537cqw;width:0.504%;">.</span>
<span class="pdf-t sans b" style="left:23.699%;top:57.643%;font-size:1.1686cqw;width:1.684%;">sig</span>
<span class="pdf-t sans b j" data-step="ac" style="left:14.914%;top:59.312%;font-size:1.8537cqw;width:33.098%;">Caracterização do ponto quiescente:</span>
<span class="pdf-t sans j" style="left:48.813%;top:59.312%;font-size:1.8537cqw;width:39.334%;">Aplicar usando o gerador de funções um sinal</span>
<span class="pdf-t sans j" style="left:14.914%;top:60.808%;font-size:1.8537cqw;width:73.200%;">alternado senoidal na entrada de 100 mVpp e frequência de 1 KHz. Medir a tensão de</span>
<span class="pdf-t sans j" style="left:14.914%;top:62.303%;font-size:1.8537cqw;width:73.209%;">entrada no canal 1 do osciloscópio e a tensão de saída no canal 2 do osciloscópio.</span>
<span class="pdf-t sans j" style="left:14.914%;top:63.813%;font-size:1.8537cqw;width:73.258%;">Aumentar gradativamente a tensão de entrada do gerador até observar uma saturação no</span>
<span class="pdf-t sans j" style="left:14.914%;top:65.309%;font-size:1.8537cqw;width:73.213%;">semiciclo positivo, negativo ou ambos. Anote os valores de tensão de entrada que</span>
<span class="pdf-t sans j" style="left:14.914%;top:66.818%;font-size:1.8537cqw;width:51.554%;">produzem essa saturação e diga em qual semiciclo aconteceu:</span>
<span class="pdf-t sans j" data-step="clip" style="left:14.935%;top:69.738%;font-size:1.8537cqw;width:27.508%;">- Tensão de entrada p/ saturação:</span>
<span class="pdf-t sans j" style="left:14.935%;top:72.744%;font-size:1.8537cqw;width:32.085%;">- Semiciclo da tensão de saída afetado:</span>
<span class="pdf-t sans" style="left:14.935%;top:75.752%;font-size:1.8537cqw;width:0.625%;">-</span>
<span class="pdf-t sans j" style="left:17.855%;top:75.752%;font-size:1.8537cqw;width:69.914%;">[1,0 pt] O que podemos concluir? É possível com essa caracterização saber se o</span>
<span class="pdf-t sans j" style="left:17.855%;top:77.248%;font-size:1.8537cqw;width:25.776%;">transistor está bem polarizado?</span>
<textarea class="pdf-area" data-key="p6-1" style="left:11.892%;top:79.658%;width:76.811%;height:8.259%;font-size:1.8470cqw;" aria-label="Espaço para resposta p6-1"></textarea>
<i class="pdf-fill" style="left:11.670%;top:89.814%;width:76.664%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t" style="left:86.077%;top:90.054%;font-size:2.0149cqw;width:0.967%;">6</span>
<span class="pdf-t sans j" style="left:11.892%;top:90.137%;font-size:1.8537cqw;width:27.951%;">Amplificador para pequenos sinais</span>
</section>
<section class="pdf-page" data-page="7" aria-label="Página 7">
<span class="pdf-t sans b j" data-step="sweep" style="left:15.499%;top:8.442%;font-size:1.8537cqw;width:33.834%;">Caracterização em corrente alternada:</span>
<span class="pdf-t sans j" style="left:49.982%;top:8.442%;font-size:1.8537cqw;width:38.187%;">Aplicar usando o gerador de funções um sinal</span>
<span class="pdf-t sans j" style="left:15.499%;top:9.955%;font-size:1.8537cqw;width:55.456%;">alternado senoidal na entrada de 100 mVpp e frequência de 1 KHz.</span>
<span class="pdf-t sans b j" style="left:71.526%;top:9.955%;font-size:1.8537cqw;width:16.666%;">Não se esqueça de</span>
<span class="pdf-t sans b j" style="left:15.499%;top:11.450%;font-size:1.8537cqw;width:49.762%;">ativar a saída do gerador em High-Z (alta impedância).</span>
<span class="pdf-t sans j" style="left:66.066%;top:11.450%;font-size:1.8537cqw;width:22.117%;">O canal 1 do osciloscópio</span>
<span class="pdf-t sans j" style="left:15.499%;top:12.960%;font-size:1.8537cqw;width:72.642%;">deverá estar medindo o sinal de entrada e o canal 2, a tensão na resistência de carga.</span>
<span class="pdf-t sans j" style="left:15.499%;top:14.455%;font-size:1.8537cqw;width:72.643%;">Com a finalidade de obter curvas estáveis no osciloscópio vamos usar o trigger externo.</span>
<span class="pdf-t sans j" style="left:15.499%;top:15.951%;font-size:1.8537cqw;width:72.668%;">Para isso conecte um cabo coaxial entre o trigger do gerador de funções e o trigger do</span>
<span class="pdf-t sans j" style="left:15.499%;top:17.461%;font-size:1.8537cqw;width:41.642%;">osciloscópio. Ative o trigger do osciloscópio para “</span>
<span class="pdf-t sans b j" style="left:57.155%;top:17.461%;font-size:1.8537cqw;width:13.864%;">Trigger Externo</span>
<span class="pdf-t sans j" style="left:71.022%;top:17.461%;font-size:1.8537cqw;width:17.152%;">”. Faça e imprima as</span>
<span class="pdf-t sans j" style="left:15.499%;top:18.970%;font-size:1.8537cqw;width:52.069%;">curvas de resposta em frequência com resistência de carga (G</span>
<span class="pdf-t sans j" style="left:68.201%;top:18.970%;font-size:1.8537cqw;width:19.974%;">) usando o programa do</span>
<span class="pdf-t sans" style="left:67.617%;top:19.523%;font-size:1.1686cqw;width:0.584%;">v</span>
<span class="pdf-t sans" style="left:15.499%;top:20.480%;font-size:1.8537cqw;width:9.769%;">computador</span>
<span class="pdf-t sans i j" style="left:25.794%;top:20.480%;font-size:1.8537cqw;width:24.111%;">Resposta em Frequencia.exe</span>
<span class="pdf-t sans" style="left:49.901%;top:20.480%;font-size:1.8537cqw;width:0.504%;">.</span>
<span class="pdf-t sans b" style="left:15.499%;top:22.688%;font-size:1.8537cqw;width:13.867%;">OBSERVAÇÃO:</span>
<span class="pdf-t sans j" style="left:29.849%;top:22.688%;font-size:1.8537cqw;width:51.630%;">Preencha com os seguintes valores antes de rodar o programa:</span>
<i class="pdf-fill" style="left:15.579%;top:24.856%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.579%;top:24.856%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.660%;top:24.856%;width:22.510%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.171%;top:24.856%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.251%;top:24.856%;width:8.241%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:46.492%;top:24.856%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:46.492%;top:24.856%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:53.649%;top:24.856%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:53.649%;top:24.856%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:53.729%;top:24.856%;width:23.719%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:77.450%;top:24.856%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:77.530%;top:24.856%;width:9.434%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:86.964%;top:24.856%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:86.964%;top:24.856%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.579%;top:24.913%;width:0.081%;height:2.193%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.171%;top:24.913%;width:0.081%;height:2.193%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:46.492%;top:24.913%;width:0.081%;height:2.193%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:53.649%;top:24.913%;width:0.081%;height:2.193%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:77.450%;top:24.913%;width:0.081%;height:2.193%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:86.964%;top:24.913%;width:0.081%;height:2.193%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans i j" style="left:16.567%;top:25.308%;font-size:1.8537cqw;width:16.305%;">Waveform Function:</span>
<span class="pdf-t sans i" style="left:39.118%;top:25.308%;font-size:1.8537cqw;width:3.566%;">Sine</span>
<span class="pdf-t sans i j" style="left:54.596%;top:25.308%;font-size:1.8537cqw;width:14.674%;">Frequência inicial:</span>
<span class="pdf-t sans i j" style="left:78.417%;top:25.308%;font-size:1.8537cqw;width:4.735%;">10 Hz</span>
<i class="pdf-fill" style="left:15.579%;top:27.107%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.660%;top:27.107%;width:22.510%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.171%;top:27.107%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.251%;top:27.107%;width:8.241%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:46.492%;top:27.107%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:53.649%;top:27.107%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:53.729%;top:27.107%;width:23.719%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:77.450%;top:27.107%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:77.530%;top:27.107%;width:9.434%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:86.964%;top:27.107%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.579%;top:27.164%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.171%;top:27.164%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:46.492%;top:27.164%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:53.649%;top:27.164%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:77.450%;top:27.164%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:86.964%;top:27.164%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans i j" style="left:16.567%;top:27.573%;font-size:1.8537cqw;width:17.433%;">Tensão de entrada (v</span>
<span class="pdf-t sans i" style="left:34.564%;top:27.573%;font-size:1.8537cqw;width:0.564%;">)</span>
<span class="pdf-t sans i j" style="left:39.118%;top:27.573%;font-size:1.8537cqw;width:6.226%;">0,1 Vpp</span>
<span class="pdf-t sans i j" style="left:54.596%;top:27.573%;font-size:1.8537cqw;width:13.485%;">Frequência final:</span>
<span class="pdf-t sans i j" style="left:78.417%;top:27.573%;font-size:1.8537cqw;width:5.219%;">1 MHz</span>
<span class="pdf-t sans i" style="left:33.960%;top:28.125%;font-size:1.1686cqw;width:0.650%;">e</span>
<i class="pdf-fill" style="left:15.579%;top:29.386%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.660%;top:29.386%;width:22.510%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.171%;top:29.386%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.251%;top:29.386%;width:8.241%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:46.492%;top:29.386%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:53.649%;top:29.386%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:53.729%;top:29.386%;width:23.719%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:77.450%;top:29.386%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:77.530%;top:29.386%;width:9.434%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:86.964%;top:29.386%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.579%;top:29.443%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.171%;top:29.443%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:46.492%;top:29.443%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:53.649%;top:29.443%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:77.450%;top:29.443%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:86.964%;top:29.443%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans i" style="left:16.567%;top:29.838%;font-size:1.8537cqw;width:5.742%;">Trigger</span>
<span class="pdf-t sans i" style="left:39.118%;top:29.838%;font-size:1.8537cqw;width:6.246%;">Externo</span>
<span class="pdf-t sans i j" style="left:54.596%;top:29.838%;font-size:1.8537cqw;width:20.799%;">Atraso entre medidas seg</span>
<span class="pdf-t sans i j" style="left:78.417%;top:29.838%;font-size:1.8537cqw;width:2.378%;">1 s</span>
<i class="pdf-fill" style="left:15.579%;top:31.665%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.579%;top:31.665%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:15.660%;top:31.665%;width:22.510%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.171%;top:31.665%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:38.251%;top:31.665%;width:8.241%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:46.492%;top:31.665%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:46.492%;top:31.665%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:53.649%;top:31.665%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:53.649%;top:31.665%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:53.729%;top:31.665%;width:23.719%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:77.450%;top:31.665%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:77.530%;top:31.665%;width:9.434%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:86.964%;top:31.665%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:86.964%;top:31.665%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans j" style="left:14.935%;top:33.274%;font-size:1.8537cqw;width:73.222%;">Marque no gráfico impresso os valores de ganho em frequências medias, as frequências</span>
<span class="pdf-t sans j" style="left:14.935%;top:34.784%;font-size:1.8537cqw;width:14.282%;">de corte inferior (f</span>
<span class="pdf-t sans j" style="left:29.869%;top:34.784%;font-size:1.8537cqw;width:10.771%;">) e superior (f</span>
<span class="pdf-t sans j" style="left:41.495%;top:34.784%;font-size:1.8537cqw;width:46.672%;">) e adicione também esses valores na Tabela 2 na coluna</span>
<span class="pdf-t sans" style="left:29.225%;top:35.336%;font-size:1.1686cqw;width:0.650%;">L</span>
<span class="pdf-t sans" style="left:40.649%;top:35.336%;font-size:1.1686cqw;width:0.844%;">H</span>
<span class="pdf-t sans j" style="left:14.935%;top:36.293%;font-size:1.8537cqw;width:73.183%;">“Experimental”. O gráfico impresso deverá ter o título: Resposta em frequência</span>
<span class="pdf-t sans j" style="left:14.935%;top:37.789%;font-size:1.8537cqw;width:36.450%;">EXPERIMENTAL com resistência de carga (</span>
<span class="pdf-t sans b j" style="left:51.392%;top:37.789%;font-size:1.8537cqw;width:7.496%;">Anexo C</span>
<span class="pdf-t sans" style="left:58.887%;top:37.789%;font-size:1.8537cqw;width:1.128%;">).</span>
<span class="pdf-t sans b j" style="left:11.912%;top:42.902%;font-size:1.8537cqw;width:22.994%;">6. Análise dos resultados</span>
<span class="pdf-t sans j" data-step="dc" style="left:11.912%;top:46.563%;font-size:1.8537cqw;width:73.942%;">[2,0 pts] Tabela 1 – Valores teóricos, simulados e experimentais da polarização do circuito</span>
<span class="pdf-t sans j" style="left:28.580%;top:48.058%;font-size:1.8537cqw;width:15.192%;">amplificador MOS.</span>
<i class="pdf-fill" style="left:11.993%;top:50.227%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:50.227%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:50.227%;width:13.923%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:25.996%;top:50.227%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:26.076%;top:50.227%;width:7.943%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:34.020%;top:50.227%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:34.101%;top:50.227%;width:7.959%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.060%;top:50.227%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.140%;top:50.227%;width:7.983%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.123%;top:50.227%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.203%;top:50.227%;width:7.959%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.162%;top:50.227%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.243%;top:50.227%;width:7.943%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:66.186%;top:50.227%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:66.267%;top:50.227%;width:7.959%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.226%;top:50.227%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.307%;top:50.227%;width:7.959%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:82.265%;top:50.227%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:82.346%;top:50.227%;width:7.963%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:90.308%;top:50.227%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:90.308%;top:50.227%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:50.283%;width:0.081%;height:4.062%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:25.996%;top:50.283%;width:0.081%;height:4.062%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:34.020%;top:50.283%;width:0.081%;height:4.062%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.060%;top:50.283%;width:0.081%;height:4.062%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.123%;top:50.283%;width:0.081%;height:4.062%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.162%;top:50.283%;width:0.081%;height:4.062%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:66.186%;top:50.283%;width:0.081%;height:4.062%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.226%;top:50.283%;width:0.081%;height:4.062%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:82.265%;top:50.283%;width:0.081%;height:4.062%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:90.308%;top:50.283%;width:0.081%;height:4.062%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans" style="left:15.942%;top:50.693%;font-size:1.8537cqw;width:6.145%;">Valores</span>
<span class="pdf-t sans" style="left:29.104%;top:50.693%;font-size:1.8537cqw;width:1.236%;">V</span>
<span class="pdf-t sans" style="left:37.163%;top:50.693%;font-size:1.8537cqw;width:1.236%;">V</span>
<span class="pdf-t sans" style="left:45.142%;top:50.693%;font-size:1.8537cqw;width:1.236%;">V</span>
<span class="pdf-t sans" style="left:52.782%;top:50.693%;font-size:1.8537cqw;width:1.236%;">V</span>
<span class="pdf-t sans" style="left:60.741%;top:50.693%;font-size:1.8537cqw;width:1.236%;">V</span>
<span class="pdf-t sans" style="left:69.571%;top:50.693%;font-size:1.8537cqw;width:0.515%;">I</span>
<span class="pdf-t sans" style="left:76.865%;top:50.693%;font-size:1.8537cqw;width:0.515%;">I</span>
<span class="pdf-t sans" style="left:84.888%;top:50.693%;font-size:1.8537cqw;width:0.515%;">I</span>
<span class="pdf-t sans" style="left:30.272%;top:51.245%;font-size:1.1686cqw;width:0.786%;">D</span>
<span class="pdf-t sans" style="left:38.332%;top:51.245%;font-size:1.1686cqw;width:0.725%;">S</span>
<span class="pdf-t sans" style="left:46.331%;top:51.245%;font-size:1.1686cqw;width:0.850%;">G</span>
<span class="pdf-t sans" style="left:53.971%;top:51.245%;font-size:1.1686cqw;width:1.551%;">DS</span>
<span class="pdf-t sans" style="left:61.930%;top:51.245%;font-size:1.1686cqw;width:1.612%;">GS</span>
<span class="pdf-t sans" style="left:70.035%;top:51.245%;font-size:1.1686cqw;width:0.786%;">D</span>
<span class="pdf-t sans" style="left:77.349%;top:51.245%;font-size:1.1686cqw;width:2.297%;">RG1</span>
<span class="pdf-t sans" style="left:85.372%;top:51.245%;font-size:1.1686cqw;width:2.297%;">RG2</span>
<span class="pdf-t sans" style="left:28.943%;top:52.547%;font-size:1.8537cqw;width:2.337%;">(V)</span>
<span class="pdf-t sans" style="left:36.962%;top:52.547%;font-size:1.8537cqw;width:2.337%;">(V)</span>
<span class="pdf-t sans" style="left:45.001%;top:52.547%;font-size:1.8537cqw;width:2.341%;">(V)</span>
<span class="pdf-t sans" style="left:52.984%;top:52.547%;font-size:1.8537cqw;width:2.337%;">(V)</span>
<span class="pdf-t sans" style="left:60.983%;top:52.547%;font-size:1.8537cqw;width:2.337%;">(V)</span>
<span class="pdf-t sans" style="left:68.262%;top:52.547%;font-size:1.8537cqw;width:3.869%;">(mA)</span>
<span class="pdf-t sans" style="left:76.563%;top:52.547%;font-size:1.8537cqw;width:3.385%;">(µA)</span>
<span class="pdf-t sans" style="left:84.583%;top:52.547%;font-size:1.8537cqw;width:3.388%;">(µA)</span>
<i class="pdf-fill" style="left:11.993%;top:54.345%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:54.345%;width:13.923%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:25.996%;top:54.345%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:26.076%;top:54.345%;width:7.943%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:34.020%;top:54.345%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:34.101%;top:54.345%;width:7.959%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.060%;top:54.345%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.140%;top:54.345%;width:7.983%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.123%;top:54.345%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.203%;top:54.345%;width:7.959%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.162%;top:54.345%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.243%;top:54.345%;width:7.943%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:66.186%;top:54.345%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:66.267%;top:54.345%;width:7.959%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.226%;top:54.345%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.307%;top:54.345%;width:7.959%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:82.265%;top:54.345%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:82.346%;top:54.345%;width:7.963%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:90.308%;top:54.345%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:54.402%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:25.996%;top:54.402%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:34.020%;top:54.402%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.060%;top:54.402%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.123%;top:54.402%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.162%;top:54.402%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:66.186%;top:54.402%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.226%;top:54.402%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:82.265%;top:54.402%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:90.308%;top:54.402%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p7-1" style="left:26.456%;top:54.516%;width:7.269%;height:2.754%;font-size:1.8470cqw;" aria-label="Campo p7-1">
<input class="pdf-field" data-key="p7-2" style="left:34.480%;top:54.516%;width:7.284%;height:2.754%;font-size:1.8470cqw;" aria-label="Campo p7-2">
<input class="pdf-field" data-key="p7-3" style="left:42.520%;top:54.516%;width:7.307%;height:2.754%;font-size:1.8470cqw;" aria-label="Campo p7-3">
<input class="pdf-field" data-key="p7-4" style="left:50.583%;top:54.516%;width:7.284%;height:2.754%;font-size:1.8470cqw;" aria-label="Campo p7-4">
<input class="pdf-field" data-key="p7-5" style="left:58.622%;top:54.516%;width:7.269%;height:2.754%;font-size:1.8470cqw;" aria-label="Campo p7-5">
<input class="pdf-field" data-key="p7-6" style="left:66.647%;top:54.516%;width:7.284%;height:2.754%;font-size:1.8470cqw;" aria-label="Campo p7-6">
<input class="pdf-field" data-key="p7-7" style="left:74.686%;top:54.516%;width:7.284%;height:2.754%;font-size:1.8470cqw;" aria-label="Campo p7-7">
<input class="pdf-field" data-key="p7-8" style="left:82.726%;top:54.516%;width:7.287%;height:2.754%;font-size:1.8470cqw;" aria-label="Campo p7-8">
<span class="pdf-t sans" style="left:12.980%;top:55.168%;font-size:1.8537cqw;width:8.563%;">calculados</span>
<i class="pdf-fill" style="left:11.993%;top:57.336%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:57.336%;width:13.923%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:25.996%;top:57.336%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:26.076%;top:57.336%;width:7.943%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:34.020%;top:57.336%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:34.101%;top:57.336%;width:7.959%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.060%;top:57.336%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.140%;top:57.336%;width:7.983%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.123%;top:57.336%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.203%;top:57.336%;width:7.959%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.162%;top:57.336%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.243%;top:57.336%;width:7.943%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:66.186%;top:57.336%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:66.267%;top:57.336%;width:7.959%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.226%;top:57.336%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.307%;top:57.336%;width:7.959%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:82.265%;top:57.336%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:82.346%;top:57.336%;width:7.963%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:90.308%;top:57.336%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:57.393%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:25.996%;top:57.393%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:34.020%;top:57.393%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.060%;top:57.393%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.123%;top:57.393%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.162%;top:57.393%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:66.186%;top:57.393%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.226%;top:57.393%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:82.265%;top:57.393%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:90.308%;top:57.393%;width:0.081%;height:2.934%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p7-9" style="left:26.456%;top:57.507%;width:7.269%;height:2.754%;font-size:1.8470cqw;" aria-label="Campo p7-9">
<input class="pdf-field" data-key="p7-10" style="left:34.480%;top:57.507%;width:7.284%;height:2.754%;font-size:1.8470cqw;" aria-label="Campo p7-10">
<input class="pdf-field" data-key="p7-11" style="left:42.520%;top:57.507%;width:7.307%;height:2.754%;font-size:1.8470cqw;" aria-label="Campo p7-11">
<input class="pdf-field" data-key="p7-12" style="left:50.583%;top:57.507%;width:7.284%;height:2.754%;font-size:1.8470cqw;" aria-label="Campo p7-12">
<input class="pdf-field" data-key="p7-13" style="left:58.622%;top:57.507%;width:7.269%;height:2.754%;font-size:1.8470cqw;" aria-label="Campo p7-13">
<input class="pdf-field" data-key="p7-14" style="left:66.647%;top:57.507%;width:7.284%;height:2.754%;font-size:1.8470cqw;" aria-label="Campo p7-14">
<input class="pdf-field" data-key="p7-15" style="left:74.686%;top:57.507%;width:7.284%;height:2.754%;font-size:1.8470cqw;" aria-label="Campo p7-15">
<input class="pdf-field" data-key="p7-16" style="left:82.726%;top:57.507%;width:7.287%;height:2.754%;font-size:1.8470cqw;" aria-label="Campo p7-16">
<span class="pdf-t sans" style="left:12.980%;top:58.144%;font-size:1.8537cqw;width:8.160%;">simulados</span>
<i class="pdf-fill" style="left:11.993%;top:60.327%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:60.327%;width:13.923%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:25.996%;top:60.327%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:26.076%;top:60.327%;width:7.943%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:34.020%;top:60.327%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:34.101%;top:60.327%;width:7.959%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.060%;top:60.327%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.140%;top:60.327%;width:7.983%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.123%;top:60.327%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.203%;top:60.327%;width:7.959%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.162%;top:60.327%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.243%;top:60.327%;width:7.943%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:66.186%;top:60.327%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:66.267%;top:60.327%;width:7.959%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.226%;top:60.327%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.307%;top:60.327%;width:7.959%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:82.265%;top:60.327%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:82.346%;top:60.327%;width:7.963%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:90.308%;top:60.327%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:60.384%;width:0.081%;height:2.920%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:25.996%;top:60.384%;width:0.081%;height:2.920%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:34.020%;top:60.384%;width:0.081%;height:2.920%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.060%;top:60.384%;width:0.081%;height:2.920%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.123%;top:60.384%;width:0.081%;height:2.920%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.162%;top:60.384%;width:0.081%;height:2.920%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:66.186%;top:60.384%;width:0.081%;height:2.920%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.226%;top:60.384%;width:0.081%;height:2.920%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:82.265%;top:60.384%;width:0.081%;height:2.920%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:90.308%;top:60.384%;width:0.081%;height:2.920%;background:rgb(0 0 0)"></i>
<input class="pdf-field" data-key="p7-17" style="left:26.456%;top:60.498%;width:7.269%;height:2.739%;font-size:1.8470cqw;" aria-label="Campo p7-17">
<input class="pdf-field" data-key="p7-18" style="left:34.480%;top:60.498%;width:7.284%;height:2.739%;font-size:1.8470cqw;" aria-label="Campo p7-18">
<input class="pdf-field" data-key="p7-19" style="left:42.520%;top:60.498%;width:7.307%;height:2.739%;font-size:1.8470cqw;" aria-label="Campo p7-19">
<input class="pdf-field" data-key="p7-20" style="left:50.583%;top:60.498%;width:7.284%;height:2.739%;font-size:1.8470cqw;" aria-label="Campo p7-20">
<input class="pdf-field" data-key="p7-21" style="left:58.622%;top:60.498%;width:7.269%;height:2.739%;font-size:1.8470cqw;" aria-label="Campo p7-21">
<input class="pdf-field" data-key="p7-22" style="left:66.647%;top:60.498%;width:7.284%;height:2.739%;font-size:1.8470cqw;" aria-label="Campo p7-22">
<input class="pdf-field" data-key="p7-23" style="left:74.686%;top:60.498%;width:7.284%;height:2.739%;font-size:1.8470cqw;" aria-label="Campo p7-23">
<input class="pdf-field" data-key="p7-24" style="left:82.726%;top:60.498%;width:7.287%;height:2.739%;font-size:1.8470cqw;" aria-label="Campo p7-24">
<span class="pdf-t sans" style="left:12.980%;top:61.135%;font-size:1.8537cqw;width:11.283%;">experimentais</span>
<i class="pdf-fill" style="left:11.993%;top:63.304%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:63.304%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:63.304%;width:13.923%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:25.996%;top:63.304%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:26.076%;top:63.304%;width:7.943%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:34.020%;top:63.304%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:34.101%;top:63.304%;width:7.959%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.060%;top:63.304%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:42.140%;top:63.304%;width:7.983%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.123%;top:63.304%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.203%;top:63.304%;width:7.959%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.162%;top:63.304%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:58.243%;top:63.304%;width:7.943%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:66.186%;top:63.304%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:66.267%;top:63.304%;width:7.959%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.226%;top:63.304%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:74.307%;top:63.304%;width:7.959%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:82.265%;top:63.304%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:82.346%;top:63.304%;width:7.963%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:90.308%;top:63.304%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:90.308%;top:63.304%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans j" data-step="sweep" style="left:11.912%;top:67.929%;font-size:1.8537cqw;width:75.458%;">[1,5 pts] Tabela 2 – Parâmetros teóricos, simulados e experimentais obtidos da resposta em</span>
<span class="pdf-t sans j" style="left:28.580%;top:69.425%;font-size:1.8537cqw;width:28.555%;">frequência do circuito amplificador.</span>
<i class="pdf-fill" style="left:16.728%;top:71.594%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:16.728%;top:71.594%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:16.808%;top:71.594%;width:16.224%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.033%;top:71.594%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.113%;top:71.594%;width:50.260%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:83.374%;top:71.594%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:83.374%;top:71.594%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:16.728%;top:71.651%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.194%;top:71.651%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.033%;top:71.651%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:83.374%;top:71.651%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans" style="left:54.293%;top:72.060%;font-size:1.8537cqw;width:1.338%;">R</span>
<span class="pdf-t sans j" style="left:56.550%;top:72.060%;font-size:1.8537cqw;width:5.803%;">= 100K</span>
<span class="pdf-t sans" style="left:55.623%;top:72.612%;font-size:1.1686cqw;width:0.645%;">L</span>
<span class="pdf-t sans" style="left:20.213%;top:73.185%;font-size:1.8537cqw;width:9.374%;">Parâmetros</span>
<i class="pdf-fill" style="left:16.728%;top:73.872%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.194%;top:73.872%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.033%;top:73.872%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.275%;top:73.872%;width:15.579%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:73.872%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.934%;top:73.872%;width:16.583%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:65.516%;top:73.872%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:65.597%;top:73.872%;width:17.775%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:83.374%;top:73.872%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:16.728%;top:73.930%;width:0.081%;height:2.211%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.194%;top:73.930%;width:0.081%;height:2.211%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.033%;top:73.930%;width:0.081%;height:2.211%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:73.930%;width:0.081%;height:2.211%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:65.516%;top:73.930%;width:0.081%;height:2.211%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:83.374%;top:73.930%;width:0.081%;height:2.211%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans" style="left:38.050%;top:74.328%;font-size:1.8537cqw;width:6.045%;">Teórico</span>
<span class="pdf-t sans" style="left:53.387%;top:74.328%;font-size:1.8537cqw;width:7.576%;">Simulado</span>
<span class="pdf-t sans" style="left:69.088%;top:74.328%;font-size:1.8537cqw;width:10.578%;">Experimental</span>
<i class="pdf-fill" style="left:16.728%;top:76.141%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:16.808%;top:76.141%;width:16.224%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.194%;top:76.141%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.033%;top:76.141%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.275%;top:76.141%;width:15.579%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:76.141%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.934%;top:76.141%;width:16.583%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:65.516%;top:76.141%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:65.597%;top:76.141%;width:17.775%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:83.374%;top:76.141%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:16.728%;top:76.198%;width:0.081%;height:3.717%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.194%;top:76.198%;width:0.081%;height:3.717%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.033%;top:76.198%;width:0.081%;height:3.717%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:76.198%;width:0.081%;height:3.717%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:65.516%;top:76.198%;width:0.081%;height:3.717%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:83.374%;top:76.198%;width:0.081%;height:3.717%;background:rgb(0 0 0)"></i>
<textarea class="pdf-area" data-key="p7-25" style="left:33.493%;top:76.312%;width:15.065%;height:3.537%;font-size:1.8470cqw;" aria-label="Espaço para resposta p7-25"></textarea>
<textarea class="pdf-area" data-key="p7-26" style="left:49.313%;top:76.312%;width:15.908%;height:3.537%;font-size:1.8470cqw;" aria-label="Espaço para resposta p7-26"></textarea>
<textarea class="pdf-area" data-key="p7-27" style="left:65.977%;top:76.312%;width:17.102%;height:3.537%;font-size:1.8470cqw;" aria-label="Espaço para resposta p7-27"></textarea>
<span class="pdf-t sans j" style="left:17.714%;top:76.593%;font-size:1.8537cqw;width:12.589%;">Ganho em freq.</span>
<span class="pdf-t sans j" style="left:17.714%;top:78.102%;font-size:1.8537cqw;width:9.954%;">Médias (dB)</span>
<i class="pdf-fill" style="left:16.728%;top:79.915%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:16.808%;top:79.915%;width:16.224%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.194%;top:79.915%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.033%;top:79.915%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.275%;top:79.915%;width:15.579%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:79.915%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.934%;top:79.915%;width:16.583%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:65.516%;top:79.915%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:65.597%;top:79.915%;width:17.775%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:83.374%;top:79.915%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:16.728%;top:79.972%;width:0.081%;height:3.703%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.194%;top:79.972%;width:0.081%;height:3.703%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.033%;top:79.972%;width:0.081%;height:3.703%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:79.972%;width:0.081%;height:3.703%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:65.516%;top:79.972%;width:0.081%;height:3.703%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:83.374%;top:79.972%;width:0.081%;height:3.703%;background:rgb(0 0 0)"></i>
<textarea class="pdf-area" data-key="p7-28" style="left:33.493%;top:80.086%;width:15.065%;height:3.523%;font-size:1.8470cqw;" aria-label="Espaço para resposta p7-28"></textarea>
<textarea class="pdf-area" data-key="p7-29" style="left:49.313%;top:80.086%;width:15.908%;height:3.523%;font-size:1.8470cqw;" aria-label="Espaço para resposta p7-29"></textarea>
<textarea class="pdf-area" data-key="p7-30" style="left:65.977%;top:80.086%;width:17.102%;height:3.523%;font-size:1.8470cqw;" aria-label="Espaço para resposta p7-30"></textarea>
<span class="pdf-t sans j" style="left:17.714%;top:80.367%;font-size:1.8537cqw;width:11.239%;">Freq. de corte</span>
<span class="pdf-t sans j" style="left:17.714%;top:81.877%;font-size:1.8537cqw;width:7.300%;">inferior (f</span>
<span class="pdf-t sans" style="left:25.673%;top:81.877%;font-size:1.8537cqw;width:0.604%;">)</span>
<span class="pdf-t sans" style="left:25.029%;top:82.429%;font-size:1.1686cqw;width:0.650%;">L</span>
<i class="pdf-fill" style="left:16.728%;top:83.675%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:16.808%;top:83.675%;width:16.224%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.194%;top:83.675%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.033%;top:83.675%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.275%;top:83.675%;width:15.579%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:83.675%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.934%;top:83.675%;width:16.583%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:65.516%;top:83.675%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:65.597%;top:83.675%;width:17.775%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:83.374%;top:83.675%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:16.728%;top:83.732%;width:0.081%;height:3.732%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.194%;top:83.732%;width:0.081%;height:3.732%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.033%;top:83.732%;width:0.081%;height:3.732%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:83.732%;width:0.081%;height:3.732%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:65.516%;top:83.732%;width:0.081%;height:3.732%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:83.374%;top:83.732%;width:0.081%;height:3.732%;background:rgb(0 0 0)"></i>
<textarea class="pdf-area" data-key="p7-31" style="left:49.313%;top:83.846%;width:15.908%;height:3.551%;font-size:1.8470cqw;" aria-label="Espaço para resposta p7-31"></textarea>
<textarea class="pdf-area" data-key="p7-32" style="left:65.977%;top:83.846%;width:17.102%;height:3.551%;font-size:1.8470cqw;" aria-label="Espaço para resposta p7-32"></textarea>
<span class="pdf-t sans j" style="left:17.714%;top:84.141%;font-size:1.8537cqw;width:11.239%;">Freq. de corte</span>
<span class="pdf-t sans" style="left:39.581%;top:84.882%;font-size:1.8537cqw;width:2.982%;">-----</span>
<span class="pdf-t sans j" style="left:17.714%;top:85.651%;font-size:1.8537cqw;width:8.331%;">superior (f</span>
<span class="pdf-t sans" style="left:26.882%;top:85.651%;font-size:1.8537cqw;width:0.604%;">)</span>
<span class="pdf-t sans" style="left:26.056%;top:86.203%;font-size:1.1686cqw;width:0.844%;">H</span>
<i class="pdf-fill" style="left:16.728%;top:87.464%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:16.728%;top:87.464%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:16.808%;top:87.464%;width:16.224%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.033%;top:87.464%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:33.113%;top:87.464%;width:15.740%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:87.464%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.934%;top:87.464%;width:16.583%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:65.516%;top:87.464%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:65.597%;top:87.464%;width:17.775%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:83.374%;top:87.464%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:83.374%;top:87.464%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.670%;top:89.814%;width:76.664%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t" style="left:86.077%;top:90.054%;font-size:2.0149cqw;width:0.967%;">7</span>
<span class="pdf-t sans j" style="left:11.892%;top:90.137%;font-size:1.8537cqw;width:27.951%;">Amplificador para pequenos sinais</span>
</section>
<section class="pdf-page" data-page="8" aria-label="Página 8">
<span class="pdf-t sans" style="left:14.935%;top:8.442%;font-size:1.8537cqw;width:0.625%;">-</span>
<span class="pdf-t sans j" style="left:18.472%;top:8.442%;font-size:1.8537cqw;width:68.153%;">[1,0 pt] Qual foi a diferença entre o circuito projetado, simulado e testado? Explique</span>
<span class="pdf-t sans j" style="left:17.956%;top:9.955%;font-size:1.8537cqw;width:55.262%;">em função dos dados medidos e justifique eventuais discrepâncias.</span>
<textarea class="pdf-area" data-key="p8-1" style="left:11.892%;top:12.365%;width:76.811%;height:10.869%;font-size:1.8470cqw;" aria-label="Espaço para resposta p8-1"></textarea>
<span class="pdf-t sans" style="left:14.935%;top:24.183%;font-size:1.8537cqw;width:0.625%;">-</span>
<span class="pdf-t sans j" style="left:17.956%;top:24.183%;font-size:1.8537cqw;width:69.790%;">[1,0 pt] As frequências de corte foram as esperadas? Se não, a que se deve esse</span>
<span class="pdf-t sans" style="left:17.956%;top:25.679%;font-size:1.8537cqw;width:6.246%;">desvio?</span>
<textarea class="pdf-area" data-key="p8-2" style="left:11.892%;top:28.089%;width:76.811%;height:12.325%;font-size:1.8470cqw;" aria-label="Espaço para resposta p8-2"></textarea>
<span class="pdf-t sans b j" style="left:11.912%;top:41.364%;font-size:1.8537cqw;width:19.831%;">7. [1,0 pt] Conclusões</span>
<textarea class="pdf-area" data-key="p8-3" style="left:11.892%;top:43.774%;width:76.811%;height:32.823%;font-size:1.8470cqw;" aria-label="Espaço para resposta p8-3"></textarea>
<span class="pdf-t sans b j" style="left:11.912%;top:77.547%;font-size:1.8537cqw;width:9.550%;">8. Anexos</span>
<span class="pdf-t sans b j" style="left:11.912%;top:80.495%;font-size:1.8537cqw;width:7.475%;">Anexo A</span>
<span class="pdf-t sans" style="left:19.891%;top:80.495%;font-size:1.8537cqw;width:1.031%;">–</span>
<span class="pdf-t sans j" style="left:22.349%;top:80.495%;font-size:1.8537cqw;width:65.263%;">Diagrama esquemático do circuito amplificador MOSFET FC preenchido com os</span>
<span class="pdf-t sans j" style="left:22.631%;top:81.991%;font-size:1.8537cqw;width:34.604%;">valores de tensões e correntes simuladas.</span>
<span class="pdf-t sans b j" style="left:11.912%;top:84.198%;font-size:1.8537cqw;width:7.475%;">Anexo B</span>
<span class="pdf-t sans j" style="left:19.870%;top:84.198%;font-size:1.8537cqw;width:55.815%;">–  Resposta em frequência SIMULADA com resistência de carga (R</span>
<span class="pdf-t sans j" style="left:76.805%;top:84.198%;font-size:1.8537cqw;width:6.911%;">= 100K).</span>
<span class="pdf-t sans" style="left:75.677%;top:84.751%;font-size:1.1686cqw;width:0.645%;">L</span>
<span class="pdf-t sans b j" style="left:11.912%;top:86.420%;font-size:1.8537cqw;width:7.475%;">Anexo C</span>
<span class="pdf-t sans j" style="left:19.870%;top:86.420%;font-size:1.8537cqw;width:60.207%;">–  Resposta em frequência EXPERIMENTAL com resistência de carga (R</span>
<span class="pdf-t sans j" style="left:81.137%;top:86.420%;font-size:1.8537cqw;width:6.330%;">= 100K)</span>
<span class="pdf-t sans" style="left:80.069%;top:86.973%;font-size:1.1686cqw;width:0.645%;">L</span>
<i class="pdf-fill" style="left:11.670%;top:89.814%;width:76.664%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t" style="left:86.077%;top:90.054%;font-size:2.0149cqw;width:0.967%;">8</span>
<span class="pdf-t sans j" style="left:11.892%;top:90.137%;font-size:1.8537cqw;width:27.951%;">Amplificador para pequenos sinais</span>
</section>
<section class="pdf-page" data-page="9" aria-label="Página 9">
<span class="pdf-t sans b j" style="left:23.900%;top:8.442%;font-size:1.8537cqw;width:52.220%;">Apêndice: Projeto de um amplificador para pequenos sinais</span>
<span class="pdf-t sans j" style="left:12.275%;top:12.889%;font-size:1.8537cqw;width:34.624%;">Amplificador para pequenos sinais usando</span>
<span class="pdf-t sans b j" style="left:47.362%;top:12.889%;font-size:1.8537cqw;width:14.467%;">MOSFET canal n</span>
<span class="pdf-t sans j" style="left:62.313%;top:12.889%;font-size:1.8537cqw;width:13.062%;">na configuração</span>
<span class="pdf-t sans b j" style="left:75.858%;top:12.889%;font-size:1.8537cqw;width:11.480%;">fonte comum</span>
<span class="pdf-t sans" style="left:87.326%;top:12.889%;font-size:1.8537cqw;width:0.484%;">.</span>
<span class="pdf-t sans j" style="left:19.205%;top:17.304%;font-size:1.8537cqw;width:61.629%;">Tabela A1 – Parâmetros iniciais usados para o projeto do amplificador MOS</span>
<i class="pdf-fill" style="left:11.993%;top:19.487%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:19.487%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:19.487%;width:36.781%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:19.487%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.934%;top:19.487%;width:39.178%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:19.487%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:19.487%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:19.544%;width:0.081%;height:2.208%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:19.544%;width:0.081%;height:2.208%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:19.544%;width:0.081%;height:2.208%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans b j" style="left:22.026%;top:19.939%;font-size:1.8537cqw;width:16.749%;">Parâmetros iniciais</span>
<span class="pdf-t sans b" style="left:65.275%;top:19.939%;font-size:1.8537cqw;width:6.553%;">Valores</span>
<i class="pdf-fill" style="left:11.993%;top:21.751%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:21.751%;width:36.781%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:21.751%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.934%;top:21.751%;width:39.178%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:21.751%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:21.808%;width:0.081%;height:2.208%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:21.808%;width:0.081%;height:2.208%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:21.808%;width:0.081%;height:2.208%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans" style="left:12.980%;top:22.218%;font-size:1.8537cqw;width:1.236%;">V</span>
<span class="pdf-t sans" style="left:49.861%;top:22.218%;font-size:1.8537cqw;width:4.231%;">+15V</span>
<span class="pdf-t sans" style="left:14.169%;top:22.770%;font-size:1.1686cqw;width:1.612%;">DD</span>
<i class="pdf-fill" style="left:11.993%;top:24.016%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:24.016%;width:36.781%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:24.016%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.934%;top:24.016%;width:39.178%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:24.016%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:24.073%;width:0.081%;height:3.717%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:24.073%;width:0.081%;height:3.717%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:24.073%;width:0.081%;height:3.717%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans j" style="left:12.980%;top:24.468%;font-size:1.8537cqw;width:16.518%;">Corrente de dreno (I</span>
<span class="pdf-t sans" style="left:30.272%;top:24.468%;font-size:1.8537cqw;width:0.564%;">)</span>
<span class="pdf-t sans j" style="left:49.861%;top:24.468%;font-size:1.8537cqw;width:37.099%;">0,11 mA (isto vai permitir um ganho de tensão</span>
<span class="pdf-t sans" style="left:29.466%;top:25.020%;font-size:1.1686cqw;width:0.844%;">D</span>
<span class="pdf-t sans j" style="left:49.861%;top:25.978%;font-size:1.8537cqw;width:24.662%;">em circuito aberto de aprox. A</span>
<span class="pdf-t sans j" style="left:76.422%;top:25.978%;font-size:1.8537cqw;width:7.032%;">~ 26 dB)</span>
<span class="pdf-t sans" style="left:74.528%;top:26.530%;font-size:1.1686cqw;width:1.229%;">v0</span>
<i class="pdf-fill" style="left:11.993%;top:27.790%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:27.790%;width:36.781%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:27.790%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.934%;top:27.790%;width:39.178%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:27.790%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:27.847%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:27.847%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:27.847%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans j" style="left:12.980%;top:28.243%;font-size:1.8537cqw;width:13.278%;">Sinal de entrada</span>
<span class="pdf-t sans j" style="left:49.861%;top:28.243%;font-size:1.8537cqw;width:27.879%;">Onda senoidal de 1 kHz e 100 mV</span>
<span class="pdf-t sans" style="left:77.732%;top:28.795%;font-size:1.1686cqw;width:4.554%;">pico-pico</span>
<i class="pdf-fill" style="left:11.993%;top:30.069%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:30.069%;width:36.781%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:30.069%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.934%;top:30.069%;width:39.178%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:30.069%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:30.127%;width:0.081%;height:2.211%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:30.127%;width:0.081%;height:2.211%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:30.127%;width:0.081%;height:2.211%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans j" style="left:12.980%;top:30.521%;font-size:1.8537cqw;width:30.599%;">Resistência do gerador de entrada (R</span>
<span class="pdf-t sans" style="left:44.981%;top:30.521%;font-size:1.8537cqw;width:0.625%;">)</span>
<span class="pdf-t sans j" style="left:49.861%;top:30.521%;font-size:1.8537cqw;width:5.340%;">4,7 kΩ</span>
<span class="pdf-t sans" style="left:43.551%;top:31.077%;font-size:1.1686cqw;width:1.456%;">sig</span>
<i class="pdf-fill" style="left:11.993%;top:32.338%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:32.338%;width:36.781%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:32.338%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.934%;top:32.338%;width:39.178%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:32.338%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:32.394%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:32.394%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:32.394%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans j" style="left:12.980%;top:32.790%;font-size:1.8537cqw;width:21.170%;">Resistência de entrada (R</span>
<span class="pdf-t sans" style="left:34.947%;top:32.790%;font-size:1.8537cqw;width:0.584%;">)</span>
<span class="pdf-t sans j" style="left:49.861%;top:32.790%;font-size:1.8537cqw;width:5.843%;">545 kΩ</span>
<span class="pdf-t sans" style="left:34.101%;top:33.342%;font-size:1.1686cqw;width:0.892%;">in</span>
<i class="pdf-fill" style="left:11.993%;top:34.616%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:34.616%;width:36.781%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:34.616%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.934%;top:34.616%;width:39.178%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:34.616%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:34.673%;width:0.081%;height:2.208%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:34.673%;width:0.081%;height:2.208%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:34.673%;width:0.081%;height:2.208%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans j" style="left:12.980%;top:35.068%;font-size:1.8537cqw;width:19.537%;">Resistência de carga (R</span>
<span class="pdf-t sans" style="left:33.073%;top:35.068%;font-size:1.8537cqw;width:0.584%;">)</span>
<span class="pdf-t sans j" style="left:49.861%;top:35.068%;font-size:1.8537cqw;width:5.843%;">100 kΩ</span>
<span class="pdf-t sans" style="left:32.469%;top:35.621%;font-size:1.1686cqw;width:0.650%;">L</span>
<i class="pdf-fill" style="left:11.993%;top:36.881%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:36.881%;width:36.781%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:36.881%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.934%;top:36.881%;width:39.178%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:36.881%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:36.938%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:36.938%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:36.938%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans j" style="left:12.980%;top:37.333%;font-size:1.8537cqw;width:24.014%;">Frequência de corte inferior (f</span>
<span class="pdf-t sans" style="left:37.566%;top:37.333%;font-size:1.8537cqw;width:0.584%;">)</span>
<span class="pdf-t sans j" style="left:49.861%;top:37.333%;font-size:1.8537cqw;width:7.274%;">≤ 110 Hz</span>
<span class="pdf-t sans" style="left:36.962%;top:37.885%;font-size:1.1686cqw;width:0.650%;">L</span>
<i class="pdf-fill" style="left:11.993%;top:39.160%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:39.160%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:39.160%;width:36.781%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:39.160%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.934%;top:39.160%;width:39.178%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:39.160%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:39.160%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans j" style="left:11.912%;top:41.478%;font-size:1.8537cqw;width:32.816%;">Circuito esquemático do amplificador a</span>
<span class="pdf-t sans b j" style="left:45.968%;top:41.478%;font-size:1.8537cqw;width:15.014%;">MOSFET canal n</span>
<span class="pdf-t sans j" style="left:61.708%;top:41.478%;font-size:1.8537cqw;width:13.303%;">na configuração</span>
<span class="pdf-t sans b j" style="left:75.737%;top:41.478%;font-size:1.8537cqw;width:11.690%;">fonte comum</span>
<span class="pdf-t sans j" style="left:11.912%;top:42.988%;font-size:1.8537cqw;width:24.465%;">como apresentado na Fig. A1.</span>
<img class="pdf-img" src="assets/roteiro/exp5/p9-fig1.webp" alt="" style="left:12.456%;top:45.824%;width:75.258%;height:26.787%;" draggable="false">
<i class="pdf-rule" style="left:20.769%;top:72.748%;width:1.147%;border-top-width:max(1px,0.1433cqw)"></i>
<i class="pdf-rule" style="left:53.422%;top:72.764%;width:1.145%;border-top-width:max(1px,0.1433cqw)"></i>
<i class="pdf-rule" style="left:60.296%;top:72.764%;width:1.147%;border-top-width:max(1px,0.1433cqw)"></i>
<i class="pdf-rule" style="left:70.611%;top:72.764%;width:1.145%;border-top-width:max(1px,0.1433cqw)"></i>
<i class="pdf-rule" style="left:43.139%;top:72.764%;width:1.145%;border-top-width:max(1px,0.1433cqw)"></i>
<i class="pdf-rule" style="left:79.204%;top:72.764%;width:1.147%;border-top-width:max(1px,0.1433cqw)"></i>
<i class="pdf-rule" style="left:21.056%;top:72.949%;width:0.573%;border-top-width:max(1px,0.1433cqw)"></i>
<i class="pdf-rule" style="left:53.707%;top:72.967%;width:0.573%;border-top-width:max(1px,0.1433cqw)"></i>
<i class="pdf-rule" style="left:60.583%;top:72.967%;width:0.573%;border-top-width:max(1px,0.1433cqw)"></i>
<i class="pdf-rule" style="left:70.896%;top:72.967%;width:0.574%;border-top-width:max(1px,0.1433cqw)"></i>
<i class="pdf-rule" style="left:43.426%;top:72.967%;width:0.573%;border-top-width:max(1px,0.1433cqw)"></i>
<i class="pdf-rule" style="left:79.492%;top:72.967%;width:0.573%;border-top-width:max(1px,0.1433cqw)"></i>
<span class="pdf-t sans j" style="left:12.275%;top:76.806%;font-size:1.8537cqw;width:75.495%;">Figura A1 – Diagrama esquemático de um circuito amplificador MOSFET Fonte Comum (FC).</span>
<span class="pdf-t sans j" style="left:29.366%;top:79.740%;font-size:1.8537cqw;width:41.314%;">Tabela A2 – Dados do transistor usados no projeto</span>
<i class="pdf-fill" style="left:11.993%;top:81.909%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:81.909%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:81.909%;width:36.781%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:81.909%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.934%;top:81.909%;width:39.178%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:81.909%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:81.909%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:81.966%;width:0.081%;height:2.208%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:81.966%;width:0.081%;height:2.208%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:81.966%;width:0.081%;height:2.208%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans b j" style="left:22.026%;top:82.375%;font-size:1.8537cqw;width:16.749%;">Parâmetros iniciais</span>
<span class="pdf-t sans b" style="left:65.275%;top:82.375%;font-size:1.8537cqw;width:6.553%;">Valores</span>
<i class="pdf-fill" style="left:11.993%;top:84.174%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:84.174%;width:36.781%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:84.174%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.934%;top:84.174%;width:39.178%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:84.174%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:84.231%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:84.231%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:84.231%;width:0.081%;height:2.222%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans j" style="left:12.980%;top:84.626%;font-size:1.8537cqw;width:26.871%;">Tensão de limiar de condução (V</span>
<span class="pdf-t sans" style="left:40.085%;top:84.626%;font-size:1.8537cqw;width:0.584%;">)</span>
<span class="pdf-t sans j" style="left:65.396%;top:84.626%;font-size:1.8537cqw;width:6.292%;">+1,09 V</span>
<span class="pdf-t sans" style="left:39.803%;top:85.178%;font-size:1.1686cqw;width:0.325%;">t</span>
<i class="pdf-fill" style="left:11.993%;top:86.453%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:86.453%;width:36.781%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:86.453%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.934%;top:86.453%;width:39.178%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:86.453%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:86.509%;width:0.081%;height:2.208%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:86.509%;width:0.081%;height:2.208%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:86.509%;width:0.081%;height:2.208%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans" style="left:72.493%;top:86.517%;font-size:1.1686cqw;width:0.650%;">2</span>
<span class="pdf-t sans j" style="left:63.985%;top:86.549%;font-size:1.8537cqw;width:8.535%;">0,92 mA/V</span>
<span class="pdf-t sans j" style="left:12.980%;top:86.905%;font-size:1.8537cqw;width:25.259%;">Parâmetro de condutividade (K</span>
<span class="pdf-t sans" style="left:38.795%;top:86.905%;font-size:1.8537cqw;width:0.604%;">)</span>
<span class="pdf-t sans" style="left:38.191%;top:87.456%;font-size:1.1686cqw;width:0.650%;">n</span>
<i class="pdf-fill" style="left:11.993%;top:88.717%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:88.717%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:88.717%;width:36.781%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.853%;top:88.717%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:48.934%;top:88.717%;width:39.178%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:88.717%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:88.112%;top:88.717%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.670%;top:89.814%;width:76.664%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t" style="left:86.077%;top:90.054%;font-size:2.0149cqw;width:0.967%;">9</span>
<span class="pdf-t sans j" style="left:11.892%;top:90.137%;font-size:1.8537cqw;width:27.951%;">Amplificador para pequenos sinais</span>
</section>
<section class="pdf-page" data-page="10" aria-label="Página 10">
<span class="pdf-t sans j" style="left:15.499%;top:8.442%;font-size:1.8537cqw;width:72.047%;">A Fig. A2 apresenta o circuito esquemático do amplificador projetado com os valores</span>
<span class="pdf-t sans j" style="left:15.499%;top:9.955%;font-size:1.8537cqw;width:38.513%;">obtidos no projeto para todos os componentes.</span>
<img class="pdf-img" src="assets/roteiro/exp5/p10-fig1.webp" alt="Figura A2 – Circuito esquemático do amplificador projetado, com valores de todos os" style="left:15.867%;top:12.896%;width:67.634%;height:26.058%;" draggable="false">
<span class="pdf-t sans j" style="left:15.398%;top:40.552%;font-size:1.8537cqw;width:69.264%;">Figura A2 – Circuito esquemático do amplificador projetado, com valores de todos os</span>
<span class="pdf-t sans" style="left:44.336%;top:42.048%;font-size:1.8537cqw;width:11.408%;">componentes.</span>
<span class="pdf-t sans b j" style="left:18.782%;top:46.477%;font-size:1.8537cqw;width:62.476%;">Resumo dos valores de tensão e corrente CC do amplificador projetado</span>
<i class="pdf-fill" style="left:11.993%;top:48.646%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:48.646%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:48.646%;width:38.775%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.848%;top:48.646%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.929%;top:48.646%;width:38.775%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:89.704%;top:48.646%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:89.704%;top:48.646%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:48.703%;width:0.081%;height:3.133%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.848%;top:48.703%;width:0.081%;height:3.133%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:89.704%;top:48.703%;width:0.081%;height:3.133%;background:rgb(0 0 0)"></i>
<span class="pdf-t cambria" style="left:26.822%;top:49.434%;font-size:1.8537cqw;width:1.159%;">𝑉</span>
<span class="pdf-t cambria j" style="left:29.446%;top:49.434%;font-size:1.8537cqw;width:6.614%;">= 9,83 𝑉</span>
<span class="pdf-t cambria" style="left:65.295%;top:49.434%;font-size:1.8537cqw;width:1.159%;">𝑉</span>
<span class="pdf-t cambria j" style="left:68.604%;top:49.434%;font-size:1.8537cqw;width:6.634%;">= 4,59 𝑉</span>
<span class="pdf-t cambria" style="left:27.995%;top:49.953%;font-size:1.3500cqw;width:0.886%;">𝐷</span>
<span class="pdf-t cambria" style="left:66.469%;top:49.953%;font-size:1.3500cqw;width:1.592%;">𝐷𝑆</span>
<i class="pdf-fill" style="left:11.993%;top:51.836%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:51.836%;width:38.775%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.848%;top:51.836%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.929%;top:51.836%;width:38.775%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:89.704%;top:51.836%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:51.893%;width:0.081%;height:3.122%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.848%;top:51.893%;width:0.081%;height:3.122%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:89.704%;top:51.893%;width:0.081%;height:3.122%;background:rgb(0 0 0)"></i>
<span class="pdf-t cambria" style="left:26.963%;top:52.598%;font-size:1.8537cqw;width:1.159%;">𝑉</span>
<span class="pdf-t cambria j" style="left:29.345%;top:52.598%;font-size:1.8537cqw;width:6.573%;">= 5,24 𝑉</span>
<span class="pdf-t cambria" style="left:65.335%;top:52.598%;font-size:1.8537cqw;width:1.159%;">𝑉</span>
<span class="pdf-t cambria j" style="left:68.564%;top:52.598%;font-size:1.8537cqw;width:6.634%;">= 1,58 𝑉</span>
<span class="pdf-t cambria" style="left:28.137%;top:53.118%;font-size:1.3500cqw;width:0.665%;">𝑆</span>
<span class="pdf-t cambria" style="left:66.509%;top:53.118%;font-size:1.3500cqw;width:1.511%;">𝐺𝑆</span>
<i class="pdf-fill" style="left:11.993%;top:55.015%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:55.015%;width:38.775%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.848%;top:55.015%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.929%;top:55.015%;width:38.775%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:89.704%;top:55.015%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:55.072%;width:0.081%;height:3.105%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.848%;top:55.072%;width:0.081%;height:3.105%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:89.704%;top:55.072%;width:0.081%;height:3.105%;background:rgb(0 0 0)"></i>
<textarea class="pdf-area" data-key="p10-1" style="left:51.308%;top:55.186%;width:38.100%;height:5.802%;font-size:1.8470cqw;" aria-label="Espaço para resposta p10-1"></textarea>
<img class="pdf-img" src="assets/roteiro/exp5/p10-fig2.webp" alt="Ganho de tensão e frequência de corte inferior do amplificador projetado" style="left:56.421%;top:55.252%;width:27.755%;height:4.628%;" draggable="false">
<span class="pdf-t cambria" style="left:26.862%;top:55.774%;font-size:1.8537cqw;width:1.159%;">𝑉</span>
<span class="pdf-t cambria j" style="left:29.406%;top:55.774%;font-size:1.8537cqw;width:6.614%;">= 6,82 𝑉</span>
<span class="pdf-t cambria" style="left:28.036%;top:56.294%;font-size:1.3500cqw;width:0.806%;">𝐺</span>
<i class="pdf-fill" style="left:11.993%;top:58.177%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:58.177%;width:38.775%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.848%;top:58.177%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:89.704%;top:58.177%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:58.234%;width:0.081%;height:2.820%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.848%;top:58.234%;width:0.081%;height:2.820%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:89.704%;top:58.234%;width:0.081%;height:2.820%;background:rgb(0 0 0)"></i>
<span class="pdf-t cambria" style="left:26.197%;top:58.609%;font-size:1.8537cqw;width:0.703%;">𝐼</span>
<span class="pdf-t cambria j" style="left:28.419%;top:58.609%;font-size:1.8537cqw;width:8.266%;">= 0,11 𝑚𝐴</span>
<span class="pdf-t cambria" style="left:26.902%;top:59.128%;font-size:1.3500cqw;width:0.886%;">𝐷</span>
<i class="pdf-fill" style="left:11.993%;top:61.054%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:11.993%;top:61.054%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:12.073%;top:61.054%;width:38.775%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.848%;top:61.054%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:50.929%;top:61.054%;width:38.775%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:89.704%;top:61.054%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<i class="pdf-fill" style="left:89.704%;top:61.054%;width:0.081%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t sans b j" style="left:18.218%;top:63.372%;font-size:1.8537cqw;width:63.624%;">Ganho de tensão e frequência de corte inferior do amplificador projetado</span>
<img class="pdf-img" src="assets/roteiro/exp5/p10-fig3.webp" alt="10" style="left:10.704%;top:64.828%;width:80.595%;height:24.682%;" draggable="false">
<textarea class="pdf-area" data-key="p10-2" style="left:11.892%;top:65.782%;width:76.811%;height:22.135%;font-size:1.8470cqw;" aria-label="Espaço para resposta p10-2"></textarea>
<i class="pdf-fill" style="left:11.670%;top:89.814%;width:76.664%;height:0.057%;background:rgb(0 0 0)"></i>
<span class="pdf-t" style="left:86.077%;top:90.054%;font-size:2.0149cqw;width:1.934%;">10</span>
<span class="pdf-t sans j" style="left:11.892%;top:90.137%;font-size:1.8537cqw;width:27.951%;">Amplificador para pequenos sinais</span>
</section>
</div>
