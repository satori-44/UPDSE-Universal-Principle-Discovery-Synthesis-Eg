import { useEffect, useState, type FormEvent } from 'react'
import { Activity, BookOpen, BrainCircuit, Database, FlaskConical, Lightbulb, Plus, ShieldCheck } from 'lucide-react'

type Project = {id:string;title:string;domain:string;objective:string;status:string}
type Source = {id:string;title:string;source_type:string;rights_status:string;url?:string|null}
type Observation = {id:string;claim:string;confidence:number}
type Principle = {id:string;title:string;statement:string;status:string;confidence:number}
type Evidence = {id:string;relationship:string;rationale:string;principle_id:string;observation_id:string}
type Stage = {id:number;name:string;description:string;status:string;progress:number}
type Dashboard = {projects:Project[];sources_count:number;observations_count:number;principles_count:number;experiments_count:number;stages:Stage[]}
type IngestionJob = {id:string;file_name:string;media_type:string;byte_size:number;status:string;message:string;sha256:string}
type Adapter = {id:string;name:string;status:string;privacy:string}

export default function App() {
  const [dashboard,setDashboard]=useState<Dashboard|null>(null)
  const [projectId,setProjectId]=useState('')
  const [sources,setSources]=useState<Source[]>([])
  const [observations,setObservations]=useState<Observation[]>([])
  const [principles,setPrinciples]=useState<Principle[]>([])
  const [evidence,setEvidence]=useState<Evidence[]>([])
  const [error,setError]=useState('')
  const [projectTitle,setProjectTitle]=useState('')
  const [domain,setDomain]=useState('Storytelling')
  const [objective,setObjective]=useState('')
  const [sourceTitle,setSourceTitle]=useState('')
  const [sourceUrl,setSourceUrl]=useState('')
  const [sourceBasis,setSourceBasis]=useState('Publicly accessible source; verify terms before analysis')
  const [claim,setClaim]=useState('')
  const [claimSource,setClaimSource]=useState('')
  const [principleTitle,setPrincipleTitle]=useState('')
  const [statement,setStatement]=useState('')
  const [mechanism,setMechanism]=useState('')
  const [scope,setScope]=useState('')
  const [falsification,setFalsification]=useState('')
  const [evidencePrinciple,setEvidencePrinciple]=useState('')
  const [evidenceObservation,setEvidenceObservation]=useState('')
  const [relationship,setRelationship]=useState('supports')
  const [rationale,setRationale]=useState('')
  const [selectedFile,setSelectedFile]=useState<File|null>(null)
  const [fileBasis,setFileBasis]=useState('User-provided file; confirm rights before analysis')
  const [jobs,setJobs]=useState<IngestionJob[]>([])
  const [adapters,setAdapters]=useState<Adapter[]>([])

  async function refresh() {
    const d=await fetch('/api/dashboard').then(r=>{if(!r.ok)throw Error('API unavailable');return r.json()})
    setDashboard(d)
    fetch('/api/adapters').then(r=>r.json()).then(setAdapters).catch(()=>setAdapters([]))
    const id=projectId||d.projects[0]?.id
    if(id){setProjectId(id);const [s,o,p,e,j]=await Promise.all([
      fetch(`/api/projects/${id}/sources`).then(r=>r.json()),
      fetch(`/api/projects/${id}/observations`).then(r=>r.json()),
      fetch(`/api/principles?project_id=${id}`).then(r=>r.json()),
      fetch(`/api/projects/${id}/evidence`).then(r=>r.json()),
      fetch(`/api/projects/${id}/ingestion-jobs`).then(r=>r.json())])
      setSources(s);setObservations(o);setPrinciples(p);setEvidence(e);setJobs(j)}
  }
  useEffect(()=>{refresh().catch(e=>setError(String(e)))},[])
  useEffect(()=>{
    if(!projectId)return
    Promise.all([
      fetch(`/api/projects/${projectId}/sources`).then(r=>r.json()),
      fetch(`/api/projects/${projectId}/observations`).then(r=>r.json()),
      fetch(`/api/principles?project_id=${projectId}`).then(r=>r.json()),
      fetch(`/api/projects/${projectId}/evidence`).then(r=>r.json()),
      fetch(`/api/projects/${projectId}/ingestion-jobs`).then(r=>r.json())
    ]).then(([s,o,p,e,j])=>{setSources(s);setObservations(o);setPrinciples(p);setEvidence(e);setJobs(j)})
      .catch(e=>setError(String(e)))
  },[projectId])
  async function submit(path:string,body:unknown) {
    setError('')
    const r=await fetch(path,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)})
    const data=await r.json()
    if(!r.ok)throw Error(data.detail??'Request failed')
    await refresh()
    return data
  }
  async function registerFileMetadata(){
    if(!selectedFile)return
    try{
      const digest=await crypto.subtle.digest('SHA-256',await selectedFile.arrayBuffer())
      const sha256=Array.from(new Uint8Array(digest)).map(b=>b.toString(16).padStart(2,'0')).join('')
      await submit(`/api/projects/${projectId}/ingestion-jobs`,{
        file_name:selectedFile.name,media_type:selectedFile.type||'application/octet-stream',
        byte_size:selectedFile.size,sha256,license_or_access_basis:fileBasis,rights_status:'to_be_verified'
      })
      setSelectedFile(null)
    }catch(e){setError(String(e))}
  }
  async function createProject(e:FormEvent){e.preventDefault();try{const p=await submit('/api/projects',{title:projectTitle,domain,objective});setProjectId(p.id);setProjectTitle('');setObjective('')}catch(e){setError(String(e))}}
  const project=dashboard?.projects.find(p=>p.id===projectId)
  return <div className="app">
    <aside><div className="brand"><BrainCircuit/><div><b>UPDSE</b><small>PRINCIPLE INTELLIGENCE</small></div></div><p className="muted">RESEARCH WORKSPACE</p><div className="nav active">Overview & research</div><div className="nav">Evidence explorer</div><div className="nav">Principle workbench</div><div className="nav">Experiment lab</div><div className="side-note"><ShieldCheck/> Evidence provenance is mandatory.</div></aside>
    <main><header><span>Workspace / <b>Research operating system</b></span><span className="online">● Local API</span></header>
      <section className="intro"><div><small>UNIVERSAL PRINCIPLE DISCOVERY & SYNTHESIS ENGINE</small><h1>Discover what makes things work.</h1><p>Study evidence. Derive principles. Test them. Invent beyond the baseline.</p></div><div className="orb"><BrainCircuit size={58}/></div></section>
      {error&&<div className="error">{error}</div>}
      <section className="stats"><div><Database/><small>Projects</small><b>{dashboard?.projects.length??0}</b></div><div><BookOpen/><small>Sources</small><b>{dashboard?.sources_count??0}</b></div><div><Activity/><small>Observations</small><b>{dashboard?.observations_count??0}</b></div><div><Lightbulb/><small>Principles</small><b>{dashboard?.principles_count??0}</b></div><div><FlaskConical/><small>Experiments</small><b>{dashboard?.experiments_count??0}</b></div></section>
      <section className="panel"><div className="section-head"><div><h2>Research projects</h2><p>Create a project around a phenomenon you want to understand.</p></div></div><form className="form-grid" onSubmit={createProject}><input required minLength={3} placeholder="Project title" value={projectTitle} onChange={e=>setProjectTitle(e.target.value)}/><input required placeholder="Domain" value={domain} onChange={e=>setDomain(e.target.value)}/><textarea required minLength={10} placeholder="Research question and objective" value={objective} onChange={e=>setObjective(e.target.value)}/><button>Create project <Plus size={15}/></button></form><div className="project-list">{dashboard?.projects.map(p=><button className={p.id===projectId?'project selected':'project'} key={p.id} onClick={()=>setProjectId(p.id)}><b>{p.title}</b><small>{p.domain} · {p.status}</small></button>)}</div></section>
      {project&&<><div className="selected-project"><b>{project.title}</b><span>{project.domain}</span><p>{project.objective}</p></div>
      <section className="grid">
        <div className="panel"><h2>1. Source registry</h2><p>Register source references and rights information.</p><form onSubmit={async e=>{e.preventDefault();try{await submit(`/api/projects/${projectId}/sources`,{title:sourceTitle,source_type:'web',url:sourceUrl||null,license_or_access_basis:sourceBasis,rights_status:'to_be_verified'});setSourceTitle('');setSourceUrl('')}catch(e){setError(String(e))}}}><input required placeholder="Source title" value={sourceTitle} onChange={e=>setSourceTitle(e.target.value)}/><input placeholder="Source URL (optional)" value={sourceUrl} onChange={e=>setSourceUrl(e.target.value)}/><input required value={sourceBasis} onChange={e=>setSourceBasis(e.target.value)}/><button>Add source</button></form><div className="records">{sources.map(s=><article key={s.id}><b>{s.title}</b><small>{s.source_type} · rights {s.rights_status}</small>{s.url&&<a href={s.url} target="_blank" rel="noreferrer">Open source ↗</a>}</article>)}{!sources.length&&<small>No sources yet.</small>}</div></div>
        <div className="panel"><h2>2. Observation notebook</h2><p>Record evidence-based observations, not conclusions.</p><form onSubmit={async e=>{e.preventDefault();try{await submit(`/api/projects/${projectId}/observations`,{claim,source_id:claimSource||null,extraction_method:'human_review',confidence:0.5});setClaim('')}catch(e){setError(String(e))}}}><textarea required minLength={5} placeholder="What did you observe?" value={claim} onChange={e=>setClaim(e.target.value)}/><select value={claimSource} onChange={e=>setClaimSource(e.target.value)}><option value="">No linked source</option>{sources.map(s=><option key={s.id} value={s.id}>{s.title}</option>)}</select><button>Record observation</button></form><div className="records">{observations.map(o=><article key={o.id}><b>{o.claim}</b><small>Confidence estimate {Math.round(o.confidence*100)}%</small></article>)}{!observations.length&&<small>No observations yet.</small>}</div></div>
        <div className="panel"><h2>3. Principle workbench</h2><p>Every candidate needs a mechanism, scope and falsification plan.</p><form onSubmit={async e=>{e.preventDefault();try{await submit(`/api/projects/${projectId}/principles`,{title:principleTitle,statement,mechanism,scope,falsification_plan:falsification,confidence:0.25,status:'proposed'});setPrincipleTitle('');setStatement('');setMechanism('');setScope('');setFalsification('')}catch(e){setError(String(e))}}}><input required placeholder="Principle title" value={principleTitle} onChange={e=>setPrincipleTitle(e.target.value)}/><textarea required minLength={10} placeholder="Proposed principle" value={statement} onChange={e=>setStatement(e.target.value)}/><textarea required minLength={10} placeholder="Underlying mechanism" value={mechanism} onChange={e=>setMechanism(e.target.value)}/><input required placeholder="Scope and boundary conditions" value={scope} onChange={e=>setScope(e.target.value)}/><textarea required minLength={10} placeholder="How could this be falsified?" value={falsification} onChange={e=>setFalsification(e.target.value)}/><button>Propose principle</button></form><div className="records">{principles.map(p=><article key={p.id}><b>{p.title}</b><small>{p.status} · confidence {Math.round(p.confidence*100)}%</small><p>{p.statement}</p></article>)}{!principles.length&&<small>No principles yet.</small>}</div></div>
        <div className="panel"><h2>4. Evidence links</h2><p>Link an observation to a principle as supporting, contradicting or contextual evidence.</p><form onSubmit={async e=>{e.preventDefault();try{await submit(`/api/projects/${projectId}/principles/${evidencePrinciple}/evidence`,{observation_id:evidenceObservation,relationship,rationale});setRationale('')}catch(e){setError(String(e))}}}><select required value={evidencePrinciple} onChange={e=>setEvidencePrinciple(e.target.value)}><option value="">Select principle</option>{principles.map(p=><option key={p.id} value={p.id}>{p.title}</option>)}</select><select required value={evidenceObservation} onChange={e=>setEvidenceObservation(e.target.value)}><option value="">Select observation</option>{observations.map(o=><option key={o.id} value={o.id}>{o.claim.slice(0,70)}</option>)}</select><select value={relationship} onChange={e=>setRelationship(e.target.value)}><option value="supports">Supports</option><option value="contradicts">Contradicts</option><option value="contextualizes">Contextualizes</option></select><textarea required minLength={5} placeholder="Why does this observation relate?" value={rationale} onChange={e=>setRationale(e.target.value)}/><button disabled={!evidencePrinciple||!evidenceObservation}>Link evidence</button></form><div className="records">{evidence.map(x=><article key={x.id}><b>{x.relationship}</b><small>{x.rationale}</small></article>)}{!evidence.length&&<small>No evidence links yet.</small>}</div></div>
        <div className="panel"><h2>5. Local file metadata intake</h2><p>Register local file metadata. SHA-256 is computed in the browser; file bytes are not uploaded or processed in this milestone.</p><div className="records">{adapters.map(a=><article key={a.id}><b>{a.name} · {a.status}</b><small>{a.privacy}</small></article>)}</div><input type="file" onChange={e=>setSelectedFile(e.target.files?.[0]??null)}/><input value={fileBasis} onChange={e=>setFileBasis(e.target.value)} placeholder="Rights / access basis"/><button type="button" disabled={!selectedFile} onClick={registerFileMetadata}>Register metadata</button><div className="records">{jobs.map(j=><article key={j.id}><b>{j.file_name}</b><small>{j.media_type} · {j.byte_size.toLocaleString()} bytes · {j.status}</small><p>{j.message}</p></article>)}{!jobs.length&&<small>No local files registered.</small>}</div></div>
      </section></>}
      <section className="panel pipeline"><div className="section-head"><div><h2>Ten-stage intelligence pipeline</h2><p>Architecture overview — automated execution is not yet implemented.</p></div></div><div className="stages">{dashboard?.stages.map(s=><div key={s.id}><span>{String(s.id).padStart(2,'0')}</span><b>{s.name}</b><small>{s.description}</small></div>)}</div></section>
      <footer>UPDSE v0.2 · Local persistence · No AI provider connected</footer>
    </main>
  </div>
}
