import json, os

with open(r"C:\Users\vanta\Documents\gilad\che\data_clean.json", encoding="utf-8") as f:
    data_json = f.read()

with open(r"C:\Users\vanta\Documents\gilad\che\chart.min.js", encoding="utf-8") as f:
    chartjs = f.read()

with open(r"C:\Users\vanta\Documents\gilad\che\datalabels.min.js", encoding="utf-8") as f:
    datalabels = f.read()

html = """<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>CHE Toxicology Dashboard</title>
<script>""" + chartjs + """</script>
<script>""" + datalabels + """</script>
<script>Chart.register(ChartDataLabels);</script>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',Arial,sans-serif;background:#0f1117;color:#e0e0e0;min-height:100vh}
header{background:linear-gradient(135deg,#1a1f35,#0d3b6e);padding:18px 28px;border-bottom:2px solid #2a5298;display:flex;align-items:center;justify-content:space-between}
header h1{font-size:1.5rem;color:#7eb8f7;font-weight:700}
header span{font-size:.82rem;color:#8a9bc5}
.kpi-bar{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;padding:16px 28px;background:#13161f;border-bottom:1px solid #1e2740}
.kpi{background:#1a1f2e;border:1px solid #2a3560;border-radius:10px;padding:14px;text-align:center}
.kpi .val{font-size:1.9rem;font-weight:800;color:#7eb8f7;line-height:1}
.kpi .lbl{font-size:.75rem;color:#8a9bc5;margin-top:5px}
.kpi.red .val{color:#f87171}.kpi.yellow .val{color:#fbbf24}.kpi.green .val{color:#4ade80}
.filters{background:#13161f;padding:12px 28px;display:flex;gap:12px;align-items:center;flex-wrap:wrap;border-bottom:1px solid #1e2740}
.filters label{font-size:.8rem;color:#8a9bc5}
.filters select{background:#1e2740;color:#e0e0e0;border:1px solid #2a3560;border-radius:6px;padding:5px 9px;font-size:.8rem}
.filters button{background:#2a5298;color:#fff;border:none;border-radius:6px;padding:6px 14px;font-size:.8rem;cursor:pointer}
.filters button.reset{background:#374151}
.active-filters{display:flex;gap:6px;flex-wrap:wrap;align-items:center}
.chip{background:#2a3560;color:#7eb8f7;border:1px solid #4a7bd4;border-radius:20px;padding:3px 10px;font-size:.75rem;cursor:pointer;display:flex;align-items:center;gap:5px}
.chip:hover{background:#3a4a7a}
.chip .x{color:#f87171;font-weight:700}
.count{color:#8a9bc5;font-size:.78rem;margin-left:auto}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px;padding:16px 28px 0}
.grid3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px;padding:16px 28px 0}
.grid4{display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:16px;padding:16px 28px 0}
.card{background:#1a1f2e;border:1px solid #2a3560;border-radius:10px;padding:18px;transition:border-color .2s}
.card.active{border-color:#4a7bd4;box-shadow:0 0 0 1px #4a7bd450}
.card.wide{grid-column:1/-1}
.card h2{font-size:.85rem;color:#7eb8f7;font-weight:600;margin-bottom:12px;padding-bottom:7px;border-bottom:1px solid #2a3560;display:flex;align-items:center;justify-content:space-between}
canvas{cursor:pointer}
.gran-btns{display:flex;gap:4px}
.gran-btn{background:#1e2740;color:#8a9bc5;border:1px solid #2a3560;border-radius:5px;padding:3px 9px;font-size:.72rem;cursor:pointer;transition:all .15s}
.gran-btn:hover{background:#2a3560;color:#e0e0e0}
.gran-btn.on{background:#2a5298;color:#fff;border-color:#4a7bd4}
.time-controls{display:flex;align-items:center;gap:8px}
.series-sel{background:#1e2740;color:#e0e0e0;border:1px solid #2a3560;border-radius:5px;padding:3px 8px;font-size:.72rem;cursor:pointer}
footer{text-align:center;padding:14px;color:#4a5568;font-size:.73rem;border-top:1px solid #1e2740}
.bar-scroll{max-height:190px;overflow-y:auto;overflow-x:hidden}
.bar-inner{position:relative}
.pie-wrap{display:flex;align-items:center;gap:14px;height:160px}
.pie-leg{width:130px;flex-shrink:0;overflow:hidden}
.pie-leg-row{display:flex;align-items:center;gap:5px;margin-bottom:5px}
.pie-leg-swatch{width:10px;height:10px;border-radius:2px;flex-shrink:0}
.pie-leg-lbl{font-size:.71rem;color:#9ca3af;flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.pie-leg-cnt{font-size:.71rem;color:#7eb8f7;flex-shrink:0;margin-left:3px}
.pie-cvs{width:150px;height:150px;flex-shrink:0}
.tbl-wrap{padding:16px 28px 20px}
.tbl-card{background:#1a1f2e;border:1px solid #2a3560;border-radius:10px;padding:18px}
.tbl-card h2{font-size:.85rem;color:#7eb8f7;font-weight:600;margin-bottom:12px;padding-bottom:7px;border-bottom:1px solid #2a3560;display:flex;align-items:center;justify-content:space-between}
.tbl-note{font-size:.75rem;color:#6b7280;font-weight:400}
.tbl-scroll{overflow-x:auto;max-height:420px;overflow-y:auto}
table{width:100%;border-collapse:collapse;font-size:.78rem}
thead th{position:sticky;top:0;background:#13161f;color:#7eb8f7;text-align:left;padding:7px 10px;border-bottom:2px solid #2a3560;white-space:nowrap;cursor:pointer;user-select:none}
thead th:hover{color:#a8d4ff}
thead th.asc::after{content:' ▲';font-size:.65rem}
thead th.desc::after{content:' ▼';font-size:.65rem}
tbody tr{border-bottom:1px solid #1e2740;transition:background .1s}
tbody tr:hover{background:#1e2740}
tbody td{padding:5px 10px;color:#c9d1e0;white-space:nowrap}
td.act-cell{padding:3px 6px;white-space:nowrap}
.btn-edit{background:none;border:1px solid #2a3560;color:#7eb8f7;border-radius:4px;padding:2px 7px;font-size:.7rem;cursor:pointer}
.btn-edit:hover{background:#2a3560}
.btn-del{background:none;border:1px solid #3a2020;color:#f87171;border-radius:4px;padding:2px 7px;font-size:.7rem;cursor:pointer;margin-left:3px}
.btn-del:hover{background:#3a2020}
tr.is-new td{color:#a3e635}
.modal-bg{display:none;position:fixed;inset:0;background:rgba(0,0,0,.75);z-index:1000;align-items:flex-start;justify-content:center;padding-top:40px}
.modal-bg.open{display:flex}
.modal-box{background:#1a1f2e;border:1px solid #2a3560;border-radius:12px;padding:24px;width:600px;max-width:96vw;max-height:85vh;overflow-y:auto}
.modal-box h3{color:#7eb8f7;font-size:1rem;font-weight:700;margin-bottom:16px}
.form-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.form-field{display:flex;flex-direction:column;gap:4px}
.form-field.full{grid-column:1/-1}
.form-field label{font-size:.75rem;color:#8a9bc5}
.form-field input,.form-field select,.form-field textarea{background:#0f1117;color:#e0e0e0;border:1px solid #2a3560;border-radius:6px;padding:6px 9px;font-size:.8rem;font-family:inherit}
.form-field input:focus,.form-field select:focus{outline:none;border-color:#4a7bd4}
.modal-actions{display:flex;gap:8px;justify-content:flex-end;margin-top:18px;padding-top:12px;border-top:1px solid #2a3560}
.btn-cancel{background:#374151;color:#e0e0e0;border:none;border-radius:6px;padding:7px 16px;cursor:pointer;font-size:.82rem}
.btn-save{background:#2a5298;color:#fff;border:none;border-radius:6px;padding:7px 16px;cursor:pointer;font-size:.82rem;font-weight:600}
.btn-add-row{background:#1e3a20;color:#4ade80;border:1px solid #2d5230;border-radius:6px;padding:4px 12px;font-size:.75rem;cursor:pointer}
.btn-add-row:hover{background:#2d5230}
tbody td.num{text-align:right;color:#9ca3af}
</style>
</head>
<body>
<header>
  <h1>CHE Toxicology Dashboard</h1>
  <span>Poison Control Center &mdash; Clinical Monitoring &nbsp;|&nbsp; v1.0</span>
</header>
<div class="kpi-bar">
  <div class="kpi"><div class="val" id="k1">-</div><div class="lbl">Total Cases</div></div>
  <div class="kpi red"><div class="val" id="k2">-</div><div class="lbl">Suicide</div></div>
  <div class="kpi yellow"><div class="val" id="k3">-</div><div class="lbl">ICU</div></div>
  <div class="kpi red"><div class="val" id="k4">-</div><div class="lbl">Deaths</div></div>
  <div class="kpi green"><div class="val" id="k5">-</div><div class="lbl">Hospitals</div></div>
</div>
<div class="filters">
  <label>Year from:</label><select id="yFrom"></select>
  <label>to:</label><select id="yTo"></select>
  <label>Hospital:</label><select id="fHosp"><option value="">All</option></select>
  <label>Sex:</label>
  <select id="fSex"><option value="">All</option><option value="MALE">Male</option><option value="FEMALE">Female</option></select>
  <label>Reason:</label>
  <select id="fReason" onchange="cf.reason=this.value||null;render()">
    <option value="">All</option>
    <option value="SUICIDE">Suicide</option>
    <option value="SUICIDAL ATTEMPT">Suicidal Attempt</option>
    <option value="ACCIDENTAL">Accidental</option>
    <option value="DRUG ABUSE">Drug Abuse</option>
    <option value="IATROGENIC">Iatrogenic</option>
  </select>
  <label>Admission:</label>
  <select id="fAdm" onchange="cf.admission=this.value||null;render()">
    <option value="">All</option>
    <option value="ICU">ICU</option>
    <option value="WARD">Ward</option>
    <option value="DISCHARGE">Discharge</option>
    <option value="OBSERVATION">Observation</option>
    <option value="NO ADMISSION">No Admission</option>
    <option value="DEATH">Death</option>
  </select>
  <button onclick="applyF()">Apply</button>
  <button class="reset" onclick="resetAll()">Reset All</button>
  <span class="count" id="cnt"></span>
  <div class="active-filters" id="chips"></div>
</div>

<!-- Case Trend -->
<div class="grid">
  <div class="card wide"><h2>Case Trend<div class="time-controls"><select class="series-sel" id="seriesSel" onchange="setTimeSeries(this.value)"><option value="">No breakdown</option><option value="institution">Hospital</option><option value="toxinType">Toxin Type</option><option value="sex">Sex</option><option value="admission">Admission</option><option value="reason">Reason</option></select><div class="gran-btns"><button class="gran-btn on" id="gb-month" onclick="setGran('month')">Monthly</button><button class="gran-btn" id="gb-quarter" onclick="setGran('quarter')">Quarterly</button><button class="gran-btn" id="gb-year" onclick="setGran('year')">Yearly</button></div></div></h2><div style="height:190px"><canvas id="cTime"></canvas></div></div>
</div>

<!-- Row A (4-col): Hospitals | Toxin Types | Reason | Admission -->
<div class="grid4">
  <div class="card" id="card-hosp"><h2>Hospitals</h2><div class="bar-scroll"><div class="bar-inner"><canvas id="cHosp"></canvas></div></div></div>
  <div class="card" id="card-tox"><h2>Toxin Types</h2><div class="bar-scroll"><div class="bar-inner"><canvas id="cTox"></canvas></div></div></div>
  <div class="card" id="card-reason"><h2>Reason for Poisoning</h2><div class="pie-wrap"><div id="leg-cReason" class="pie-leg"></div><div class="pie-cvs"><canvas id="cReason"></canvas></div></div></div>
  <div class="card" id="card-adm"><h2>Admission Outcome</h2><div class="pie-wrap"><div id="leg-cAdm" class="pie-leg"></div><div class="pie-cvs"><canvas id="cAdm"></canvas></div></div></div>
</div>

<!-- Row B (4-col): Sex | Age | Initial Call | Tox Bedside -->
<div class="grid4">
  <div class="card" id="card-sex"><h2>Sex</h2><div class="pie-wrap"><div id="leg-cSex" class="pie-leg"></div><div class="pie-cvs"><canvas id="cSex"></canvas></div></div></div>
  <div class="card" id="card-age"><h2>Age Distribution</h2><div style="height:190px"><canvas id="cAge"></canvas></div></div>
  <div class="card" id="card-init"><h2>Initial Call Type</h2><div class="pie-wrap"><div id="leg-cInit" class="pie-leg"></div><div class="pie-cvs"><canvas id="cInit"></canvas></div></div></div>
  <div class="card" id="card-bedside"><h2>Toxicology Bedside</h2><div class="pie-wrap"><div id="leg-cBedside" class="pie-leg"></div><div class="pie-cvs"><canvas id="cBedside"></canvas></div></div></div>
</div>

<!-- Row C (3-col): Antidote | Clinical Manifestations | Other Treatment -->
<div class="grid3" style="padding-bottom:16px">
  <div class="card" id="card-antid"><h2>Antidote Given</h2><div class="bar-scroll"><div class="bar-inner"><canvas id="cAntid"></canvas></div></div></div>
  <div class="card" id="card-clin"><h2>Clinical Manifestations</h2><div class="bar-scroll"><div class="bar-inner"><canvas id="cClin"></canvas></div></div></div>
  <div class="card" id="card-othertx"><h2>Other Treatment Received</h2><div class="bar-scroll"><div class="bar-inner"><canvas id="cOtherTx"></canvas></div></div></div>
</div>

<!-- Add/Edit Modal -->
<div id="rowModal" class="modal-bg" onclick="if(event.target===this)closeModal()">
  <div class="modal-box">
    <h3 id="modalTitle">Add Row</h3>
    <div class="form-grid">
      <div class="form-field"><label>Date</label><input type="date" id="fld-date"></div>
      <div class="form-field"><label>Hospital</label><select id="fld-institution"><option value="">Select…</option></select></div>
      <div class="form-field"><label>Sex</label><select id="fld-sex"><option value="">Select…</option><option value="MALE">Male</option><option value="FEMALE">Female</option></select></div>
      <div class="form-field"><label>Age</label><input type="number" id="fld-age" min="0" max="120" placeholder="0–120"></div>
      <div class="form-field full"><label>Toxin Type</label><input type="text" id="fld-toxinType" placeholder="e.g. MEDICATIONS"></div>
      <div class="form-field"><label>Reason</label><select id="fld-reason"><option value="">Select…</option><option value="SUICIDE">Suicide</option><option value="SUICIDAL ATTEMPT">Suicidal Attempt</option><option value="ACCIDENTAL">Accidental</option><option value="DRUG ABUSE">Drug Abuse</option><option value="IATROGENIC">Iatrogenic</option><option value="OTHER">Other</option></select></div>
      <div class="form-field"><label>Initial Call</label><select id="fld-initialCall"><option value="">Select…</option><option value="ADULT ER">Adult ER</option><option value="PEM">PEM</option><option value="WARD">Ward</option><option value="ICU">ICU</option><option value="OTHER">Other</option></select></div>
      <div class="form-field full"><label>Clinical Manifestation</label><input type="text" id="fld-clinicalMan" placeholder="e.g. ASYMPTOMATIC"></div>
      <div class="form-field"><label>Antidote</label><input type="text" id="fld-antidote" placeholder="e.g. NALOXONE or NONE"></div>
      <div class="form-field"><label>Other Treatment</label><input type="text" id="fld-otherTreatment" placeholder="e.g. OBSERVATION"></div>
      <div class="form-field"><label>Tox Bedside</label><select id="fld-toxBedside"><option value="">Select…</option><option value="NO">No</option><option value="YES">Yes</option><option value="WARD">Ward</option><option value="ICU">ICU</option></select></div>
      <div class="form-field"><label>Admission</label><select id="fld-admission"><option value="">Select…</option><option value="DISCHARGE">Discharge</option><option value="WARD">Ward</option><option value="ICU">ICU</option><option value="NO ADMISSION">No Admission</option><option value="OBSERVATION">Observation</option><option value="DEATH">Death</option></select></div>
    </div>
    <div class="modal-actions">
      <button class="btn-cancel" onclick="closeModal()">Cancel</button>
      <button class="btn-save" onclick="saveRow()">Save</button>
    </div>
  </div>
</div>

<div class="tbl-wrap">
  <div class="tbl-card">
    <h2>Row Data <span class="tbl-note" id="tblNote"></span><button class="btn-add-row" onclick="openAddModal()">+ Add Row</button></h2>
    <div class="tbl-scroll">
      <table id="dataTable">
        <thead>
          <tr>
            <th style="cursor:default"></th>
            <th onclick="sortTable('date')">Date</th>
            <th onclick="sortTable('institution')">Hospital</th>
            <th onclick="sortTable('sex')">Sex</th>
            <th onclick="sortTable('age')">Age</th>
            <th onclick="sortTable('toxinType')">Toxin Type</th>
            <th onclick="sortTable('reason')">Reason</th>
            <th onclick="sortTable('clinicalMan')">Clinical Manifestation</th>
            <th onclick="sortTable('antidote')">Antidote</th>
            <th onclick="sortTable('otherTreatment')">Other Treatment</th>
            <th onclick="sortTable('toxBedside')">Tox Bedside</th>
            <th onclick="sortTable('admission')">Admission</th>
            <th onclick="sortTable('initialCall')">Initial Call</th>
          </tr>
        </thead>
        <tbody id="tblBody"></tbody>
      </table>
    </div>
  </div>
</div>

<footer>CHE Dashboard &bull; DATABASE TOX CHE NEW.xlsx &bull; Click a chart to filter</footer>

<script>
const D=""" + data_json + """;

const COLORS=['#4a7bd4','#f87171','#4ade80','#fbbf24','#c084fc','#38bdf8','#fb923c','#a3e635','#f472b6','#34d399','#e879f9','#facc15','#60a5fa'];
const REASON_HE={'SUICIDE':'Suicide','SUICIDAL ATTEMPT':'Suicidal Attempt','ACCIDENTAL':'Accidental','DRUG ABUSE':'Drug Abuse','IATROGENIC':'Iatrogenic','OTHER':'Other'};
const ADM_HE={'DISCHARGE':'Discharge','WARD':'Ward','ICU':'ICU','NO ADMISSION':'No Admission','DEATH':'Death','OBSERVATION':'Observation'};
const SEX_HE={'MALE':'Male','FEMALE':'Female'};
const DIM_NAME={
  institution:'Hospital',toxinType:'Toxin Type',reason:'Reason',admission:'Admission',sex:'Sex',
  initialCall:'Initial Call',ageRange:'Age Range',clinicalMan:'Clinical Manifestation',
  antidote:'Antidote',toxBedside:'Tox Bedside',otherTreatment:'Treatment'
};

const cf={
  institution:null,toxinType:null,reason:null,admission:null,sex:null,
  initialCall:null,ageRange:null,clinicalMan:null,antidote:null,toxBedside:null,otherTreatment:null
};
let timeGran='month';
let timeSeries=null;

function setGran(g){
  timeGran=g;
  ['month','quarter','year'].forEach(x=>{
    document.getElementById('gb-'+x).classList.toggle('on',x===g);
  });
  renderTime(getFiltered());
}

function setTimeSeries(v){
  timeSeries=v||null;
  renderTime(getFiltered());
}
const charts={};

function countBy(arr,k){
  const c={};
  arr.forEach(r=>{const v=r[k]||'?';c[v]=(c[v]||0)+1;});
  return Object.entries(c).sort((a,b)=>b[1]-a[1]);
}

function mkChart(id, type, rawLabels, displayLabels, vals, dim, extra){
  const ctx=document.getElementById(id);
  if(!ctx) return;
  if(charts[id]) charts[id].destroy();

  const isLine = type==='line';
  const isBar  = type==='bar';
  const sel    = dim ? cf[dim] : null;
  const isHBar = isBar && extra && extra.indexAxis==='y';

  // Size inner div for scrollable horizontal bars
  if(isHBar && ctx.parentElement.classList.contains('bar-inner')){
    const h = Math.max(rawLabels.length * 30, 60);
    ctx.parentElement.style.height = h + 'px';
  }

  const bg = rawLabels.map((l,i)=>{
    if(!dim || sel===null) return isLine ? 'rgba(74,123,212,0.1)' : COLORS[i%COLORS.length];
    return sel===l ? COLORS[i%COLORS.length] : 'rgba(255,255,255,0.07)';
  });
  const bd = rawLabels.map((l,i)=>{
    if(isLine) return '#4a7bd4';
    if(!dim || sel===null) return COLORS[i%COLORS.length];
    return sel===l ? '#fff' : 'rgba(255,255,255,0.15)';
  });

  const opts = {
    responsive:true, maintainAspectRatio:false,
    onClick:(e,els)=>{
      if(!dim || !els.length) return;
      const raw = rawLabels[els[0].index];
      cf[dim] = cf[dim]===raw ? null : raw;
      render();
    },
    plugins:{
      legend:{display:false},
      tooltip:{
        backgroundColor:'#1e2740',titleColor:'#e0e0e0',bodyColor:'#9ca3af',borderColor:'#2a3560',borderWidth:1,
        callbacks: type==='doughnut' ? {
          label:(ctx)=>{
            const total=ctx.dataset.data.reduce((a,b)=>a+b,0);
            const pct=(ctx.parsed/total*100).toFixed(1);
            return ' '+ctx.label+': '+ctx.parsed.toLocaleString()+' ('+pct+'%)';
          }
        } : {}
      },
      datalabels: isHBar ? {
        anchor:'end', align:'right',
        color:'#9ca3af', font:{size:10},
        formatter:v=>v.toLocaleString(),
        clip:false
      } : {display:false}
    },
    scales: isHBar ? {
      x:{display:false, grid:{display:false}},
      y:{display:true, grid:{display:false}, ticks:{color:'#9ca3af',font:{size:10},padding:4}}
    } : (isBar||isLine) ? {
      x:{ticks:{color:'#6b7280',font:{size:9}},grid:{color:'#1e2740'}},
      y:{ticks:{color:'#6b7280',font:{size:9}},grid:{color:'#1e2740'}}
    } : {},
    layout: isHBar ? {padding:{right:50}} : {}
  };
  if(extra){
    const {plugins:_p, ...rest}=extra;
    Object.assign(opts, rest);
  }

  charts[id] = new Chart(ctx, {
    type,
    data:{labels:displayLabels, datasets:[{
      data:vals, backgroundColor:bg, borderColor:bd,
      borderWidth:isLine?2:1, fill:isLine, tension:0.4,
      pointRadius:isLine?2:0
    }]}
    ,options:opts
  });

  // HTML legend for doughnuts
  if(type==='doughnut'){
    const legEl=document.getElementById('leg-'+id);
    if(legEl){
      legEl.innerHTML=displayLabels.slice(0,6).map((lbl,i)=>{
        const color=bg[i]||COLORS[i%COLORS.length];
        const cnt=(vals[i]||0).toLocaleString();
        return `<div class="pie-leg-row"><span class="pie-leg-swatch" style="background:${color}"></span><span class="pie-leg-lbl" title="${lbl}">${lbl}</span><span class="pie-leg-cnt">${cnt}</span></div>`;
      }).join('');
    }
  }

  const cardMap={
    cHosp:'hosp',cTox:'tox',cReason:'reason',cAdm:'adm',cSex:'sex',
    cInit:'init',cBedside:'bedside',cAge:'age',cClin:'clin',cAntid:'antid',cOtherTx:'othertx'
  };
  const cardId = cardMap[id];
  const card = cardId && document.getElementById('card-'+cardId);
  if(card) card.classList.toggle('active', dim && cf[dim]!==null);
}

// ── Overlay: user edits/additions stored in localStorage ──────────────────
let overlay={adds:[],edits:{},deleted:[]};
try{overlay=JSON.parse(localStorage.getItem('che_overlay')||'{"adds":[],"edits":{},"deleted":[]}')}catch(e){}
if(!overlay.deleted) overlay.deleted=[];

function saveOverlay(){localStorage.setItem('che_overlay',JSON.stringify(overlay));}

function calcAgeRange(age){
  const a=parseInt(age); if(isNaN(a)||a<0) return null;
  if(a<2)return'0-1';if(a<5)return'2-4';if(a<10)return'5-9';
  if(a<18)return'10-17';if(a<25)return'18-24';if(a<35)return'25-34';
  if(a<45)return'35-44';if(a<55)return'45-54';if(a<65)return'55-64';
  if(a<75)return'65-74';return'75+';
}

function parseDateStr(s){
  const m=s&&s.match(/(\d{4})-(\d{2})-(\d{2})/);
  if(!m)return{date:s||'',ym:null,year:null};
  return{date:s,ym:{y:+m[1],m:+m[2]},year:+m[1]};
}

function getAllData(){
  const del=new Set(overlay.deleted||[]);
  const base=D.filter((_,i)=>!del.has(i)).map((r,i)=>{
    const e=overlay.edits[i];
    return e?{...r,...e,_type:'base',_idx:i}:{...r,_type:'base',_idx:i};
  });
  const adds=overlay.adds.map((r,i)=>({...r,_type:'add',_idx:i}));
  return[...base,...adds];
}

// ── Modal ──────────────────────────────────────────────────────────────────
let _editTarget=null; // null=new, {type,idx}=edit

function openAddModal(){
  _editTarget=null;
  document.getElementById('modalTitle').textContent='Add Row';
  const FIELDS=['date','institution','sex','age','toxinType','reason','initialCall','clinicalMan','antidote','otherTreatment','toxBedside','admission'];
  FIELDS.forEach(f=>{const el=document.getElementById('fld-'+f);if(el)el.value='';});
  document.getElementById('rowModal').classList.add('open');
}

function openEditModal(type,idx){
  const r=type==='base'?(overlay.edits[idx]?{...D[idx],...overlay.edits[idx]}:D[idx]):overlay.adds[idx];
  _editTarget={type,idx};
  document.getElementById('modalTitle').textContent='Edit Row';
  const s=(f)=>{const el=document.getElementById('fld-'+f);if(el)el.value=r[f]||'';};
  ['date','institution','sex','age','toxinType','reason','initialCall','clinicalMan','antidote','otherTreatment','toxBedside','admission'].forEach(s);
  document.getElementById('rowModal').classList.add('open');
}

function closeModal(){document.getElementById('rowModal').classList.remove('open');}

function saveRow(){
  const fv=f=>(document.getElementById('fld-'+f)||{}).value||'';
  const di=parseDateStr(fv('date'));
  const ageStr=fv('age');
  const rec={
    ...di,
    sex:fv('sex')||'OTHER',
    institution:fv('institution')||'OTHER',
    age:ageStr,
    ageRange:calcAgeRange(ageStr),
    toxinType:fv('toxinType').toUpperCase()||'OTHER',
    reason:fv('reason')||'OTHER',
    clinicalMan:fv('clinicalMan').toUpperCase()||'UNKNOWN',
    antidote:fv('antidote').toUpperCase()||'NONE',
    otherTreatment:fv('otherTreatment').toUpperCase()||'NONE',
    toxBedside:fv('toxBedside')||'UNKNOWN',
    admission:fv('admission')||'OTHER',
    initialCall:fv('initialCall')||'OTHER',
  };
  if(!_editTarget){
    overlay.adds.push(rec);
  } else if(_editTarget.type==='base'){
    overlay.edits[_editTarget.idx]=rec;
  } else {
    overlay.adds[_editTarget.idx]=rec;
  }
  saveOverlay();
  closeModal();
  render();
}

function deleteRow(type,idx){
  if(!confirm('Delete this row?')) return;
  if(type==='base'){overlay.deleted.push(idx);}
  else{overlay.adds.splice(idx,1);}
  saveOverlay();
  render();
}

const years=[...new Set(D.map(r=>r.year))].sort();
const hosps=[...new Set(D.map(r=>r.institution))].filter(h=>h&&h!=='OTHER').sort();
const yFromEl=document.getElementById('yFrom');
const yToEl=document.getElementById('yTo');
years.forEach(y=>{yFromEl.add(new Option(y,y));yToEl.add(new Option(y,y));});
yFromEl.value=Math.min(...years);
yToEl.value=Math.max(...years);
const hospEl=document.getElementById('fHosp');
hosps.forEach(h=>hospEl.add(new Option(h,h)));
// Populate hospital select in modal
const modalHospEl=document.getElementById('fld-institution');
hosps.forEach(h=>modalHospEl.add(new Option(h,h)));


function syncFilterDropdowns(){
  const v=val=>val||'';
  document.getElementById('fReason').value=v(cf.reason);
  document.getElementById('fAdm').value=v(cf.admission);
}

function getFiltered(){
  const yf=+yFromEl.value, yt=+yToEl.value;
  const h=hospEl.value, s=document.getElementById('fSex').value;
  return getAllData().filter(r=>
    r.year>=yf && r.year<=yt &&
    (!h || r.institution===h) &&
    (!s || r.sex===s) &&
    (cf.institution===null   || r.institution===cf.institution) &&
    (cf.toxinType===null     || r.toxinType===cf.toxinType) &&
    (cf.reason===null        || r.reason===cf.reason) &&
    (cf.admission===null     || r.admission===cf.admission) &&
    (cf.sex===null           || r.sex===cf.sex) &&
    (cf.initialCall===null   || r.initialCall===cf.initialCall) &&
    (cf.ageRange===null      || r.ageRange===cf.ageRange) &&
    (cf.clinicalMan===null   || r.clinicalMan===cf.clinicalMan) &&
    (cf.antidote===null      || r.antidote===cf.antidote) &&
    (cf.toxBedside===null    || r.toxBedside===cf.toxBedside) &&
    (cf.otherTreatment===null|| r.otherTreatment===cf.otherTreatment)
  );
}

function updateChips(){
  const el=document.getElementById('chips');
  el.innerHTML='';
  Object.entries(cf).forEach(([dim,val])=>{
    if(val===null) return;
    const chip=document.createElement('div');
    chip.className='chip';
    chip.innerHTML=DIM_NAME[dim]+': <strong>'+val+'</strong> <span class="x">&#x2715;</span>';
    chip.onclick=()=>{cf[dim]=null; render();};
    el.appendChild(chip);
  });
}

const AGE_ORDER=['0-1','2-4','5-9','10-17','18-24','25-34','35-44','45-54','55-64','65-74','75+'];

const DISP_LABEL={
  reason:v=>REASON_HE[v]||v,
  admission:v=>ADM_HE[v]||v,
  sex:v=>SEX_HE[v]||v,
  institution:v=>v,
  toxinType:v=>v,
  initialCall:v=>v,
  ageRange:v=>v,
  clinicalMan:v=>v,
  antidote:v=>v,
  toxBedside:v=>v,
  otherTreatment:v=>v
};

function timeKey(r){
  if(!r.ym) return null;
  if(timeGran==='month')   return r.ym.y+'-'+String(r.ym.m).padStart(2,'0');
  if(timeGran==='quarter') return r.ym.y+'-Q'+Math.ceil(r.ym.m/3);
  return String(r.ym.y);
}

function renderTime(d){
  const ctx=document.getElementById('cTime');
  if(!ctx) return;
  if(charts['cTime']) charts['cTime'].destroy();

  if(!timeSeries){
    const agg={};
    d.forEach(r=>{const k=timeKey(r);if(k)agg[k]=(agg[k]||0)+1;});
    const keys=Object.keys(agg).sort();
    charts['cTime']=new Chart(ctx,{
      type:'line',
      data:{labels:keys,datasets:[{label:'Cases',data:keys.map(k=>agg[k]),
        backgroundColor:'rgba(74,123,212,0.1)',borderColor:'#4a7bd4',
        borderWidth:2,fill:true,tension:0.4,pointRadius:2}]},
      options:{responsive:true,maintainAspectRatio:false,
        plugins:{legend:{display:false},tooltip:{backgroundColor:'#1e2740',titleColor:'#e0e0e0',bodyColor:'#9ca3af',borderColor:'#2a3560',borderWidth:1}},
        scales:{x:{ticks:{color:'#6b7280',font:{size:9}},grid:{color:'#1e2740'}},y:{ticks:{color:'#6b7280',font:{size:9}},grid:{color:'#1e2740'}}}}
    });
    return;
  }

  const valCount={};
  d.forEach(r=>{const v=r[timeSeries];if(v&&v!=='OTHER'&&v!=='?')valCount[v]=(valCount[v]||0)+1;});
  const topVals=Object.entries(valCount).sort((a,b)=>b[1]-a[1]).slice(0,7).map(e=>e[0]);

  const allKeys=new Set();
  d.forEach(r=>{const k=timeKey(r);if(k)allKeys.add(k);});
  const keys=[...allKeys].sort();

  const seriesData={};
  topVals.forEach(v=>seriesData[v]={});
  d.forEach(r=>{
    const k=timeKey(r);
    const v=r[timeSeries];
    if(!k||!v||!seriesData[v]) return;
    seriesData[v][k]=(seriesData[v][k]||0)+1;
  });

  const dispFn=DISP_LABEL[timeSeries]||(v=>v);
  const datasets=topVals.map((v,i)=>({
    label:dispFn(v),
    data:keys.map(k=>seriesData[v][k]||0),
    borderColor:COLORS[i%COLORS.length],
    backgroundColor:COLORS[i%COLORS.length]+'22',
    borderWidth:2,fill:false,tension:0.4,pointRadius:2
  }));

  charts['cTime']=new Chart(ctx,{
    type:'line',
    data:{labels:keys,datasets},
    options:{responsive:true,maintainAspectRatio:false,
      plugins:{
        legend:{display:true,position:'bottom',labels:{color:'#9ca3af',font:{size:10},boxWidth:12,padding:8}},
        tooltip:{backgroundColor:'#1e2740',titleColor:'#e0e0e0',bodyColor:'#9ca3af',borderColor:'#2a3560',borderWidth:1,mode:'index',intersect:false}
      },
      scales:{x:{ticks:{color:'#6b7280',font:{size:9}},grid:{color:'#1e2740'}},y:{ticks:{color:'#6b7280',font:{size:9}},grid:{color:'#1e2740'}}}}
  });
}

function render(){
  syncFilterDropdowns();
  const d = getFiltered();
  document.getElementById('cnt').textContent = d.length.toLocaleString()+' cases';
  document.getElementById('k1').textContent = d.length.toLocaleString();
  document.getElementById('k2').textContent = d.filter(r=>r.reason==='SUICIDE'||r.reason==='SUICIDAL ATTEMPT').length.toLocaleString();
  document.getElementById('k3').textContent = d.filter(r=>r.admission==='ICU').length.toLocaleString();
  document.getElementById('k4').textContent = d.filter(r=>r.admission==='DEATH').length.toLocaleString();
  document.getElementById('k5').textContent = new Set(d.map(r=>r.institution).filter(x=>x&&x!=='OTHER')).size;
  updateChips();

  renderTime(d);

  // Hospitals
  const hd=countBy(d,'institution').filter(([k])=>k!=='OTHER').slice(0,12);
  mkChart('cHosp','bar',hd.map(e=>e[0]),hd.map(e=>e[0]),hd.map(e=>e[1]),'institution',{indexAxis:'y',plugins:{legend:{display:false},tooltip:{backgroundColor:'#1e2740',titleColor:'#e0e0e0',bodyColor:'#9ca3af',borderColor:'#2a3560',borderWidth:1}}});

  // Toxin types (horizontal bar)
  const td=countBy(d,'toxinType').filter(([k])=>k&&k.trim()&&k!=='?').slice(0,10);
  mkChart('cTox','bar',td.map(e=>e[0]),td.map(e=>e[0]),td.map(e=>e[1]),'toxinType',{indexAxis:'y',plugins:{legend:{display:false},tooltip:{backgroundColor:'#1e2740',titleColor:'#e0e0e0',bodyColor:'#9ca3af',borderColor:'#2a3560',borderWidth:1}}});

  // Reason (top 6)
  const rd=countBy(d,'reason').filter(([k])=>k!=='OTHER'&&k!=='?').slice(0,6);
  mkChart('cReason','doughnut',rd.map(e=>e[0]),rd.map(e=>REASON_HE[e[0]]||e[0]),rd.map(e=>e[1]),'reason',null);

  // Admission (top 6)
  const ad=countBy(d,'admission').filter(([k])=>k!=='OTHER'&&k!=='?').slice(0,6);
  mkChart('cAdm','doughnut',ad.map(e=>e[0]),ad.map(e=>ADM_HE[e[0]]||e[0]),ad.map(e=>e[1]),'admission',null);

  // Sex (top 6)
  const sd=countBy(d,'sex').filter(([k])=>k==='MALE'||k==='FEMALE').slice(0,6);
  mkChart('cSex','doughnut',sd.map(e=>e[0]),sd.map(e=>SEX_HE[e[0]]||e[0]),sd.map(e=>e[1]),'sex',null);

  // Initial Call (top 6)
  const icd=countBy(d,'initialCall').filter(([k])=>k&&k!=='?').slice(0,6);
  mkChart('cInit','doughnut',icd.map(e=>e[0]),icd.map(e=>e[0]),icd.map(e=>e[1]),'initialCall',null);

  // Tox Bedside (top 6)
  const tbd=countBy(d,'toxBedside').filter(([k])=>k&&k!=='UNKNOWN'&&k!=='?').slice(0,6);
  mkChart('cBedside','doughnut',tbd.map(e=>e[0]),tbd.map(e=>e[0]),tbd.map(e=>e[1]),'toxBedside',null);

  // Age distribution — sorted by logical age order
  const ageCounts={};
  d.forEach(r=>{if(r.ageRange)ageCounts[r.ageRange]=(ageCounts[r.ageRange]||0)+1;});
  const ageKeys=AGE_ORDER.filter(k=>ageCounts[k]);
  const ageVals=ageKeys.map(k=>ageCounts[k]);
  mkChart('cAge','bar',ageKeys,ageKeys,ageVals,'ageRange',{plugins:{legend:{display:false},tooltip:{backgroundColor:'#1e2740',titleColor:'#e0e0e0',bodyColor:'#9ca3af',borderColor:'#2a3560',borderWidth:1}}});

  // Clinical Manifestations (top 12, horizontal bar)
  const cld=countBy(d,'clinicalMan').filter(([k])=>k&&k!=='UNKNOWN'&&k!=='?').slice(0,12);
  mkChart('cClin','bar',cld.map(e=>e[0]),cld.map(e=>e[0]),cld.map(e=>e[1]),'clinicalMan',{indexAxis:'y',plugins:{legend:{display:false},tooltip:{backgroundColor:'#1e2740',titleColor:'#e0e0e0',bodyColor:'#9ca3af',borderColor:'#2a3560',borderWidth:1}}});

  // Antidote (top 10, horizontal bar — NONE first to show proportion)
  const antd=countBy(d,'antidote').filter(([k])=>k&&k!=='?').slice(0,10);
  mkChart('cAntid','bar',antd.map(e=>e[0]),antd.map(e=>e[0]),antd.map(e=>e[1]),'antidote',{indexAxis:'y',plugins:{legend:{display:false},tooltip:{backgroundColor:'#1e2740',titleColor:'#e0e0e0',bodyColor:'#9ca3af',borderColor:'#2a3560',borderWidth:1}}});

  // Other Treatment (top 8, horizontal bar)
  const otd=countBy(d,'otherTreatment').filter(([k])=>k&&k!=='?').slice(0,8);
  mkChart('cOtherTx','bar',otd.map(e=>e[0]),otd.map(e=>e[0]),otd.map(e=>e[1]),'otherTreatment',{indexAxis:'y',plugins:{legend:{display:false},tooltip:{backgroundColor:'#1e2740',titleColor:'#e0e0e0',bodyColor:'#9ca3af',borderColor:'#2a3560',borderWidth:1}}});

  renderTable(d);
}

let tblSortCol='date', tblSortDir=-1;
let tblData=[];

function sortTable(col){
  if(tblSortCol===col) tblSortDir*=-1;
  else{tblSortCol=col;tblSortDir=1;}
  // Update header classes
  document.querySelectorAll('#dataTable thead th').forEach(th=>{
    th.classList.remove('asc','desc');
    if(th.getAttribute('onclick')==="sortTable('"+col+"')")
      th.classList.add(tblSortDir===1?'asc':'desc');
  });
  const sorted=[...tblData].sort((a,b)=>{
    const av=a[col]||'', bv=b[col]||'';
    // Numeric sort for age
    if(col==='age') return (parseFloat(av)||0-parseFloat(bv)||0)*tblSortDir;
    return av.localeCompare(bv)*tblSortDir;
  });
  fillTableBody(sorted);
}

function fillTableBody(rows){
  const MAX=500;
  const body=document.getElementById('tblBody');
  const frag=document.createDocumentFragment();
  rows.slice(0,MAX).forEach(r=>{
    const tr=document.createElement('tr');
    if(r._type==='add') tr.className='is-new';
    // Action cell
    const actTd=document.createElement('td');
    actTd.className='act-cell';
    const eBtn=document.createElement('button');
    eBtn.className='btn-edit'; eBtn.textContent='✎';
    eBtn.onclick=()=>openEditModal(r._type,r._idx);
    actTd.appendChild(eBtn);
    const dBtn=document.createElement('button');
    dBtn.className='btn-del'; dBtn.textContent='✕';
    dBtn.onclick=()=>deleteRow(r._type,r._idx);
    actTd.appendChild(dBtn);
    tr.appendChild(actTd);
    const cells=[
      r.date||'',
      r.institution||'',
      SEX_HE[r.sex]||r.sex||'',
      r.age||'',
      r.toxinType||'',
      REASON_HE[r.reason]||r.reason||'',
      r.clinicalMan||'',
      r.antidote||'',
      r.otherTreatment||'',
      r.toxBedside||'',
      ADM_HE[r.admission]||r.admission||'',
      r.initialCall||''
    ];
    cells.forEach((c,i)=>{
      const td=document.createElement('td');
      if(i===4 && c.length>30){td.textContent=c.slice(0,30)+'…';td.title=c;}
      else if(i===6 && c.length>25){td.textContent=c.slice(0,25)+'…';td.title=c;}
      else td.textContent=c;
      if(i===3) td.className='num';
      tr.appendChild(td);
    });
    frag.appendChild(tr);
  });
  body.innerHTML='';
  body.appendChild(frag);
}

function renderTable(d){
  tblData=d;
  // Sync header sort indicators
  document.querySelectorAll('#dataTable thead th').forEach(th=>{
    th.classList.remove('asc','desc');
    if(tblSortCol && th.getAttribute('onclick')==="sortTable('"+tblSortCol+"')")
      th.classList.add(tblSortDir===1?'asc':'desc');
  });
  const MAX=500;
  const note=document.getElementById('tblNote');
  note.textContent=d.length>MAX
    ? 'showing first '+MAX.toLocaleString()+' of '+d.length.toLocaleString()+' records'
    : d.length.toLocaleString()+' records';
  // Re-apply current sort if set
  if(tblSortCol){
    const sorted=[...d].sort((a,b)=>{
      const av=a[tblSortCol]||'', bv=b[tblSortCol]||'';
      if(tblSortCol==='age') return (parseFloat(av)||0-parseFloat(bv)||0)*tblSortDir;
      return av.localeCompare(bv)*tblSortDir;
    });
    fillTableBody(sorted);
  } else {
    fillTableBody(d);
  }
}

function applyF(){ render(); }
function resetAll(){
  yFromEl.value=Math.min(...years); yToEl.value=Math.max(...years);
  document.getElementById('fHosp').value=''; document.getElementById('fSex').value='';
  Object.keys(cf).forEach(k=>cf[k]=null);
  render();
}

render();
</script>
</body>
</html>"""

with open(r"C:\Users\vanta\Documents\gilad\che\index.html","w",encoding="utf-8") as f:
    f.write(html)

size=os.path.getsize(r"C:\Users\vanta\Documents\gilad\che\index.html")
first3=open(r"C:\Users\vanta\Documents\gilad\che\index.html","rb").read(3)
print(f"Written {size/1024/1024:.1f}MB, first bytes={list(first3)}")
