/*
 * 实验 7 · 555 多谐振荡器 —— 右侧三维模型与模型下方的题号、设置（葡语，不写标题和计算）。
 * scenes：接线状态 → assets/models/ 下的整台模型（lab555/design/assemble_bench.py 生成，同名 .webp 为海报图）
 * steps：讲义各题（tools/pdf2page.py 的 LAB_PAGES 把讲义行与 id 对应）；settings 为仪器设置，variants 为分项
 * cameras：整台场景坐标（米，Y 向上）；top 是实验板正上方的俯视视角
 */
window.LAB_DATA = {
  models: 'assets/models/',
  defaultScene: 'mono-output',
  scenes: {
    'mono-output': 'bench-mono-output',        // 单稳态：CH1 → 2 脚（T2），CH2 → 3 脚（C）
    'mono-threshold': 'bench-mono-threshold',  // 单稳态：CH1 → 2 脚（T2），CH2 → 6 脚（T9）
    astable: 'bench-astable'                   // 无稳态：CH1 → 3 脚（C），CH2 → 6 脚（T9）
  },
  steps: [
    {id: 'p21', tag: '2.1', scene: 'mono-output', settings: [
      ['Especificação', 'T ≈ 200 µs, VCC = 5 V, C = 27 nF'],
      ['Entrada', 'diferenciador R1 = 1 kΩ, C1 = 10 nF']]},
    {id: 'p22', tag: '2.2', scene: 'astable', settings: [
      ['Especificação', 'f = 1 kHz, D = 0,8, C = 27 nF']]},
    {id: 'm31', tag: '3.1', scene: 'mono-output', settings: [
      ['Componentes', 'R1 1 kΩ (T2–T4), C1 10 nF (T1–T3), RA (T5–T6), C 27 nF (T9–T10)'],
      ['Jumper', 'T7–T8 (pino 6 ↔ pino 7)'],
      ['Medidor RLC', 'meça R1, RA, C e C1 antes de montar (3.1.1)']]},
    {id: 'm312', tag: '3.1.2', scene: 'mono-output', settings: [
      ['Fonte', 'E3631A, saída +6 V em 5,00 V: + → B (vermelho), − → E (preto)'],
      ['Gerador', '33500B quadrada, 2 kHz, nível baixo 0 V, alto 5 V, High Z; saída → A (amarelo), terra → D'],
      ['Ordem', 'ligue primeiro a saída da fonte, depois a do gerador']]},
    {id: 'm313', tag: '3.1.3', scene: 'mono-output',
     variants: [
       {scene: 'mono-output', label: 'CH2 → SAÍDA (pino 3)', note: 'ponta do CH2 em C'},
       {scene: 'mono-threshold', label: 'CH2 → THRESHOLD (pino 6)', note: 'ponta do CH2 em T9'}],
     settings: [
       ['Osciloscópio', 'CH1 → T2 (pino 2, TRIGGER); as duas garras de terra em T10'],
       ['Disparo', 'borda de descida do CH1; base de tempo 50 µs/div']]},
    {id: 'm314', tag: '3.1.4', scene: 'mono-output', settings: [
      ['Osciloscópio', 'largura do pulso positivo no CH2 (pino 3): cursores ou medida +Width']]},
    {id: 'm317', tag: '3.1.7', scene: 'mono-output', settings: [
      ['Gerador', 'reduza aos poucos a amplitude (Vpp) da onda quadrada; o resto igual']]},
    {id: 'm318', tag: '3.1.8', scene: 'mono-output', settings: [
      ['Gerador', 'varie o ciclo de trabalho da onda quadrada (ou use Pulse e varie a largura)']]},
    {id: 'a32', tag: '3.2', scene: 'astable', settings: [
      ['Remover', 'R1, C1, RA de 6,8 kΩ e o jumper T7–T8; desconecte o gerador'],
      ['Componentes', 'RA 33 kΩ (T5–T6), RB 11 kΩ (T7–T8), C 27 nF (T9–T10)'],
      ['Jumper', 'T3–T7 (pino 2 ↔ pino 6)'],
      ['Medidor RLC', 'meça C, RA e RB antes de montar (3.2.1)']]},
    {id: 'a322', tag: '3.2.2', scene: 'astable', settings: [
      ['Fonte', 'saída +6 V em 5,00 V: + → B, − → E'],
      ['Gerador', 'desconectado']]},
    {id: 'a323', tag: '3.2.3', scene: 'astable', settings: [
      ['Osciloscópio', 'CH1 → C (pino 3), CH2 → T9 (pino 6); as duas garras de terra em T10'],
      ['Disparo', 'borda de subida do CH1; base de tempo 200 µs/div']]},
    {id: 'a325', tag: '3.2.5', scene: 'astable', settings: [
      ['Osciloscópio', 'no CH1: tempo em nível alto T1 e em nível baixo T2']]}
  ],
  // aspect：这个视角按多宽的面板（宽/高）调的，面板更窄时自动拉远
  cameras: {
    home: {target: [0.050, 0.140, 0.030], orbit: [5, 56, 1.60], fov: 34, aspect: 1.35},
    top:  {target: [0.010, 0.030, 0.180], orbit: [0, 0.5, 0.30], fov: 31, aspect: 1.35}
  }
};
